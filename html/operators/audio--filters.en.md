# Filters and effects

Filters and effects — the miniaudio library.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A filter is prepared from the sample rate and its coefficients or frequency parameters. The same object then processes successive PCM blocks while retaining history. Corresponding node variants integrate it into a processing graph.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L40077) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-filters"></a>
## Filters and effects


<a id="family-audio-biquad"></a>
### Biquad sections

| Arguments | Meaning and use |
| --- | --- |
| `pBQ`, `pNode` | Filter/delay state or its graph node; retains history between blocks. |
| `pFramesIn`, `pFramesOut` | Input and output PCM data; size the buffers for the format, channels and requested frame or sample count. |
| `frameCount`, `channels`, `format` | PCM-frame block size, channel count, sample format and sample rate in Hz. |
| `b0`, `b1`, `b2`, `a0`, `a1`, `a2` | Biquad numerator `b` and denominator `a` coefficients; `order` is the compound filter order. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_biquad_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L53773)

  **Call shape [`ma_biquad_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L53773):**

  ```lm2
  audio\miniaudio\ma_biquad_clear_cache(input_pBQ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47541)

  Source: [miniaudio.h:4638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4638) · [miniaudio.h:4631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4631)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f190cee45e725c6a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43460)

  **Call shape [`ma_biquad_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43460):**

  ```lm2
  audio\miniaudio\ma_biquad_config_init(input_format input_channels input_b0 input_b1 input_b2 input_a0 input_a1 input_a2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47352)

  Source: [miniaudio.h:4614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4614) · [miniaudio.h:47352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L47352)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9ae59c92f9b3fbdf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L44839)

  **Call shape [`ma_biquad_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L44839):**

  ```lm2
  audio\miniaudio\ma_biquad_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47407)

  Source: [miniaudio.h:4633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4633) · [miniaudio.h:4612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4612)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_00dc8acd6a19de15).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52626)

  **Call shape [`ma_biquad_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52626):**

  ```lm2
  audio\miniaudio\ma_biquad_get_latency(input_pBQ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47658)

  Source: [miniaudio.h:4640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4640) · [miniaudio.h:4631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4631)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f72720af97c3ea74).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_init`](../../docs/core_catalog/bindings/audio.lm2#L44799)

  **Call shape [`ma_biquad_init`](../../docs/core_catalog/bindings/audio.lm2#L44799):**

  ```lm2
  audio\miniaudio\ma_biquad_init(input_pConfig input_pAllocationCallbacks input_pBQ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47453)

  Source: [miniaudio.h:4635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4635) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0f513f45b1a8576a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L44782)

  **Call shape [`ma_biquad_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L44782):**

  ```lm2
  audio\miniaudio\ma_biquad_init_preallocated(input_pConfig input_pHeap input_pBQ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47428)

  Source: [miniaudio.h:4634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4634) · [miniaudio.h:4631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4631)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8b20adc3a45235d3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43998)

  **Call shape [`ma_biquad_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43998):**

  ```lm2
  audio\miniaudio\ma_biquad_node_config_init(input_channels input_b0 input_b1 input_b2 input_a0 input_a1 input_a2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:75926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75926)

  Source: [miniaudio.h:10921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10921) · [miniaudio.h:75926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L75926)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fcf04d087deddb30).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49180)

  **Call shape [`ma_biquad_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49180):**

  ```lm2
  audio\miniaudio\ma_biquad_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:75955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75955)

  Source: [miniaudio.h:10930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10930) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c9db99963fa67328).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L44826)

  **Call shape [`ma_biquad_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L44826):**

  ```lm2
  audio\miniaudio\ma_biquad_node_reinit(input_pConfig input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:75992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75992)

  Source: [miniaudio.h:10931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10931) · [miniaudio.h:4612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4612)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_162bc97e6f77eb65).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47134)

  **Call shape [`ma_biquad_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47134):**

  ```lm2
  audio\miniaudio\ma_biquad_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76001)

  Source: [miniaudio.h:10932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10932) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5eb27ebac3e4f443).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47151)

  **Call shape [`ma_biquad_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47151):**

  ```lm2
  audio\miniaudio\ma_biquad_process_pcm_frames(input_pBQ input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47622)

  Source: [miniaudio.h:4639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4639) · [miniaudio.h:47622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L47622)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_49bb00bc440ee8ea).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_reinit`](../../docs/core_catalog/bindings/audio.lm2#L44813)

  **Call shape [`ma_biquad_reinit`](../../docs/core_catalog/bindings/audio.lm2#L44813):**

  ```lm2
  audio\miniaudio\ma_biquad_reinit(input_pConfig input_pBQ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47494)

  Source: [miniaudio.h:4637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4637) · [miniaudio.h:4631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4631)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7aa9208c1931da4d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47164)

  **Call shape [`ma_biquad_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47164):**

  ```lm2
  audio\miniaudio\ma_biquad_uninit(input_pBQ input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47483)

  Source: [miniaudio.h:4636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4636) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_961238758ece64ca).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-bandpass"></a>
### Band-pass filters

