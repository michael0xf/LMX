# Filters and effects

Filters and effects — the miniaudio library.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A filter is prepared from the sample rate and its coefficients or frequency parameters. The same object then processes successive PCM blocks while retaining history. Corresponding node variants integrate it into a processing graph.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L37149) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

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

- [`audio\ma_biquad_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L47349)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_biquad_clear_cache(pBQ := input_pBQ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4638)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f190cee45e725c6a).

- [`audio\ma_biquad_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41208)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_biquad_config_init(format := input_format; channels := input_channels; b0 := input_b0; b1 := input_b1; b2 := input_b2; a0 := input_a0; a1 := input_a1; a2 := input_a2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4614)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9ae59c92f9b3fbdf).

- [`audio\ma_biquad_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L38666)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_biquad_get_heap_size(pConfig := input_pConfig; pHeapSizeInBytes := input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4633)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_00dc8acd6a19de15).

- [`audio\ma_biquad_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37187)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_biquad_get_latency(pBQ := input_pBQ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4640)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f72720af97c3ea74).

- [`audio\ma_biquad_init`](../../docs/core_catalog/bindings/audio.lm2#L38616)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_biquad_init(pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pBQ := input_pBQ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4635)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0f513f45b1a8576a).

- [`audio\ma_biquad_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L38630)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_biquad_init_preallocated(pConfig := input_pConfig; pHeap := input_pHeap; pBQ := input_pBQ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4634)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8b20adc3a45235d3).

- [`audio\ma_biquad_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41450)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_biquad_node_config_init(channels := input_channels; b0 := input_b0; b1 := input_b1; b2 := input_b2; a0 := input_a0; a1 := input_a1; a2 := input_a2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10921)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fcf04d087deddb30).

- [`audio\ma_biquad_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44047)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_biquad_node_init(pNodeGraph := input_pNodeGraph; pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pNode := input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10930)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c9db99963fa67328).

- [`audio\ma_biquad_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L38654)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_biquad_node_reinit(pConfig := input_pConfig; pNode := input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10931)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_162bc97e6f77eb65).

- [`audio\ma_biquad_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42093)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_biquad_node_uninit(pNode := input_pNode; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10932)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5eb27ebac3e4f443).

- [`audio\ma_biquad_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42109)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_biquad_process_pcm_frames(pBQ := input_pBQ; pFramesOut := input_pFramesOut; pFramesIn := input_pFramesIn; frameCount := input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4639)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_49bb00bc440ee8ea).

- [`audio\ma_biquad_reinit`](../../docs/core_catalog/bindings/audio.lm2#L38642)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_biquad_reinit(pConfig := input_pConfig; pBQ := input_pBQ)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4637)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7aa9208c1931da4d).

- [`audio\ma_biquad_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42082)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_biquad_uninit(pBQ := input_pBQ; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4636)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_961238758ece64ca).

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

- [`audio\ma_bpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40982)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_bpf2_config_init(format := input_format; channels := input_channels; sampleRate := input_sampleRate; cutoffFrequency := input_cutoffFrequency; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4832)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c4bcccb63fed64b2).

- [`audio\ma_bpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L38718)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_bpf2_get_heap_size(pConfig := input_pConfig; pHeapSizeInBytes := input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4839)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_29b7723d7c9ca523).

- [`audio\ma_bpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37197)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_bpf2_get_latency(pBPF := input_pBPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4845)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fa3165b137ca57cf).

- [`audio\ma_bpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L38680)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_bpf2_init(pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pBPF := input_pBPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4841)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_83162cc1413d97a4).

- [`audio\ma_bpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L38694)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_bpf2_init_preallocated(pConfig := input_pConfig; pHeap := input_pHeap; pBPF := input_pBPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4840)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cf5e601e5e9c7a86).

- [`audio\ma_bpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42136)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_bpf2_process_pcm_frames(pBPF := input_pBPF; pFramesOut := input_pFramesOut; pFramesIn := input_pFramesIn; frameCount := input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4844)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8ef36fa34aa47095).

- [`audio\ma_bpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L38706)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_bpf2_reinit(pConfig := input_pConfig; pBPF := input_pBPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4843)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0b5bf6b3b777e4d9).