| Arguments | Meaning and use |
| --- | --- |
| `pBPF`, `pNode` | Filter/delay state or its graph node; retains history between blocks. |
| `pFramesIn`, `pFramesOut` | Input and output PCM data; size the buffers for the format, channels and requested frame or sample count. |
| `frameCount`, `channels`, `format`, `sampleRate` | PCM-frame block size, channel count, sample format and sample rate in Hz. |
| `cutoffFrequency`, `q` | Cutoff/center frequency in Hz, gain in dB, quality factor `q` or shelf slope. |
| `order` | Biquad numerator `b` and denominator `a` coefficients; `order` is the compound filter order. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_bpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43554)

  **Call shape [`ma_bpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43554):**

  ```lm2
  audio\miniaudio\ma_bpf2_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49384)

  Source: [miniaudio.h:4832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4832) · [miniaudio.h:49384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L49384)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c4bcccb63fed64b2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L44892)

  **Call shape [`ma_bpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L44892):**

  ```lm2
  audio\miniaudio\ma_bpf2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49434)

  Source: [miniaudio.h:4839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4839) · [miniaudio.h:49434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L49434)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_29b7723d7c9ca523).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52646)

  **Call shape [`ma_bpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52646):**

  ```lm2
  audio\miniaudio\ma_bpf2_get_latency(input_pBPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49542)

  Source: [miniaudio.h:4845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4845) · [miniaudio.h:49542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L49542)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fa3165b137ca57cf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L44868)

  **Call shape [`ma_bpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L44868):**

  ```lm2
  audio\miniaudio\ma_bpf2_init(input_pConfig input_pAllocationCallbacks input_pBPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49466)

  Source: [miniaudio.h:4841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4841) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_83162cc1413d97a4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L44853)

  **Call shape [`ma_bpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L44853):**

  ```lm2
  audio\miniaudio\ma_bpf2_init_preallocated(input_pConfig input_pHeap input_pBPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49442)

  Source: [miniaudio.h:4840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4840) · [miniaudio.h:49442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L49442)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cf5e601e5e9c7a86).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47180)

  **Call shape [`ma_bpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47180):**

  ```lm2
  audio\miniaudio\ma_bpf2_process_pcm_frames(input_pBPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49533)

  Source: [miniaudio.h:4844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4844) · [miniaudio.h:49533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L49533)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8ef36fa34aa47095).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L44880)

  **Call shape [`ma_bpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L44880):**

  ```lm2
  audio\miniaudio\ma_bpf2_reinit(input_pConfig input_pBPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49505)

  Source: [miniaudio.h:4843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4843) · [miniaudio.h:49505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L49505)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0b5bf6b3b777e4d9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47192)

  **Call shape [`ma_bpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47192):**

  ```lm2
  audio\miniaudio\ma_bpf2_uninit(input_pBPF input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49496)

  Source: [miniaudio.h:4842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4842) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_35019335c3a49ad7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43700)

  **Call shape [`ma_bpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43700):**

  ```lm2
  audio\miniaudio\ma_bpf_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49552)

  Source: [miniaudio.h:4857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4857) · [miniaudio.h:49552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L49552)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dc93f3fe4703e2ab).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L44957)

  **Call shape [`ma_bpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L44957):**

  ```lm2
  audio\miniaudio\ma_bpf_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49711)

  Source: [miniaudio.h:4871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4871) · [miniaudio.h:49711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L49711)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_626020283f98994d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52636)

  **Call shape [`ma_bpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52636):**

  ```lm2
  audio\miniaudio\ma_bpf_get_latency(input_pBPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49855)

  Source: [miniaudio.h:4877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4877) · [miniaudio.h:49855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L49855)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_312d4682c2af5533).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_init`](../../docs/core_catalog/bindings/audio.lm2#L44921)

  **Call shape [`ma_bpf_init`](../../docs/core_catalog/bindings/audio.lm2#L44921):**

  ```lm2
  audio\miniaudio\ma_bpf_init(input_pConfig input_pAllocationCallbacks input_pBPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49743)

  Source: [miniaudio.h:4873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4873) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_25479c63174e30dd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L44906)

  **Call shape [`ma_bpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L44906):**

  ```lm2
  audio\miniaudio\ma_bpf_init_preallocated(input_pConfig input_pHeap input_pBPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49732)

  Source: [miniaudio.h:4872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4872) · [miniaudio.h:49732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L49732)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d49e250402c439e7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L44082)

  **Call shape [`ma_bpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L44082):**

  ```lm2
  audio\miniaudio\ma_bpf_node_config_init(input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76207)

  Source: [miniaudio.h:10990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10990) · [miniaudio.h:76207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L76207)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5b0a7c19d8d1ebc4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49198)

  **Call shape [`ma_bpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49198):**

  ```lm2
  audio\miniaudio\ma_bpf_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76236)

  Source: [miniaudio.h:10999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10999) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bd1deb05a517ba40).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L44945)

  **Call shape [`ma_bpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L44945):**

  ```lm2
  audio\miniaudio\ma_bpf_node_reinit(input_pConfig input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76273)

  Source: [miniaudio.h:11000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11000) · [miniaudio.h:76273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L76273)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cd61181a663cb752).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47204)

  **Call shape [`ma_bpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47204):**

  ```lm2
  audio\miniaudio\ma_bpf_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76284)

  Source: [miniaudio.h:11001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11001) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fdd945e1511be68f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47220)

  **Call shape [`ma_bpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47220):**

  ```lm2
  audio\miniaudio\ma_bpf_process_pcm_frames(input_pBPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49795)

  Source: [miniaudio.h:4876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4876) · [miniaudio.h:49795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L49795)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6df9476675e93d8e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L44933)

  **Call shape [`ma_bpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L44933):**

  ```lm2
  audio\miniaudio\ma_bpf_reinit(input_pConfig input_pBPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49790)

  Source: [miniaudio.h:4875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4875) · [miniaudio.h:49790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L49790)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_815f0add23d2cf4b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47232)

  **Call shape [`ma_bpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47232):**

  ```lm2
  audio\miniaudio\ma_bpf_uninit(input_pBPF input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49773)

  Source: [miniaudio.h:4874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4874) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0929828caa170db9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-delay"></a>
### Delay and echo

| Arguments | Meaning and use |
| --- | --- |
| `pDelay`, `pDelayNode` | Filter/delay state or its graph node; retains history between blocks. |
| `pFramesIn`, `pFramesOut` | Input and output PCM data; size the buffers for the format, channels and requested frame or sample count. |
| `frameCount`, `channels`, `sampleRate` | PCM-frame block size, channel count, sample format and sample rate in Hz. |
| `delayInFrames`, `decay`, `value` | Delay length in PCM frames and decay factor; `value` sets the selected delay parameter. |
| `pConfig`, `pAllocationCallbacks` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_delay_config_init`](../../docs/core_catalog/bindings/audio.lm2#L44128)

  **Call shape [`ma_delay_config_init`](../../docs/core_catalog/bindings/audio.lm2#L44128):**

  ```lm2
  audio\miniaudio\ma_delay_config_init(input_channels input_sampleRate input_delayInFrames input_decay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50563)

  Source: [miniaudio.h:5018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5018) · [miniaudio.h:50563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50563)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4dd298c4767760e8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L52711)

  **Call shape [`ma_delay_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L52711):**

  ```lm2
  audio\miniaudio\ma_delay_get_decay(input_pDelay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50707)

  Source: [miniaudio.h:5037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5037) · [miniaudio.h:5027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5027)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fd068faa370c5be3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L52717)

  **Call shape [`ma_delay_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L52717):**

  ```lm2
  audio\miniaudio\ma_delay_get_dry(input_pDelay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50689)

  Source: [miniaudio.h:5035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5035) · [miniaudio.h:5027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5027)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_32af88b26d3a152f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L52723)

  **Call shape [`ma_delay_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L52723):**

  ```lm2
  audio\miniaudio\ma_delay_get_wet(input_pDelay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50671)

  Source: [miniaudio.h:5033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5033) · [miniaudio.h:5027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5027)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_550d54b72419c9ed).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_init`](../../docs/core_catalog/bindings/audio.lm2#L45255)

  **Call shape [`ma_delay_init`](../../docs/core_catalog/bindings/audio.lm2#L45255):**

  ```lm2
  audio\miniaudio\ma_delay_init(input_pConfig input_pAllocationCallbacks input_pDelay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50580)

  Source: [miniaudio.h:5029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5029) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_36db5ee6c1c037d5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L44143)

  **Upstream usage excerpt:**

  ```c
  }


  /* Echo / Delay. */
  {
      ma_delay_node_config delayNodeConfig = ma_delay_node_config_init(CHANNELS, SAMPLE_RATE, (ma_uint32)(SAMPLE_RATE * DELAY_IN_SECONDS), DECAY);

      result = ma_delay_node_init(&g_nodeGraph, &delayNodeConfig, NULL, &g_delayNode);
      if (result != MA_SUCCESS) {
          printf("ERROR: Failed to initialize delay node.");
          return -1;
      }

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Системное аудиоустройство; аргументы согласно программе.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_delay_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L44143):**

  ```lm2
  audio\miniaudio\ma_delay_node_config_init(input_channels input_sampleRate input_delayInFrames input_decay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76676)

  Source: [miniaudio.h:11102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11102) · [node_graph.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_19b4bb3fb8f23b05).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_node_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L52733)

  **Call shape [`ma_delay_node_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L52733):**

  ```lm2
  audio\miniaudio\ma_delay_node_get_decay(input_pDelayNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76791)

  Source: [miniaudio.h:11118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11118) · [miniaudio.h:76791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L76791)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_37605cc4d409b4d0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_node_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L52738)

  **Call shape [`ma_delay_node_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L52738):**

  ```lm2
  audio\miniaudio\ma_delay_node_get_dry(input_pDelayNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76773)

  Source: [miniaudio.h:11116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11116) · [miniaudio.h:76773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L76773)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fe395108790c3b11).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_node_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L52743)

  **Call shape [`ma_delay_node_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L52743):**

  ```lm2
  audio\miniaudio\ma_delay_node_get_wet(input_pDelayNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76755)

  Source: [miniaudio.h:11114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11114) · [miniaudio.h:76755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L76755)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ac515ad5e1a68e69).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49234)

  **Upstream usage excerpt:**

  ```c

  /* Echo / Delay. */
  {
      ma_delay_node_config delayNodeConfig = ma_delay_node_config_init(CHANNELS, SAMPLE_RATE, (ma_uint32)(SAMPLE_RATE * DELAY_IN_SECONDS), DECAY);

      result = ma_delay_node_init(&g_nodeGraph, &delayNodeConfig, NULL, &g_delayNode);
      if (result != MA_SUCCESS) {
          printf("ERROR: Failed to initialize delay node.");
          return -1;
      }

      /* Connect the output bus of the delay node to the input bus of the endpoint. */
      ma_node_attach_output_bus(&g_delayNode, 0, ma_node_graph_get_endpoint(&g_nodeGraph), 0);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Системное аудиоустройство; аргументы согласно программе.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_delay_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49234):**

  ```lm2
  audio\miniaudio\ma_delay_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pDelayNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76705)

  Source: [miniaudio.h:11111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11111) · [node_graph.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e7dada42e3f608d4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_node_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L47817)

  **Call shape [`ma_delay_node_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L47817):**

  ```lm2
  audio\miniaudio\ma_delay_node_set_decay(input_pDelayNode input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76782)

  Source: [miniaudio.h:11117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11117) · [miniaudio.h:76782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L76782)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_841de1d61cd79994).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_node_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L47823)

  **Call shape [`ma_delay_node_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L47823):**

  ```lm2
  audio\miniaudio\ma_delay_node_set_dry(input_pDelayNode input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76764)

  Source: [miniaudio.h:11115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11115) · [miniaudio.h:76764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L76764)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d5c08856866e9996).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_node_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L47829)

  **Call shape [`ma_delay_node_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L47829):**

  ```lm2
  audio\miniaudio\ma_delay_node_set_wet(input_pDelayNode input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76746)

  Source: [miniaudio.h:11113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11113) · [miniaudio.h:76746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L76746)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_263794d73310664e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47841)

  **Upstream usage excerpt:**

  ```c

      /* Splitter. */
      ma_splitter_node_uninit(&g_splitterNode, NULL);

      /* Echo / Delay */
      ma_delay_node_uninit(&g_delayNode, NULL);

      /* Low Pass Filter */
      ma_lpf_node_uninit(&g_lpfNode, NULL);

      /* Node Graph */
      ma_node_graph_uninit(&g_nodeGraph, NULL);
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Системное аудиоустройство; аргументы согласно программе.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_delay_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47841):**

  ```lm2
  audio\miniaudio\ma_delay_node_uninit(input_pDelayNode input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76735)

  Source: [miniaudio.h:11112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11112) · [node_graph.c:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3c9ae9b9519f2529).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47858)

  **Call shape [`ma_delay_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47858):**

  ```lm2
  audio\miniaudio\ma_delay_process_pcm_frames(input_pDelay input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50619)

  Source: [miniaudio.h:5031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5031) · [miniaudio.h:50619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50619)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_294e09f03c70c041).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L47792)

  **Call shape [`ma_delay_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L47792):**

  ```lm2
  audio\miniaudio\ma_delay_set_decay(input_pDelay input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50698)

  Source: [miniaudio.h:5036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5036) · [miniaudio.h:5027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5027)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_34cff744c49a9ba6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L47799)

  **Call shape [`ma_delay_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L47799):**

  ```lm2
  audio\miniaudio\ma_delay_set_dry(input_pDelay input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50680)

  Source: [miniaudio.h:5034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5034) · [miniaudio.h:5027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5027)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7d3f18a8fe1c95ab).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L47806)

  **Call shape [`ma_delay_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L47806):**

  ```lm2
  audio\miniaudio\ma_delay_set_wet(input_pDelay input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50662)

  Source: [miniaudio.h:5032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5032) · [miniaudio.h:5027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5027)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8565fb8781e90288).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47871)

  **Call shape [`ma_delay_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47871):**

  ```lm2
  audio\miniaudio\ma_delay_uninit(input_pDelay input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50610)

  Source: [miniaudio.h:5030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5030) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8cb51506e4bda75a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-equalizer"></a>
### Frequency-response equalization

| Arguments | Meaning and use |
| --- | --- |
| `pFilter`, `pNode` | Filter/delay state or its graph node; retains history between blocks. |
| `pFramesIn`, `pFramesOut` | Input and output PCM data; size the buffers for the format, channels and requested frame or sample count. |
| `frameCount`, `channels`, `format`, `sampleRate` | PCM-frame block size, channel count, sample format and sample rate in Hz. |
| `frequency`, `gainDB`, `q`, `shelfSlope` | Cutoff/center frequency in Hz, gain in dB, quality factor `q` or shelf slope. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_hishelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43663)

  **Call shape [`ma_hishelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43663):**

  ```lm2
  audio\miniaudio\ma_hishelf2_config_init(input_format input_channels input_sampleRate input_gainDB input_shelfSlope input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50391)

  Source: [miniaudio.h:4987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4987) · [miniaudio.h:50391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50391)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eb8c5cdce37ee216).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45569)

  **Call shape [`ma_hishelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45569):**

  ```lm2
  audio\miniaudio\ma_hishelf2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50441)

  Source: [miniaudio.h:4994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4994) · [miniaudio.h:50441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50441)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7f0ab69ad4746834).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52843)

  **Call shape [`ma_hishelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52843):**

  ```lm2
  audio\miniaudio\ma_hishelf2_get_latency(input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50549)

  Source: [miniaudio.h:5000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5000) · [miniaudio.h:50549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50549)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2515d3e9e609f551).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L45545)

  **Call shape [`ma_hishelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L45545):**

  ```lm2
  audio\miniaudio\ma_hishelf2_init(input_pConfig input_pAllocationCallbacks input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50473)

  Source: [miniaudio.h:4996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4996) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_039456249d853f9d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45530)

  **Call shape [`ma_hishelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45530):**

  ```lm2
  audio\miniaudio\ma_hishelf2_init_preallocated(input_pConfig input_pHeap input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50449)

  Source: [miniaudio.h:4995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4995) · [miniaudio.h:50449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50449)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_927d4e5be7adebe7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48542)

  **Call shape [`ma_hishelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48542):**

  ```lm2
  audio\miniaudio\ma_hishelf2_process_pcm_frames(input_pFilter input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50540)

  Source: [miniaudio.h:4999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4999) · [miniaudio.h:50540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50540)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1622f46bc7206674).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45557)

  **Call shape [`ma_hishelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45557):**

  ```lm2
  audio\miniaudio\ma_hishelf2_reinit(input_pConfig input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50512)

  Source: [miniaudio.h:4998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4998) · [miniaudio.h:50512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50512)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_49c30f91819ca0fe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48554)

  **Call shape [`ma_hishelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48554):**

  ```lm2
  audio\miniaudio\ma_hishelf2_uninit(input_pFilter input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50503)

  Source: [miniaudio.h:4997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4997) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6c1a3106b8ec8da2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L44032)

  **Call shape [`ma_hishelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L44032):**

  ```lm2
  audio\miniaudio\ma_hishelf_node_config_init(input_channels input_sampleRate input_gainDB input_q input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76584)

  Source: [miniaudio.h:11082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11082) · [miniaudio.h:76584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L76584)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f3cc14e0489a414e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49252)

  **Call shape [`ma_hishelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49252):**

  ```lm2
  audio\miniaudio\ma_hishelf_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76613)

  Source: [miniaudio.h:11091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11091) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f5f6787799c1e59e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45581)

  **Call shape [`ma_hishelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45581):**

  ```lm2
  audio\miniaudio\ma_hishelf_node_reinit(input_pConfig input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76650)

  Source: [miniaudio.h:11092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11092) · [miniaudio.h:76650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L76650)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_835004481fa06ce1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48566)

  **Call shape [`ma_hishelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48566):**

  ```lm2
  audio\miniaudio\ma_hishelf_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76661)

  Source: [miniaudio.h:11093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11093) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2959a5965437e461).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43682)

  **Call shape [`ma_loshelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43682):**

  ```lm2
  audio\miniaudio\ma_loshelf2_config_init(input_format input_channels input_sampleRate input_gainDB input_shelfSlope input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50218)

  Source: [miniaudio.h:4956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4956) · [miniaudio.h:50218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50218)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_75add2890f10475d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45921)

  **Call shape [`ma_loshelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45921):**

  ```lm2
  audio\miniaudio\ma_loshelf2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50268)

  Source: [miniaudio.h:4963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4963) · [miniaudio.h:50268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50268)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fd97ca549bff5cc5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52900)

  **Call shape [`ma_loshelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52900):**

  ```lm2
  audio\miniaudio\ma_loshelf2_get_latency(input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50376)

  Source: [miniaudio.h:4969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4969) · [miniaudio.h:50376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50376)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6ec99b42ab45de90).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L45897)

  **Call shape [`ma_loshelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L45897):**

  ```lm2
  audio\miniaudio\ma_loshelf2_init(input_pConfig input_pAllocationCallbacks input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50300)

  Source: [miniaudio.h:4965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4965) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_505870fea12163ca).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45882)

  **Call shape [`ma_loshelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45882):**

  ```lm2
  audio\miniaudio\ma_loshelf2_init_preallocated(input_pConfig input_pHeap input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50276)

  Source: [miniaudio.h:4964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4964) · [miniaudio.h:50276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50276)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a12ac573dc501057).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48999)

  **Call shape [`ma_loshelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48999):**

  ```lm2
  audio\miniaudio\ma_loshelf2_process_pcm_frames(input_pFilter input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50367)

  Source: [miniaudio.h:4968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4968) · [miniaudio.h:50367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50367)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8e8e5f774cd2dd4b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45909)

  **Call shape [`ma_loshelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45909):**

  ```lm2
  audio\miniaudio\ma_loshelf2_reinit(input_pConfig input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50339)

  Source: [miniaudio.h:4967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4967) · [miniaudio.h:50339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50339)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c004d86957694cb1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49011)

  **Call shape [`ma_loshelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49011):**

  ```lm2
  audio\miniaudio\ma_loshelf2_uninit(input_pFilter input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50330)

  Source: [miniaudio.h:4966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4966) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_235d14bff0338350).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L44049)

  **Call shape [`ma_loshelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L44049):**

  ```lm2
  audio\miniaudio\ma_loshelf_node_config_init(input_channels input_sampleRate input_gainDB input_q input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76490)

  Source: [miniaudio.h:11059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11059) · [miniaudio.h:76490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L76490)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_143891e3b3462727).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49288)

  **Call shape [`ma_loshelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49288):**

  ```lm2
  audio\miniaudio\ma_loshelf_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76519)

  Source: [miniaudio.h:11068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11068) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6c7ec1519985b5c3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45933)

  **Call shape [`ma_loshelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45933):**

  ```lm2
  audio\miniaudio\ma_loshelf_node_reinit(input_pConfig input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76556)

  Source: [miniaudio.h:11069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11069) · [miniaudio.h:76556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L76556)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e0403f478f81dc63).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49023)

  **Call shape [`ma_loshelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49023):**

  ```lm2
  audio\miniaudio\ma_loshelf_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76567)

  Source: [miniaudio.h:11070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11070) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d69cb0e24afe2d25).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43644)

  **Call shape [`ma_peak2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43644):**

  ```lm2
  audio\miniaudio\ma_peak2_config_init(input_format input_channels input_sampleRate input_gainDB input_q input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50043)

  Source: [miniaudio.h:4925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4925) · [miniaudio.h:50043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50043)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1be1b055b07388db).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46396)

  **Call shape [`ma_peak2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46396):**

  ```lm2
  audio\miniaudio\ma_peak2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50095)

  Source: [miniaudio.h:4932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4932) · [miniaudio.h:50095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50095)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f69ee4c50297bfdc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53072)

  **Call shape [`ma_peak2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53072):**

  ```lm2
  audio\miniaudio\ma_peak2_get_latency(input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50203)

  Source: [miniaudio.h:4938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4938) · [miniaudio.h:50203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50203)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7667bfe2a30957a0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak2_init`](../../docs/core_catalog/bindings/audio.lm2#L46372)

  **Call shape [`ma_peak2_init`](../../docs/core_catalog/bindings/audio.lm2#L46372):**

  ```lm2
  audio\miniaudio\ma_peak2_init(input_pConfig input_pAllocationCallbacks input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50127)

  Source: [miniaudio.h:4934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4934) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_990c6a089889f176).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46357)

  **Call shape [`ma_peak2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46357):**

  ```lm2
  audio\miniaudio\ma_peak2_init_preallocated(input_pConfig input_pHeap input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50103)

  Source: [miniaudio.h:4933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4933) · [miniaudio.h:50103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50103)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dd827a65a03b43a2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49920)

  **Call shape [`ma_peak2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49920):**

  ```lm2
  audio\miniaudio\ma_peak2_process_pcm_frames(input_pFilter input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50194)

  Source: [miniaudio.h:4937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4937) · [miniaudio.h:50194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50194)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bab67edf3b61c8b7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46384)

  **Call shape [`ma_peak2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46384):**

  ```lm2
  audio\miniaudio\ma_peak2_reinit(input_pConfig input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50166)

  Source: [miniaudio.h:4936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4936) · [miniaudio.h:50166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50166)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6f96eac3e3fefdc0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49932)

  **Call shape [`ma_peak2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49932):**

  ```lm2
  audio\miniaudio\ma_peak2_uninit(input_pFilter input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50157)

  Source: [miniaudio.h:4935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4935) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8b81211b8da8aa86).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L44066)

  **Call shape [`ma_peak_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L44066):**

  ```lm2
  audio\miniaudio\ma_peak_node_config_init(input_channels input_sampleRate input_gainDB input_q input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76395)

  Source: [miniaudio.h:11036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11036) · [miniaudio.h:76395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L76395)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_24a6bfcb1586e992).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49397)

  **Call shape [`ma_peak_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49397):**

  ```lm2
  audio\miniaudio\ma_peak_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76424)

  Source: [miniaudio.h:11045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11045) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_09ad9e98ec9f6455).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46408)

  **Call shape [`ma_peak_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46408):**

  ```lm2
  audio\miniaudio\ma_peak_node_reinit(input_pConfig input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76462)

  Source: [miniaudio.h:11046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11046) · [miniaudio.h:76462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L76462)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1c6af14e20ecd8f4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49944)

  **Call shape [`ma_peak_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49944):**

  ```lm2
  audio\miniaudio\ma_peak_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76473)

  Source: [miniaudio.h:11047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11047) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_11e93fb1654a2dbb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-highpass"></a>