- [`audio\ma_bpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42120)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_bpf2_uninit(pBPF := input_pBPF; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4842)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_35019335c3a49ad7).

- [`audio\ma_bpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40930)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_bpf_config_init(format := input_format; channels := input_channels; sampleRate := input_sampleRate; cutoffFrequency := input_cutoffFrequency; order := input_order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4857)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dc93f3fe4703e2ab).

- [`audio\ma_bpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L38782)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_bpf_get_heap_size(pConfig := input_pConfig; pHeapSizeInBytes := input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4871)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_626020283f98994d).

- [`audio\ma_bpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37207)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_bpf_get_latency(pBPF := input_pBPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4877)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_312d4682c2af5533).

- [`audio\ma_bpf_init`](../../docs/core_catalog/bindings/audio.lm2#L38732)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_bpf_init(pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pBPF := input_pBPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4873)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_25479c63174e30dd).

- [`audio\ma_bpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L38746)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_bpf_init_preallocated(pConfig := input_pConfig; pHeap := input_pHeap; pBPF := input_pBPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4872)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d49e250402c439e7).

- [`audio\ma_bpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41330)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_bpf_node_config_init(channels := input_channels; sampleRate := input_sampleRate; cutoffFrequency := input_cutoffFrequency; order := input_order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10990)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5b0a7c19d8d1ebc4).

- [`audio\ma_bpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44063)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_bpf_node_init(pNodeGraph := input_pNodeGraph; pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pNode := input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10999)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bd1deb05a517ba40).

- [`audio\ma_bpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L38770)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_bpf_node_reinit(pConfig := input_pConfig; pNode := input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11000)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cd61181a663cb752).

- [`audio\ma_bpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42158)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_bpf_node_uninit(pNode := input_pNode; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11001)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fdd945e1511be68f).

- [`audio\ma_bpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42174)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_bpf_process_pcm_frames(pBPF := input_pBPF; pFramesOut := input_pFramesOut; pFramesIn := input_pFramesIn; frameCount := input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4876)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6df9476675e93d8e).

- [`audio\ma_bpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L38758)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_bpf_reinit(pConfig := input_pConfig; pBPF := input_pBPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4875)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_815f0add23d2cf4b).

- [`audio\ma_bpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42147)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_bpf_uninit(pBPF := input_pBPF; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4874)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0929828caa170db9).

<a id="family-audio-delay"></a>
### Delay and echo

| Arguments | Meaning and use |
| --- | --- |
| `pDelay`, `pDelayNode` | Filter/delay state or its graph node; retains history between blocks. |
| `pFramesIn`, `pFramesOut` | Input and output PCM data; size the buffers for the format, channels and requested frame or sample count. |
| `frameCount`, `channels`, `sampleRate` | PCM-frame block size, channel count, sample format and sample rate in Hz. |
| `delayInFrames`, `decay`, `value` | Delay length in PCM frames and decay factor; `value` sets the selected delay parameter. |
| `pConfig`, `pAllocationCallbacks` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_delay_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41299)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_delay_config_init(channels := input_channels; sampleRate := input_sampleRate; delayInFrames := input_delayInFrames; decay := input_decay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5018)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4dd298c4767760e8).

- [`audio\ma_delay_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L37265)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_delay_get_decay(pDelay := input_pDelay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5037)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fd068faa370c5be3).

- [`audio\ma_delay_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L37270)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_delay_get_dry(pDelay := input_pDelay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5035)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_32af88b26d3a152f).

- [`audio\ma_delay_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L37275)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_delay_get_wet(pDelay := input_pDelay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5033)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_550d54b72419c9ed).

- [`audio\ma_delay_init`](../../docs/core_catalog/bindings/audio.lm2#L39049)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_delay_init(pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pDelay := input_pDelay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5029)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_36db5ee6c1c037d5).

- [`audio\ma_delay_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41314)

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

  Source: [miniaudio.h:11102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11102) · [node_graph.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_19b4bb3fb8f23b05).

- [`audio\ma_delay_node_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L37285)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_delay_node_get_decay(pDelayNode := input_pDelayNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11118)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_37605cc4d409b4d0).

- [`audio\ma_delay_node_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L37290)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_delay_node_get_dry(pDelayNode := input_pDelayNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11116)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fe395108790c3b11).

- [`audio\ma_delay_node_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L37295)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_delay_node_get_wet(pDelayNode := input_pDelayNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11114)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ac515ad5e1a68e69).

- [`audio\ma_delay_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44095)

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

  Source: [miniaudio.h:11111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11111) · [node_graph.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e7dada42e3f608d4).

- [`audio\ma_delay_node_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L42733)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_delay_node_set_decay(pDelayNode := input_pDelayNode; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11117)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_841de1d61cd79994).

- [`audio\ma_delay_node_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L42739)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_delay_node_set_dry(pDelayNode := input_pDelayNode; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11115)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d5c08856866e9996).

- [`audio\ma_delay_node_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L42745)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_delay_node_set_wet(pDelayNode := input_pDelayNode; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11113)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_263794d73310664e).

- [`audio\ma_delay_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42722)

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

  Source: [miniaudio.h:11112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11112) · [node_graph.c:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3c9ae9b9519f2529).

- [`audio\ma_delay_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42761)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_delay_process_pcm_frames(pDelay := input_pDelay; pFramesOut := input_pFramesOut; pFramesIn := input_pFramesIn; frameCount := input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5031)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_294e09f03c70c041).

- [`audio\ma_delay_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L42699)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_delay_set_decay(pDelay := input_pDelay; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5036)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_34cff744c49a9ba6).

- [`audio\ma_delay_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L42705)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_delay_set_dry(pDelay := input_pDelay; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5034)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7d3f18a8fe1c95ab).

- [`audio\ma_delay_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L42711)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_delay_set_wet(pDelay := input_pDelay; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5032)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8565fb8781e90288).

- [`audio\ma_delay_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42688)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_delay_uninit(pDelay := input_pDelay; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5030)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8cb51506e4bda75a).

<a id="family-audio-equalizer"></a>
### Frequency-response equalization

| Arguments | Meaning and use |
| --- | --- |
| `pFilter`, `pNode` | Filter/delay state or its graph node; retains history between blocks. |
| `pFramesIn`, `pFramesOut` | Input and output PCM data; size the buffers for the format, channels and requested frame or sample count. |
| `frameCount`, `channels`, `format`, `sampleRate` | PCM-frame block size, channel count, sample format and sample rate in Hz. |
| `frequency`, `gainDB`, `q`, `shelfSlope` | Cutoff/center frequency in Hz, gain in dB, quality factor `q` or shelf slope. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_hishelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41091)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hishelf2_config_init(format := input_format; channels := input_channels; sampleRate := input_sampleRate; gainDB := input_gainDB; shelfSlope := input_shelfSlope; frequency := input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4987)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eb8c5cdce37ee216).

- [`audio\ma_hishelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39335)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hishelf2_get_heap_size(pConfig := input_pConfig; pHeapSizeInBytes := input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4994)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7f0ab69ad4746834).

- [`audio\ma_hishelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37388)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hishelf2_get_latency(pFilter := input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5000)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2515d3e9e609f551).

- [`audio\ma_hishelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L39297)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hishelf2_init(pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pFilter := input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4996)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_039456249d853f9d).

- [`audio\ma_hishelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39311)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hishelf2_init_preallocated(pConfig := input_pConfig; pHeap := input_pHeap; pFilter := input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4995)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_927d4e5be7adebe7).

- [`audio\ma_hishelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43381)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hishelf2_process_pcm_frames(pFilter := input_pFilter; pFramesOut := input_pFramesOut; pFramesIn := input_pFramesIn; frameCount := input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4999)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1622f46bc7206674).

- [`audio\ma_hishelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39323)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hishelf2_reinit(pConfig := input_pConfig; pFilter := input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4998)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_49c30f91819ca0fe).

- [`audio\ma_hishelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43365)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hishelf2_uninit(pFilter := input_pFilter; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4997)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6c1a3106b8ec8da2).

- [`audio\ma_hishelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41394)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hishelf_node_config_init(channels := input_channels; sampleRate := input_sampleRate; gainDB := input_gainDB; q := input_q; frequency := input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11082)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f3cc14e0489a414e).

- [`audio\ma_hishelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44111)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hishelf_node_init(pNodeGraph := input_pNodeGraph; pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pNode := input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11091)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f5f6787799c1e59e).

- [`audio\ma_hishelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39347)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hishelf_node_reinit(pConfig := input_pConfig; pNode := input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11092)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_835004481fa06ce1).

- [`audio\ma_hishelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43392)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hishelf_node_uninit(pNode := input_pNode; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11093)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2959a5965437e461).