### High-pass filters

| Arguments | Meaning and use |
| --- | --- |
| `pHPF`, `pLPF`, `pNode` | Filter/delay state or its graph node; retains history between blocks. |
| `pFramesIn`, `pFramesOut` | Input and output PCM data; size the buffers for the format, channels and requested frame or sample count. |
| `frameCount`, `channels`, `format`, `sampleRate` | PCM-frame block size, channel count, sample format and sample rate in Hz. |
| `cutoffFrequency`, `q` | Cutoff/center frequency in Hz, gain in dB, quality factor `q` or shelf slope. |
| `order` | Biquad numerator `b` and denominator `a` coefficients; `order` is the compound filter order. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_hpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43521)

  **Call shape [`ma_hpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43521):**

  ```lm2
  audio\miniaudio\ma_hpf1_config_init(input_format input_channels input_sampleRate input_cutoffFrequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48561)

  Source: [miniaudio.h:4746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4746) · [miniaudio.h:48561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48561)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1967fcc8c16afc4c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45634)

  **Call shape [`ma_hpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45634):**

  ```lm2
  audio\miniaudio\ma_hpf1_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48626)

  Source: [miniaudio.h:4761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4761) · [miniaudio.h:48626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48626)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6723b32695c87456).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52863)

  **Call shape [`ma_hpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52863):**

  ```lm2
  audio\miniaudio\ma_hpf1_get_latency(input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48821)

  Source: [miniaudio.h:4767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4767) · [miniaudio.h:48821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48821)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b1621a9752d9f7a0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L45610)

  **Call shape [`ma_hpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L45610):**

  ```lm2
  audio\miniaudio\ma_hpf1_init(input_pConfig input_pAllocationCallbacks input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48669)

  Source: [miniaudio.h:4763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4763) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e9c7106eaa013121).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45595)

  **Call shape [`ma_hpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45595):**

  ```lm2
  audio\miniaudio\ma_hpf1_init_preallocated(input_pConfig input_pHeap input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48645)

  Source: [miniaudio.h:4762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4762) · [miniaudio.h:48645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48645)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d5f9705e50873729).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48582)

  **Call shape [`ma_hpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48582):**

  ```lm2
  audio\miniaudio\ma_hpf1_process_pcm_frames(input_pHPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48785)

  Source: [miniaudio.h:4766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4766) · [miniaudio.h:48785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48785)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_989d7867f1403097).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45622)

  **Call shape [`ma_hpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45622):**

  ```lm2
  audio\miniaudio\ma_hpf1_reinit(input_pConfig input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48710)

  Source: [miniaudio.h:4765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4765) · [miniaudio.h:48710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48710)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fe72f52fcf61aa49).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48594)

  **Call shape [`ma_hpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48594):**

  ```lm2
  audio\miniaudio\ma_hpf1_uninit(input_pHPF input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48699)

  Source: [miniaudio.h:4764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4764) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_06dd8d3cf922d63d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43571)

  **Call shape [`ma_hpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43571):**

  ```lm2
  audio\miniaudio\ma_hpf2_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48574)

  Source: [miniaudio.h:4747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4747) · [miniaudio.h:48574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48574)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_183d5158ccc48fc6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45687)

  **Call shape [`ma_hpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45687):**

  ```lm2
  audio\miniaudio\ma_hpf2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48861)

  Source: [miniaudio.h:4774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4774) · [miniaudio.h:48861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48861)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_056b633c43e3da45).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52873)

  **Call shape [`ma_hpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52873):**

  ```lm2
  audio\miniaudio\ma_hpf2_get_latency(input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48969)

  Source: [miniaudio.h:4780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4780) · [miniaudio.h:48969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48969)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_67dacd07092da222).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L45663)

  **Call shape [`ma_hpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L45663):**

  ```lm2
  audio\miniaudio\ma_hpf2_init(input_pConfig input_pAllocationCallbacks input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48893)

  Source: [miniaudio.h:4776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4776) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_008c88d97cfcb761).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45648)

  **Call shape [`ma_hpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45648):**

  ```lm2
  audio\miniaudio\ma_hpf2_init_preallocated(input_pConfig input_pHeap input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48869)

  Source: [miniaudio.h:4775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4775) · [miniaudio.h:48869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48869)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_36de7c16e0fa4b0d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48610)

  **Call shape [`ma_hpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48610):**

  ```lm2
  audio\miniaudio\ma_hpf2_process_pcm_frames(input_pHPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48960)

  Source: [miniaudio.h:4779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4779) · [miniaudio.h:48960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48960)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1edbf765d9413b8d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45675)

  **Call shape [`ma_hpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45675):**

  ```lm2
  audio\miniaudio\ma_hpf2_reinit(input_pConfig input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48932)

  Source: [miniaudio.h:4778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4778) · [miniaudio.h:48932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48932)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c116b8e88ef302c1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48622)

  **Call shape [`ma_hpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48622):**

  ```lm2
  audio\miniaudio\ma_hpf2_uninit(input_pHPF input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48923)

  Source: [miniaudio.h:4777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4777) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_683430b3ce3a6cc4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43717)

  **Call shape [`ma_hpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43717):**

  ```lm2
  audio\miniaudio\ma_hpf_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48979)

  Source: [miniaudio.h:4792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4792) · [miniaudio.h:48979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48979)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ad236c6649166306).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45752)

  **Call shape [`ma_hpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45752):**

  ```lm2
  audio\miniaudio\ma_hpf_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49204)

  Source: [miniaudio.h:4809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4809) · [miniaudio.h:49204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L49204)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_21e3932b005fe599).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52853)

  **Call shape [`ma_hpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52853):**

  ```lm2
  audio\miniaudio\ma_hpf_get_latency(input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49369)

  Source: [miniaudio.h:4815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4815) · [miniaudio.h:49369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L49369)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6b5cb7a1f09ac96b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_init`](../../docs/core_catalog/bindings/audio.lm2#L45716)

  **Call shape [`ma_hpf_init`](../../docs/core_catalog/bindings/audio.lm2#L45716):**

  ```lm2
  audio\miniaudio\ma_hpf_init(input_pConfig input_pAllocationCallbacks input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49236)

  Source: [miniaudio.h:4811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4811) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c030bf6db5461086).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45701)

  **Call shape [`ma_hpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45701):**

  ```lm2
  audio\miniaudio\ma_hpf_init_preallocated(input_pConfig input_pHeap input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49225)

  Source: [miniaudio.h:4810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4810) · [miniaudio.h:49225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L49225)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_aee378d8faf6eb03).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L44097)

  **Call shape [`ma_hpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L44097):**

  ```lm2
  audio\miniaudio\ma_hpf_node_config_init(input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76112)

  Source: [miniaudio.h:10967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10967) · [miniaudio.h:76112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L76112)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_451e5e6d2b47fb7b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49270)

  **Call shape [`ma_hpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49270):**

  ```lm2
  audio\miniaudio\ma_hpf_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76141)

  Source: [miniaudio.h:10976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10976) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_37e015f743ea069a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45740)

  **Call shape [`ma_hpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45740):**

  ```lm2
  audio\miniaudio\ma_hpf_node_reinit(input_pConfig input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76178)

  Source: [miniaudio.h:10977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10977) · [miniaudio.h:76178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L76178)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_aabdc56743371408).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48634)

  **Call shape [`ma_hpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48634):**

  ```lm2
  audio\miniaudio\ma_hpf_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76189)

  Source: [miniaudio.h:10978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10978) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bfceadf2913c85ff).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48650)

  **Call shape [`ma_hpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48650):**

  ```lm2
  audio\miniaudio\ma_hpf_process_pcm_frames(input_pHPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49293)

  Source: [miniaudio.h:4814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4814) · [miniaudio.h:49293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L49293)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_14cd2a43e1079f15).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45728)

  **Call shape [`ma_hpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45728):**

  ```lm2
  audio\miniaudio\ma_hpf_reinit(input_pConfig input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49288)

  Source: [miniaudio.h:4813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4813) · [miniaudio.h:49288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L49288)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_77cb95ec628af8e8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48662)

  **Call shape [`ma_hpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48662):**

  ```lm2
  audio\miniaudio\ma_hpf_uninit(input_pHPF input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49266)

  Source: [miniaudio.h:4812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4812) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a5ca7881a4488fe8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-lowpass"></a>
### Low-pass filters

| Arguments | Meaning and use |
| --- | --- |
| `pHPF`, `pLPF`, `pNode` | Filter/delay state or its graph node; retains history between blocks. |
| `pFramesIn`, `pFramesOut` | Input and output PCM data; size the buffers for the format, channels and requested frame or sample count. |
| `frameCount`, `channels`, `format`, `sampleRate` | PCM-frame block size, channel count, sample format and sample rate in Hz. |
| `cutoffFrequency`, `q` | Cutoff/center frequency in Hz, gain in dB, quality factor `q` or shelf slope. |
| `order` | Biquad numerator `b` and denominator `a` coefficients; `order` is the compound filter order. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_lpf1_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L54184)

  **Call shape [`ma_lpf1_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L54184):**

  ```lm2
  audio\miniaudio\ma_lpf1_clear_cache(input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47859)

  Source: [miniaudio.h:4677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4677) · [miniaudio.h:47859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L47859)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_381ffd9abd00d65e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43536)

  **Call shape [`ma_lpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43536):**

  ```lm2
  audio\miniaudio\ma_lpf1_config_init(input_format input_channels input_sampleRate input_cutoffFrequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47673)

  Source: [miniaudio.h:4657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4657) · [miniaudio.h:47673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L47673)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_356c2f516e75e827).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45990)

  **Call shape [`ma_lpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45990):**

  ```lm2
  audio\miniaudio\ma_lpf1_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47739)

  Source: [miniaudio.h:4672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4672) · [miniaudio.h:4655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4655)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a4229bcf912495fe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52920)

  **Call shape [`ma_lpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52920):**

  ```lm2
  audio\miniaudio\ma_lpf1_get_latency(input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47949)

  Source: [miniaudio.h:4679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4679) · [miniaudio.h:47949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L47949)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_04624f16795bb035).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L45964)

  **Call shape [`ma_lpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L45964):**

  ```lm2
  audio\miniaudio\ma_lpf1_init(input_pConfig input_pAllocationCallbacks input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47782)

  Source: [miniaudio.h:4674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4674) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_40f2930401a8e7bb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45948)

  **Call shape [`ma_lpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45948):**

  ```lm2
  audio\miniaudio\ma_lpf1_init_preallocated(input_pConfig input_pHeap input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47758)

  Source: [miniaudio.h:4673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4673) · [miniaudio.h:4655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4655)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bbecfe8fea0196da).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49039)

  **Call shape [`ma_lpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49039):**

  ```lm2
  audio\miniaudio\ma_lpf1_process_pcm_frames(input_pLPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47913)

  Source: [miniaudio.h:4678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4678) · [miniaudio.h:47913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L47913)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ee56066cfac874c3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45977)

  **Call shape [`ma_lpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45977):**

  ```lm2
  audio\miniaudio\ma_lpf1_reinit(input_pConfig input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47823)

  Source: [miniaudio.h:4676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4676) · [miniaudio.h:4655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4655)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6615eb0932a4df20).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49051)

  **Call shape [`ma_lpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49051):**

  ```lm2
  audio\miniaudio\ma_lpf1_uninit(input_pLPF input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47812)

  Source: [miniaudio.h:4675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4675) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d68ef82de3687549).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf2_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L54194)

  **Call shape [`ma_lpf2_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L54194):**

  ```lm2
  audio\miniaudio\ma_lpf2_clear_cache(input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48078)

  Source: [miniaudio.h:4691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4691) · [miniaudio.h:48078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48078)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eb1b973a8ff8ee07).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43588)

  **Call shape [`ma_lpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43588):**

  ```lm2
  audio\miniaudio\ma_lpf2_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47687)

  Source: [miniaudio.h:4658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4658) · [miniaudio.h:47687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L47687)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_34e29b148af3d893).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46047)

  **Call shape [`ma_lpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46047):**

  ```lm2
  audio\miniaudio\ma_lpf2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47989)

  Source: [miniaudio.h:4686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4686) · [miniaudio.h:4655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4655)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2237b1fc20dd11af).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52930)

  **Call shape [`ma_lpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52930):**

  ```lm2
  audio\miniaudio\ma_lpf2_get_latency(input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48108)

  Source: [miniaudio.h:4693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4693) · [miniaudio.h:48108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48108)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_21ad37b69b100aa5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L46021)

  **Call shape [`ma_lpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L46021):**

  ```lm2
  audio\miniaudio\ma_lpf2_init(input_pConfig input_pAllocationCallbacks input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48021)

  Source: [miniaudio.h:4688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4688) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b9b5dce9ace274f2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46005)

  **Call shape [`ma_lpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46005):**

  ```lm2
  audio\miniaudio\ma_lpf2_init_preallocated(input_pConfig input_pHeap input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:47997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47997)

  Source: [miniaudio.h:4687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4687) · [miniaudio.h:4655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4655)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_33a9538fa20e1d9f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49067)

  **Call shape [`ma_lpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49067):**

  ```lm2
  audio\miniaudio\ma_lpf2_process_pcm_frames(input_pLPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48099)

  Source: [miniaudio.h:4692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4692) · [miniaudio.h:48099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48099)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a649ab06feb7b9e1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46034)

  **Call shape [`ma_lpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46034):**

  ```lm2
  audio\miniaudio\ma_lpf2_reinit(input_pConfig input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48060)

  Source: [miniaudio.h:4690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4690) · [miniaudio.h:4655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4655)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4fbb70f03de1080e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49079)

  **Call shape [`ma_lpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49079):**

  ```lm2
  audio\miniaudio\ma_lpf2_uninit(input_pLPF input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48051)

  Source: [miniaudio.h:4689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4689) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0bfc9750cdf9c486).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L54174)

  **Call shape [`ma_lpf_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L54174):**

  ```lm2
  audio\miniaudio\ma_lpf_clear_cache(input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48432)

  Source: [miniaudio.h:4727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4727) · [miniaudio.h:48432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48432)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8683bc0b83315f8f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43734)

  **Call shape [`ma_lpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43734):**

  ```lm2
  audio\miniaudio\ma_lpf_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48118)

  Source: [miniaudio.h:4705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4705) · [miniaudio.h:48118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48118)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_aaf089216e2ff744).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46112)

  **Call shape [`ma_lpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46112):**

  ```lm2
  audio\miniaudio\ma_lpf_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48343)

  Source: [miniaudio.h:4722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4722) · [miniaudio.h:48343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48343)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c744461ae794c69f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52910)

  **Call shape [`ma_lpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52910):**

  ```lm2
  audio\miniaudio\ma_lpf_get_latency(input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48546)

  Source: [miniaudio.h:4729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4729) · [miniaudio.h:48546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48546)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3e13466f1f5d141b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_init`](../../docs/core_catalog/bindings/audio.lm2#L46076)

  **Call shape [`ma_lpf_init`](../../docs/core_catalog/bindings/audio.lm2#L46076):**

  ```lm2
  audio\miniaudio\ma_lpf_init(input_pConfig input_pAllocationCallbacks input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48375)

  Source: [miniaudio.h:4724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4724) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7df4c4eddbfab38c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46061)

  **Call shape [`ma_lpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46061):**

  ```lm2
  audio\miniaudio\ma_lpf_init_preallocated(input_pConfig input_pHeap input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48364)

  Source: [miniaudio.h:4723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4723) · [miniaudio.h:48364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48364)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_14f2225f6b877316).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L44112)

  **Upstream usage excerpt:**

  ```c
  }


  /* Low Pass Filter. */
  {
      ma_lpf_node_config lpfNodeConfig = ma_lpf_node_config_init(CHANNELS, SAMPLE_RATE, SAMPLE_RATE / LPF_CUTOFF_FACTOR, LPF_ORDER);

      result = ma_lpf_node_init(&g_nodeGraph, &lpfNodeConfig, NULL, &g_lpfNode);
      if (result != MA_SUCCESS) {
          printf("ERROR: Failed to initialize low pass filter node.");
          return -1;
      }

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Системное аудиоустройство; аргументы согласно программе.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_lpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L44112):**

  ```lm2
  audio\miniaudio\ma_lpf_node_config_init(input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76018)

  Source: [miniaudio.h:10944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10944) · [node_graph.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_27d262449720761c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49306)

  **Upstream usage excerpt:**

  ```c

  /* Low Pass Filter. */
  {
      ma_lpf_node_config lpfNodeConfig = ma_lpf_node_config_init(CHANNELS, SAMPLE_RATE, SAMPLE_RATE / LPF_CUTOFF_FACTOR, LPF_ORDER);

      result = ma_lpf_node_init(&g_nodeGraph, &lpfNodeConfig, NULL, &g_lpfNode);
      if (result != MA_SUCCESS) {
          printf("ERROR: Failed to initialize low pass filter node.");
          return -1;
      }

      /* Connect the output bus of the low pass filter node to the input bus of the endpoint. */
      ma_node_attach_output_bus(&g_lpfNode, 0, ma_node_graph_get_endpoint(&g_nodeGraph), 0);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Системное аудиоустройство; аргументы согласно программе.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_lpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49306):**

  ```lm2
  audio\miniaudio\ma_lpf_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76047)

  Source: [miniaudio.h:10953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10953) · [node_graph.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_27a84a18f527813d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46100)

  **Call shape [`ma_lpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46100):**

  ```lm2
  audio\miniaudio\ma_lpf_node_reinit(input_pConfig input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76084)

  Source: [miniaudio.h:10954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10954) · [miniaudio.h:76084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L76084)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9a638dc3ea49e50c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49091)

  **Upstream usage excerpt:**

  ```c

          /* Echo / Delay */
          ma_delay_node_uninit(&g_delayNode, NULL);

          /* Low Pass Filter */
          ma_lpf_node_uninit(&g_lpfNode, NULL);

          /* Node Graph */
          ma_node_graph_uninit(&g_nodeGraph, NULL);
      }

      return 0;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Системное аудиоустройство; аргументы согласно программе.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_lpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49091):**

  ```lm2
  audio\miniaudio\ma_lpf_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76095)

  Source: [miniaudio.h:10955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10955) · [node_graph.c:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_59c8363983393daf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49107)

  **Call shape [`ma_lpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49107):**

  ```lm2
  audio\miniaudio\ma_lpf_process_pcm_frames(input_pLPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48488)

  Source: [miniaudio.h:4728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4728) · [miniaudio.h:48488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48488)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5904060f2a4ba5d8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46088)

  **Call shape [`ma_lpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46088):**

  ```lm2
  audio\miniaudio\ma_lpf_reinit(input_pConfig input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48427)

  Source: [miniaudio.h:4726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4726) · [miniaudio.h:48427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L48427)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b83e6491ce14ed71).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49119)

  **Call shape [`ma_lpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49119):**

  ```lm2
  audio\miniaudio\ma_lpf_uninit(input_pLPF input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:48405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48405)

  Source: [miniaudio.h:4725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4725) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_86316781cd147e0d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-notch"></a>
### Notch filters

| Arguments | Meaning and use |
| --- | --- |
| `pFilter`, `pNode` | Filter/delay state or its graph node; retains history between blocks. |
| `pFramesIn`, `pFramesOut` | Input and output PCM data; size the buffers for the format, channels and requested frame or sample count. |
| `frameCount`, `channels`, `format`, `sampleRate` | PCM-frame block size, channel count, sample format and sample rate in Hz. |
| `frequency`, `q` | Cutoff/center frequency in Hz, gain in dB, quality factor `q` or shelf slope. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_notch2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43605)

  **Call shape [`ma_notch2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43605):**

  ```lm2
  audio\miniaudio\ma_notch2_config_init(input_format input_channels input_sampleRate input_q input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49870)

  Source: [miniaudio.h:4894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4894) · [miniaudio.h:49870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L49870)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5727c5c57395e5b9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46305)

  **Call shape [`ma_notch2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46305):**

  ```lm2
  audio\miniaudio\ma_notch2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49919)

  Source: [miniaudio.h:4901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4901) · [miniaudio.h:49919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L49919)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ff861ef6b2869495).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53014)

  **Call shape [`ma_notch2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53014):**

  ```lm2
  audio\miniaudio\ma_notch2_get_latency(input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50027)

  Source: [miniaudio.h:4907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4907) · [miniaudio.h:50027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50027)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_21f871748259a20e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch2_init`](../../docs/core_catalog/bindings/audio.lm2#L46281)

  **Call shape [`ma_notch2_init`](../../docs/core_catalog/bindings/audio.lm2#L46281):**

  ```lm2
  audio\miniaudio\ma_notch2_init(input_pConfig input_pAllocationCallbacks input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49951)

  Source: [miniaudio.h:4903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4903) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5ae4b38283425674).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46266)

  **Call shape [`ma_notch2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46266):**

  ```lm2
  audio\miniaudio\ma_notch2_init_preallocated(input_pConfig input_pHeap input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49927)

  Source: [miniaudio.h:4902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4902) · [miniaudio.h:49927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L49927)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f35d71e6b1736fef).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49600)

  **Call shape [`ma_notch2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49600):**

  ```lm2
  audio\miniaudio\ma_notch2_process_pcm_frames(input_pFilter input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:50018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50018)

  Source: [miniaudio.h:4906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4906) · [miniaudio.h:50018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L50018)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_48e7494f55cdeb9f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46293)

  **Call shape [`ma_notch2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46293):**

  ```lm2
  audio\miniaudio\ma_notch2_reinit(input_pConfig input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49990)

  Source: [miniaudio.h:4905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4905) · [miniaudio.h:49990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L49990)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a10e5d6d25a0100b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49612)

  **Call shape [`ma_notch2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49612):**

  ```lm2
  audio\miniaudio\ma_notch2_uninit(input_pFilter input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:49981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49981)

  Source: [miniaudio.h:4904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4904) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5fe5b7bfbdfcd9e5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L44014)

  **Call shape [`ma_notch_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L44014):**

  ```lm2
  audio\miniaudio\ma_notch_node_config_init(input_channels input_sampleRate input_q input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76301)

  Source: [miniaudio.h:11013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11013) · [miniaudio.h:76301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L76301)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a965eb5f959f94c9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49379)

  **Call shape [`ma_notch_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49379):**

  ```lm2
  audio\miniaudio\ma_notch_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76330)

  Source: [miniaudio.h:11022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11022) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_28af2433d72e5df5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46317)

  **Call shape [`ma_notch_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46317):**

  ```lm2
  audio\miniaudio\ma_notch_node_reinit(input_pConfig input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76367)

  Source: [miniaudio.h:11023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11023) · [miniaudio.h:76367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L76367)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3e65afcebb5d34f2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49624)

  **Call shape [`ma_notch_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49624):**

  ```lm2
  audio\miniaudio\ma_notch_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [miniaudio.h:76378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76378)

  Source: [miniaudio.h:11024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11024) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_15ee2d0a1a3e00b1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