- [`audio\ma_loshelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41110)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_loshelf2_config_init(format := input_format; channels := input_channels; sampleRate := input_sampleRate; gainDB := input_gainDB; shelfSlope := input_shelfSlope; frequency := input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4956)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_75add2890f10475d).

- [`audio\ma_loshelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39674)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_loshelf2_get_heap_size(pConfig := input_pConfig; pHeapSizeInBytes := input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4963)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fd97ca549bff5cc5).

- [`audio\ma_loshelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37443)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_loshelf2_get_latency(pFilter := input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4969)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6ec99b42ab45de90).

- [`audio\ma_loshelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L39636)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_loshelf2_init(pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pFilter := input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4965)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_505870fea12163ca).

- [`audio\ma_loshelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39650)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_loshelf2_init_preallocated(pConfig := input_pConfig; pHeap := input_pHeap; pFilter := input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4964)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a12ac573dc501057).

- [`audio\ma_loshelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43826)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_loshelf2_process_pcm_frames(pFilter := input_pFilter; pFramesOut := input_pFramesOut; pFramesIn := input_pFramesIn; frameCount := input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4968)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8e8e5f774cd2dd4b).

- [`audio\ma_loshelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39662)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_loshelf2_reinit(pConfig := input_pConfig; pFilter := input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4967)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c004d86957694cb1).

- [`audio\ma_loshelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43810)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_loshelf2_uninit(pFilter := input_pFilter; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4966)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_235d14bff0338350).

- [`audio\ma_loshelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41411)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_loshelf_node_config_init(channels := input_channels; sampleRate := input_sampleRate; gainDB := input_gainDB; q := input_q; frequency := input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11059)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_143891e3b3462727).

- [`audio\ma_loshelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44143)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_loshelf_node_init(pNodeGraph := input_pNodeGraph; pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pNode := input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11068)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6c7ec1519985b5c3).

- [`audio\ma_loshelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39686)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_loshelf_node_reinit(pConfig := input_pConfig; pNode := input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11069)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e0403f478f81dc63).

- [`audio\ma_loshelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43837)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_loshelf_node_uninit(pNode := input_pNode; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11070)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d69cb0e24afe2d25).

- [`audio\ma_peak2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41072)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_peak2_config_init(format := input_format; channels := input_channels; sampleRate := input_sampleRate; gainDB := input_gainDB; q := input_q; frequency := input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4925)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1be1b055b07388db).

- [`audio\ma_peak2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L40120)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_peak2_get_heap_size(pConfig := input_pConfig; pHeapSizeInBytes := input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4932)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f69ee4c50297bfdc).

- [`audio\ma_peak2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37602)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_peak2_get_latency(pFilter := input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4938)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7667bfe2a30957a0).

- [`audio\ma_peak2_init`](../../docs/core_catalog/bindings/audio.lm2#L40082)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_peak2_init(pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pFilter := input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4934)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_990c6a089889f176).

- [`audio\ma_peak2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L40096)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_peak2_init_preallocated(pConfig := input_pConfig; pHeap := input_pHeap; pFilter := input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4933)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dd827a65a03b43a2).

- [`audio\ma_peak2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44673)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_peak2_process_pcm_frames(pFilter := input_pFilter; pFramesOut := input_pFramesOut; pFramesIn := input_pFramesIn; frameCount := input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4937)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bab67edf3b61c8b7).

- [`audio\ma_peak2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L40108)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_peak2_reinit(pConfig := input_pConfig; pFilter := input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4936)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6f96eac3e3fefdc0).

- [`audio\ma_peak2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44657)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_peak2_uninit(pFilter := input_pFilter; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4935)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8b81211b8da8aa86).

- [`audio\ma_peak_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41428)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_peak_node_config_init(channels := input_channels; sampleRate := input_sampleRate; gainDB := input_gainDB; q := input_q; frequency := input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11036)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_24a6bfcb1586e992).

- [`audio\ma_peak_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44237)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_peak_node_init(pNodeGraph := input_pNodeGraph; pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pNode := input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11045)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_09ad9e98ec9f6455).

- [`audio\ma_peak_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L40132)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_peak_node_reinit(pConfig := input_pConfig; pNode := input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11046)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1c6af14e20ecd8f4).

- [`audio\ma_peak_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44684)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_peak_node_uninit(pNode := input_pNode; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11047)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_11e93fb1654a2dbb).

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

- [`audio\ma_hpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40897)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf1_config_init(format := input_format; channels := input_channels; sampleRate := input_sampleRate; cutoffFrequency := input_cutoffFrequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4746)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1967fcc8c16afc4c).

- [`audio\ma_hpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39399)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf1_get_heap_size(pConfig := input_pConfig; pHeapSizeInBytes := input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4761)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6723b32695c87456).

- [`audio\ma_hpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37398)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf1_get_latency(pHPF := input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4767)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b1621a9752d9f7a0).

- [`audio\ma_hpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L39361)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf1_init(pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pHPF := input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4763)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e9c7106eaa013121).

- [`audio\ma_hpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39375)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf1_init_preallocated(pConfig := input_pConfig; pHeap := input_pHeap; pLPF := input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4762)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d5f9705e50873729).

- [`audio\ma_hpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43419)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf1_process_pcm_frames(pHPF := input_pHPF; pFramesOut := input_pFramesOut; pFramesIn := input_pFramesIn; frameCount := input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4766)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_989d7867f1403097).

- [`audio\ma_hpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39387)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf1_reinit(pConfig := input_pConfig; pHPF := input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4765)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fe72f52fcf61aa49).

- [`audio\ma_hpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43403)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf1_uninit(pHPF := input_pHPF; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4764)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_06dd8d3cf922d63d).

- [`audio\ma_hpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40999)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf2_config_init(format := input_format; channels := input_channels; sampleRate := input_sampleRate; cutoffFrequency := input_cutoffFrequency; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4747)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_183d5158ccc48fc6).

- [`audio\ma_hpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39451)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf2_get_heap_size(pConfig := input_pConfig; pHeapSizeInBytes := input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4774)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_056b633c43e3da45).

- [`audio\ma_hpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37408)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf2_get_latency(pHPF := input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4780)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_67dacd07092da222).

- [`audio\ma_hpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L39413)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf2_init(pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pHPF := input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4776)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_008c88d97cfcb761).

- [`audio\ma_hpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39427)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf2_init_preallocated(pConfig := input_pConfig; pHeap := input_pHeap; pHPF := input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4775)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_36de7c16e0fa4b0d).

- [`audio\ma_hpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43446)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf2_process_pcm_frames(pHPF := input_pHPF; pFramesOut := input_pFramesOut; pFramesIn := input_pFramesIn; frameCount := input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4779)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1edbf765d9413b8d).

- [`audio\ma_hpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39439)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf2_reinit(pConfig := input_pConfig; pHPF := input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4778)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c116b8e88ef302c1).

- [`audio\ma_hpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43430)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf2_uninit(pHPF := input_pHPF; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4777)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_683430b3ce3a6cc4).

- [`audio\ma_hpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40947)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf_config_init(format := input_format; channels := input_channels; sampleRate := input_sampleRate; cutoffFrequency := input_cutoffFrequency; order := input_order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4792)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ad236c6649166306).

- [`audio\ma_hpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39515)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf_get_heap_size(pConfig := input_pConfig; pHeapSizeInBytes := input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4809)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_21e3932b005fe599).

- [`audio\ma_hpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37418)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf_get_latency(pHPF := input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4815)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6b5cb7a1f09ac96b).

- [`audio\ma_hpf_init`](../../docs/core_catalog/bindings/audio.lm2#L39465)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf_init(pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pHPF := input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4811)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c030bf6db5461086).

- [`audio\ma_hpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39479)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf_init_preallocated(pConfig := input_pConfig; pHeap := input_pHeap; pLPF := input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4810)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_aee378d8faf6eb03).

- [`audio\ma_hpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41345)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf_node_config_init(channels := input_channels; sampleRate := input_sampleRate; cutoffFrequency := input_cutoffFrequency; order := input_order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10967)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_451e5e6d2b47fb7b).

- [`audio\ma_hpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44127)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf_node_init(pNodeGraph := input_pNodeGraph; pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pNode := input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10976)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_37e015f743ea069a).

- [`audio\ma_hpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39503)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf_node_reinit(pConfig := input_pConfig; pNode := input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10977)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_aabdc56743371408).

- [`audio\ma_hpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43468)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf_node_uninit(pNode := input_pNode; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10978)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bfceadf2913c85ff).

- [`audio\ma_hpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43484)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf_process_pcm_frames(pHPF := input_pHPF; pFramesOut := input_pFramesOut; pFramesIn := input_pFramesIn; frameCount := input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4814)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_14cd2a43e1079f15).

- [`audio\ma_hpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39491)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf_reinit(pConfig := input_pConfig; pHPF := input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4813)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_77cb95ec628af8e8).

- [`audio\ma_hpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43457)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_hpf_uninit(pHPF := input_pHPF; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4812)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a5ca7881a4488fe8).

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

- [`audio\ma_lpf1_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L47735)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf1_clear_cache(pLPF := input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4677)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_381ffd9abd00d65e).

- [`audio\ma_lpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40912)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf1_config_init(format := input_format; channels := input_channels; sampleRate := input_sampleRate; cutoffFrequency := input_cutoffFrequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4657)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_356c2f516e75e827).

- [`audio\ma_lpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39738)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf1_get_heap_size(pConfig := input_pConfig; pHeapSizeInBytes := input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4672)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a4229bcf912495fe).

- [`audio\ma_lpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37453)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf1_get_latency(pLPF := input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4679)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_04624f16795bb035).

- [`audio\ma_lpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L39700)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf1_init(pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pLPF := input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4674)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_40f2930401a8e7bb).

- [`audio\ma_lpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39714)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf1_init_preallocated(pConfig := input_pConfig; pHeap := input_pHeap; pLPF := input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4673)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bbecfe8fea0196da).

- [`audio\ma_lpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43864)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf1_process_pcm_frames(pLPF := input_pLPF; pFramesOut := input_pFramesOut; pFramesIn := input_pFramesIn; frameCount := input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4678)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ee56066cfac874c3).

- [`audio\ma_lpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39726)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf1_reinit(pConfig := input_pConfig; pLPF := input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4676)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6615eb0932a4df20).

- [`audio\ma_lpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43848)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf1_uninit(pLPF := input_pLPF; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4675)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d68ef82de3687549).

- [`audio\ma_lpf2_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L47745)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf2_clear_cache(pLPF := input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4691)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eb1b973a8ff8ee07).

- [`audio\ma_lpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41016)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf2_config_init(format := input_format; channels := input_channels; sampleRate := input_sampleRate; cutoffFrequency := input_cutoffFrequency; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4658)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_34e29b148af3d893).

- [`audio\ma_lpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39790)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf2_get_heap_size(pConfig := input_pConfig; pHeapSizeInBytes := input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4686)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2237b1fc20dd11af).

- [`audio\ma_lpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37463)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf2_get_latency(pLPF := input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4693)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_21ad37b69b100aa5).

- [`audio\ma_lpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L39752)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf2_init(pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pLPF := input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4688)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b9b5dce9ace274f2).

- [`audio\ma_lpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39766)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf2_init_preallocated(pConfig := input_pConfig; pHeap := input_pHeap; pHPF := input_pHPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4687)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_33a9538fa20e1d9f).

- [`audio\ma_lpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43891)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf2_process_pcm_frames(pLPF := input_pLPF; pFramesOut := input_pFramesOut; pFramesIn := input_pFramesIn; frameCount := input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4692)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a649ab06feb7b9e1).

- [`audio\ma_lpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39778)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf2_reinit(pConfig := input_pConfig; pLPF := input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4690)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4fbb70f03de1080e).

- [`audio\ma_lpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43875)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf2_uninit(pLPF := input_pLPF; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4689)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0bfc9750cdf9c486).

- [`audio\ma_lpf_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L47725)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf_clear_cache(pLPF := input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4727)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8683bc0b83315f8f).

- [`audio\ma_lpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40964)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf_config_init(format := input_format; channels := input_channels; sampleRate := input_sampleRate; cutoffFrequency := input_cutoffFrequency; order := input_order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4705)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_aaf089216e2ff744).

- [`audio\ma_lpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39854)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf_get_heap_size(pConfig := input_pConfig; pHeapSizeInBytes := input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4722)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c744461ae794c69f).

- [`audio\ma_lpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37473)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf_get_latency(pLPF := input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4729)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3e13466f1f5d141b).

- [`audio\ma_lpf_init`](../../docs/core_catalog/bindings/audio.lm2#L39804)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf_init(pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pLPF := input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4724)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7df4c4eddbfab38c).

- [`audio\ma_lpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39818)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf_init_preallocated(pConfig := input_pConfig; pHeap := input_pHeap; pLPF := input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4723)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_14f2225f6b877316).

- [`audio\ma_lpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41360)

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

  Source: [miniaudio.h:10944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10944) · [node_graph.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_27d262449720761c).

- [`audio\ma_lpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44159)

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

  Source: [miniaudio.h:10953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10953) · [node_graph.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_27a84a18f527813d).

- [`audio\ma_lpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39842)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf_node_reinit(pConfig := input_pConfig; pNode := input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10954)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9a638dc3ea49e50c).

- [`audio\ma_lpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43913)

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

  Source: [miniaudio.h:10955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10955) · [node_graph.c:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_59c8363983393daf).

- [`audio\ma_lpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43929)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf_process_pcm_frames(pLPF := input_pLPF; pFramesOut := input_pFramesOut; pFramesIn := input_pFramesIn; frameCount := input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4728)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5904060f2a4ba5d8).

- [`audio\ma_lpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39830)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf_reinit(pConfig := input_pConfig; pLPF := input_pLPF)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4726)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b83e6491ce14ed71).

- [`audio\ma_lpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43902)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_lpf_uninit(pLPF := input_pLPF; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4725)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_86316781cd147e0d).

<a id="family-audio-notch"></a>
### Notch filters

| Arguments | Meaning and use |
| --- | --- |
| `pFilter`, `pNode` | Filter/delay state or its graph node; retains history between blocks. |
| `pFramesIn`, `pFramesOut` | Input and output PCM data; size the buffers for the format, channels and requested frame or sample count. |
| `frameCount`, `channels`, `format`, `sampleRate` | PCM-frame block size, channel count, sample format and sample rate in Hz. |
| `frequency`, `q` | Cutoff/center frequency in Hz, gain in dB, quality factor `q` or shelf slope. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_notch2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41033)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_notch2_config_init(format := input_format; channels := input_channels; sampleRate := input_sampleRate; q := input_q; frequency := input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4894)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5727c5c57395e5b9).

- [`audio\ma_notch2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L40032)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_notch2_get_heap_size(pConfig := input_pConfig; pHeapSizeInBytes := input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4901)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ff861ef6b2869495).

- [`audio\ma_notch2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37549)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_notch2_get_latency(pFilter := input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4907)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_21f871748259a20e).

- [`audio\ma_notch2_init`](../../docs/core_catalog/bindings/audio.lm2#L39994)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_notch2_init(pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pFilter := input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4903)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5ae4b38283425674).

- [`audio\ma_notch2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L40008)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_notch2_init_preallocated(pConfig := input_pConfig; pHeap := input_pHeap; pFilter := input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4902)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f35d71e6b1736fef).

- [`audio\ma_notch2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44371)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_notch2_process_pcm_frames(pFilter := input_pFilter; pFramesOut := input_pFramesOut; pFramesIn := input_pFramesIn; frameCount := input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4906)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_48e7494f55cdeb9f).

- [`audio\ma_notch2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L40020)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_notch2_reinit(pConfig := input_pConfig; pFilter := input_pFilter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4905)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a10e5d6d25a0100b).

- [`audio\ma_notch2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44355)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_notch2_uninit(pFilter := input_pFilter; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:4904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4904)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5fe5b7bfbdfcd9e5).

- [`audio\ma_notch_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41376)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_notch_node_config_init(channels := input_channels; sampleRate := input_sampleRate; q := input_q; frequency := input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11013)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a965eb5f959f94c9).

- [`audio\ma_notch_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44221)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_notch_node_init(pNodeGraph := input_pNodeGraph; pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pNode := input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11022)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_28af2433d72e5df5).

- [`audio\ma_notch_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L40044)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_notch_node_reinit(pConfig := input_pConfig; pNode := input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11023)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3e65afcebb5d34f2).

- [`audio\ma_notch_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44382)

  **Call shape:**

  ```lm2
  audio\miniaudio\ma_notch_node_uninit(pNode := input_pNode; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11024)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_15ee2d0a1a3e00b1).

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
