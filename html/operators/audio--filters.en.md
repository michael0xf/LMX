# Filters and effects

Filters and effects — the miniaudio library.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A filter is prepared from the sample rate and its coefficients or frequency parameters. The same object then processes successive PCM blocks while retaining history. Corresponding node variants integrate it into a processing graph.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_miniaudio.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L40562) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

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

- [`audio\ma_biquad_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L54092)

  **Call shape [`ma_biquad_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L54092):**

  ```lm2
  audio\miniaudio\ma_biquad_clear_cache(input_pBQ)
  ```

  **Implementation in header:** [miniaudio.h:47541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47541) · [LMX adapter: audio.lm2:54086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54086)

  Source: [miniaudio.h:4638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4638) · [LMX adapter: audio.lm2:54086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54086) · [miniaudio.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4631) · [LMX adapter: audio.lm2:54086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54086)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f190cee45e725c6a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43292)

  **Call shape [`ma_biquad_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43292):**

  ```lm2
  audio\miniaudio\ma_biquad_config_init(input_format input_channels input_b0 input_b1 input_b2 input_a0 input_a1 input_a2)
  ```

  **Implementation in header:** [miniaudio.h:47352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47352) · [LMX adapter: audio.lm2:43272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43272)

  Source: [miniaudio.h:4614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4614) · [LMX adapter: audio.lm2:43272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43272) · [miniaudio.h:47352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47352) · [LMX adapter: audio.lm2:43272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43272)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9ae59c92f9b3fbdf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L44683)

  **Call shape [`ma_biquad_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L44683):**

  ```lm2
  audio\miniaudio\ma_biquad_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_00dc8acd6a19de15"></a>
  **LMX example · `ma_biquad_get_heap_size`**

  A second-order filter section stores two intermediate values per channel. Check a 32-byte stereo allowance.

  ```lm2
  BiquadBudget:
      const: @audio\miniaudio\ma_biquad_config: stereo
      return: int
      run:
          size_t: bytes := 0
          audio\miniaudio\ma_result: status := audio\miniaudio\ma_biquad_get_heap_size(stereo, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 32
  ```

  The query includes coefficient size and alignment. Compare the size only after a successful query.

  **Implementation in header:** [miniaudio.h:47407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47407) · [LMX adapter: audio.lm2:44674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44674)

  Source: [miniaudio.h:4633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4633) · [LMX adapter: audio.lm2:44674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44674) · [miniaudio.h:4612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4612) · [LMX adapter: audio.lm2:44674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44674)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_00dc8acd6a19de15).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52920)

  **Call shape [`ma_biquad_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52920):**

  ```lm2
  audio\miniaudio\ma_biquad_get_latency(input_pBQ)
  ```

  **Implementation in header:** [miniaudio.h:47658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47658) · [LMX adapter: audio.lm2:52914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52914)

  Source: [miniaudio.h:4640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4640) · [LMX adapter: audio.lm2:52914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52914) · [miniaudio.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4631) · [LMX adapter: audio.lm2:52914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52914)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f72720af97c3ea74).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_init`](../../docs/core_catalog/bindings/audio.lm2#L44642)

  **Call shape [`ma_biquad_init`](../../docs/core_catalog/bindings/audio.lm2#L44642):**

  ```lm2
  audio\miniaudio\ma_biquad_init(input_pConfig input_pAllocationCallbacks input_pBQ)
  ```

  **Implementation in header:** [miniaudio.h:47453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47453) · [LMX adapter: audio.lm2:44630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44630)

  Source: [miniaudio.h:4635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4635) · [LMX adapter: audio.lm2:44630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44630) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:44630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44630)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0f513f45b1a8576a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L44625)

  **Call shape [`ma_biquad_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L44625):**

  ```lm2
  audio\miniaudio\ma_biquad_init_preallocated(input_pConfig input_pHeap input_pBQ)
  ```

  **Implementation in header:** [miniaudio.h:47428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47428) · [LMX adapter: audio.lm2:44613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44613)

  Source: [miniaudio.h:4634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4634) · [LMX adapter: audio.lm2:44613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44613) · [miniaudio.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4631) · [LMX adapter: audio.lm2:44613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44613)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8b20adc3a45235d3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43799)

  **Call shape [`ma_biquad_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43799):**

  ```lm2
  audio\miniaudio\ma_biquad_node_config_init(input_channels input_b0 input_b1 input_b2 input_a0 input_a1 input_a2)
  ```

  **Implementation in header:** [miniaudio.h:75926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75926) · [LMX adapter: audio.lm2:43781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43781)

  Source: [miniaudio.h:10921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10921) · [LMX adapter: audio.lm2:43781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43781) · [miniaudio.h:75926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75926) · [LMX adapter: audio.lm2:43781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43781)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fcf04d087deddb30).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49333)

  **Call shape [`ma_biquad_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49333):**

  ```lm2
  audio\miniaudio\ma_biquad_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:75955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75955) · [LMX adapter: audio.lm2:49318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49318)

  Source: [miniaudio.h:10930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10930) · [LMX adapter: audio.lm2:49318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49318) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:49318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49318)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c9db99963fa67328).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L44669)

  **Call shape [`ma_biquad_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L44669):**

  ```lm2
  audio\miniaudio\ma_biquad_node_reinit(input_pConfig input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:75992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75992) · [LMX adapter: audio.lm2:44661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44661)

  Source: [miniaudio.h:10931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10931) · [LMX adapter: audio.lm2:44661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44661) · [miniaudio.h:4612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4612) · [LMX adapter: audio.lm2:44661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44661)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_162bc97e6f77eb65).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47160)

  **Call shape [`ma_biquad_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47160):**

  ```lm2
  audio\miniaudio\ma_biquad_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:76001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76001) · [LMX adapter: audio.lm2:47153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47153)

  Source: [miniaudio.h:10932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10932) · [LMX adapter: audio.lm2:47153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47153) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:47153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47153)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5eb27ebac3e4f443).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47179)

  **Call shape [`ma_biquad_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47179):**

  ```lm2
  audio\miniaudio\ma_biquad_process_pcm_frames(input_pBQ input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:47622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47622) · [LMX adapter: audio.lm2:47165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47165)

  Source: [miniaudio.h:4639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4639) · [LMX adapter: audio.lm2:47165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47165) · [miniaudio.h:47622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47622) · [LMX adapter: audio.lm2:47165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47165)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_49bb00bc440ee8ea).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_reinit`](../../docs/core_catalog/bindings/audio.lm2#L44656)

  **Call shape [`ma_biquad_reinit`](../../docs/core_catalog/bindings/audio.lm2#L44656):**

  ```lm2
  audio\miniaudio\ma_biquad_reinit(input_pConfig input_pBQ)
  ```

  **Implementation in header:** [miniaudio.h:47494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47494) · [LMX adapter: audio.lm2:44647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44647)

  Source: [miniaudio.h:4637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4637) · [LMX adapter: audio.lm2:44647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44647) · [miniaudio.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4631) · [LMX adapter: audio.lm2:44647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44647)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7aa9208c1931da4d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_biquad_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47192)

  **Call shape [`ma_biquad_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47192):**

  ```lm2
  audio\miniaudio\ma_biquad_uninit(input_pBQ input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:47483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47483) · [LMX adapter: audio.lm2:47184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47184)

  Source: [miniaudio.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4636) · [LMX adapter: audio.lm2:47184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47184) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:47184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47184)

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

- [`audio\ma_bpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43380)

  **Call shape [`ma_bpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43380):**

  ```lm2
  audio\miniaudio\ma_bpf2_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_q)
  ```

  **Implementation in header:** [miniaudio.h:49384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49384) · [LMX adapter: audio.lm2:43369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43369)

  Source: [miniaudio.h:4832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4832) · [LMX adapter: audio.lm2:43369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43369) · [miniaudio.h:49384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49384) · [LMX adapter: audio.lm2:43369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43369)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c4bcccb63fed64b2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L44745)

  **Call shape [`ma_bpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L44745):**

  ```lm2
  audio\miniaudio\ma_bpf2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Implementation in header:** [miniaudio.h:49434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49434) · [LMX adapter: audio.lm2:44736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44736)

  Source: [miniaudio.h:4839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4839) · [LMX adapter: audio.lm2:44736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44736) · [miniaudio.h:49434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49434) · [LMX adapter: audio.lm2:44736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44736)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_29b7723d7c9ca523).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52942)

  **Call shape [`ma_bpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52942):**

  ```lm2
  audio\miniaudio\ma_bpf2_get_latency(input_pBPF)
  ```

  **Implementation in header:** [miniaudio.h:49542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49542) · [LMX adapter: audio.lm2:52936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52936)

  Source: [miniaudio.h:4845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4845) · [LMX adapter: audio.lm2:52936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52936) · [miniaudio.h:49542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49542) · [LMX adapter: audio.lm2:52936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52936)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fa3165b137ca57cf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L44717)

  **Call shape [`ma_bpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L44717):**

  ```lm2
  audio\miniaudio\ma_bpf2_init(input_pConfig input_pAllocationCallbacks input_pBPF)
  ```

  **Implementation in header:** [miniaudio.h:49466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49466) · [LMX adapter: audio.lm2:44705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44705)

  Source: [miniaudio.h:4841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4841) · [LMX adapter: audio.lm2:44705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44705) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:44705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44705)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_83162cc1413d97a4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L44700)

  **Call shape [`ma_bpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L44700):**

  ```lm2
  audio\miniaudio\ma_bpf2_init_preallocated(input_pConfig input_pHeap input_pBPF)
  ```

  **Implementation in header:** [miniaudio.h:49442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49442) · [LMX adapter: audio.lm2:44688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44688)

  Source: [miniaudio.h:4840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4840) · [LMX adapter: audio.lm2:44688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44688) · [miniaudio.h:49442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49442) · [LMX adapter: audio.lm2:44688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44688)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cf5e601e5e9c7a86).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47211)

  **Call shape [`ma_bpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47211):**

  ```lm2
  audio\miniaudio\ma_bpf2_process_pcm_frames(input_pBPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:49533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49533) · [LMX adapter: audio.lm2:47197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47197)

  Source: [miniaudio.h:4844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4844) · [LMX adapter: audio.lm2:47197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47197) · [miniaudio.h:49533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49533) · [LMX adapter: audio.lm2:47197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47197)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8ef36fa34aa47095).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L44731)

  **Call shape [`ma_bpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L44731):**

  ```lm2
  audio\miniaudio\ma_bpf2_reinit(input_pConfig input_pBPF)
  ```

  **Implementation in header:** [miniaudio.h:49505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49505) · [LMX adapter: audio.lm2:44722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44722)

  Source: [miniaudio.h:4843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4843) · [LMX adapter: audio.lm2:44722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44722) · [miniaudio.h:49505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49505) · [LMX adapter: audio.lm2:44722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44722)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0b5bf6b3b777e4d9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47224)

  **Call shape [`ma_bpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47224):**

  ```lm2
  audio\miniaudio\ma_bpf2_uninit(input_pBPF input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:49496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49496) · [LMX adapter: audio.lm2:47216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47216)

  Source: [miniaudio.h:4842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4842) · [LMX adapter: audio.lm2:47216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47216) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:47216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47216)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_35019335c3a49ad7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43507)

  **Call shape [`ma_bpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43507):**

  ```lm2
  audio\miniaudio\ma_bpf_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  **Implementation in header:** [miniaudio.h:49552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49552) · [LMX adapter: audio.lm2:43495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43495)

  Source: [miniaudio.h:4857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4857) · [LMX adapter: audio.lm2:43495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43495) · [miniaudio.h:49552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49552) · [LMX adapter: audio.lm2:43495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43495)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dc93f3fe4703e2ab).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L44820)

  **Call shape [`ma_bpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L44820):**

  ```lm2
  audio\miniaudio\ma_bpf_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_626020283f98994d"></a>
  **LMX example · `ma_bpf_get_heap_size`**

  Configure a second-order band-pass filter at 1000 Hz for speech. Test a 256-byte allowance.

  ```lm2
  VoiceBand:
      const: @audio\miniaudio\ma_bpf_config: speech
      return: int
      run:
          size_t: bytes := 0
          audio\miniaudio\ma_result: status := audio\miniaudio\ma_bpf_get_heap_size(speech, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 256
  ```

  Changing filter order can change the number of sections, so repeat the size query after a change.

  **Implementation in header:** [miniaudio.h:49711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49711) · [LMX adapter: audio.lm2:44811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44811)

  Source: [miniaudio.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4871) · [LMX adapter: audio.lm2:44811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44811) · [miniaudio.h:49711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49711) · [LMX adapter: audio.lm2:44811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44811)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_626020283f98994d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52931)

  **Call shape [`ma_bpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L52931):**

  ```lm2
  audio\miniaudio\ma_bpf_get_latency(input_pBPF)
  ```

  **Implementation in header:** [miniaudio.h:49855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49855) · [LMX adapter: audio.lm2:52925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52925)

  Source: [miniaudio.h:4877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4877) · [LMX adapter: audio.lm2:52925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52925) · [miniaudio.h:49855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49855) · [LMX adapter: audio.lm2:52925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52925)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_312d4682c2af5533).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_init`](../../docs/core_catalog/bindings/audio.lm2#L44779)

  **Call shape [`ma_bpf_init`](../../docs/core_catalog/bindings/audio.lm2#L44779):**

  ```lm2
  audio\miniaudio\ma_bpf_init(input_pConfig input_pAllocationCallbacks input_pBPF)
  ```

  **Implementation in header:** [miniaudio.h:49743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49743) · [LMX adapter: audio.lm2:44767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44767)

  Source: [miniaudio.h:4873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4873) · [LMX adapter: audio.lm2:44767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44767) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:44767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44767)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_25479c63174e30dd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L44762)

  **Call shape [`ma_bpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L44762):**

  ```lm2
  audio\miniaudio\ma_bpf_init_preallocated(input_pConfig input_pHeap input_pBPF)
  ```

  **Implementation in header:** [miniaudio.h:49732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49732) · [LMX adapter: audio.lm2:44750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44750)

  Source: [miniaudio.h:4872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4872) · [LMX adapter: audio.lm2:44750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44750) · [miniaudio.h:49732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49732) · [LMX adapter: audio.lm2:44750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44750)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d49e250402c439e7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43871)

  **Call shape [`ma_bpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43871):**

  ```lm2
  audio\miniaudio\ma_bpf_node_config_init(input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  **Implementation in header:** [miniaudio.h:76207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76207) · [LMX adapter: audio.lm2:43861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43861)

  Source: [miniaudio.h:10990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10990) · [LMX adapter: audio.lm2:43861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43861) · [miniaudio.h:76207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76207) · [LMX adapter: audio.lm2:43861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43861)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5b0a7c19d8d1ebc4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49353)

  **Call shape [`ma_bpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49353):**

  ```lm2
  audio\miniaudio\ma_bpf_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:76236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76236) · [LMX adapter: audio.lm2:49338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49338)

  Source: [miniaudio.h:10999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10999) · [LMX adapter: audio.lm2:49338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49338) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:49338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49338)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bd1deb05a517ba40).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L44806)

  **Call shape [`ma_bpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L44806):**

  ```lm2
  audio\miniaudio\ma_bpf_node_reinit(input_pConfig input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:76273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76273) · [LMX adapter: audio.lm2:44798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44798)

  Source: [miniaudio.h:11000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11000) · [LMX adapter: audio.lm2:44798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44798) · [miniaudio.h:76273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76273) · [LMX adapter: audio.lm2:44798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44798)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cd61181a663cb752).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47236)

  **Call shape [`ma_bpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47236):**

  ```lm2
  audio\miniaudio\ma_bpf_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:76284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76284) · [LMX adapter: audio.lm2:47229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47229)

  Source: [miniaudio.h:11001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11001) · [LMX adapter: audio.lm2:47229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47229) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:47229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47229)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fdd945e1511be68f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47255)

  **Call shape [`ma_bpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47255):**

  ```lm2
  audio\miniaudio\ma_bpf_process_pcm_frames(input_pBPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:49795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49795) · [LMX adapter: audio.lm2:47241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47241)

  Source: [miniaudio.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4876) · [LMX adapter: audio.lm2:47241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47241) · [miniaudio.h:49795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49795) · [LMX adapter: audio.lm2:47241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47241)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6df9476675e93d8e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L44793)

  **Call shape [`ma_bpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L44793):**

  ```lm2
  audio\miniaudio\ma_bpf_reinit(input_pConfig input_pBPF)
  ```

  **Implementation in header:** [miniaudio.h:49790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49790) · [LMX adapter: audio.lm2:44784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44784)

  Source: [miniaudio.h:4875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4875) · [LMX adapter: audio.lm2:44784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44784) · [miniaudio.h:49790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49790) · [LMX adapter: audio.lm2:44784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-44784)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_815f0add23d2cf4b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_bpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47268)

  **Call shape [`ma_bpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47268):**

  ```lm2
  audio\miniaudio\ma_bpf_uninit(input_pBPF input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:49773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49773) · [LMX adapter: audio.lm2:47260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47260)

  Source: [miniaudio.h:4874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4874) · [LMX adapter: audio.lm2:47260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47260) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:47260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47260)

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

- [`audio\ma_delay_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43913)

  **Call shape [`ma_delay_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43913):**

  ```lm2
  audio\miniaudio\ma_delay_config_init(input_channels input_sampleRate input_delayInFrames input_decay)
  ```

  **Implementation in header:** [miniaudio.h:50563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50563) · [LMX adapter: audio.lm2:43904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43904)

  Source: [miniaudio.h:5018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5018) · [LMX adapter: audio.lm2:43904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43904) · [miniaudio.h:50563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50563) · [LMX adapter: audio.lm2:43904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43904)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4dd298c4767760e8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L53007)

  **Call shape [`ma_delay_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L53007):**

  ```lm2
  audio\miniaudio\ma_delay_get_decay(input_pDelay)
  ```

  **Implementation in header:** [miniaudio.h:50707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50707) · [LMX adapter: audio.lm2:53001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53001)

  Source: [miniaudio.h:5037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5037) · [LMX adapter: audio.lm2:53001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53001) · [miniaudio.h:5027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5027) · [LMX adapter: audio.lm2:53001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53001)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fd068faa370c5be3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L53013)

  **Call shape [`ma_delay_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L53013):**

  ```lm2
  audio\miniaudio\ma_delay_get_dry(input_pDelay)
  ```

  <a id="worked-capi_32af88b26d3a152f"></a>
  **LMX example · `ma_delay_get_dry`**

  When adding an echo, some audio passes through without delay. Find that contribution for a sample of 0.8.

  ```lm2
  DirectSignal:
      const: @audio\miniaudio\ma_delay: delay
      return: float
      run:
          float: dry := audio\miniaudio\ma_delay_get_dry(delay)
          return: dry * 0.8
  ```

  With dry gain 0.5 the contribution is 0.4. The echo is added separately.

  **Implementation in header:** [miniaudio.h:50689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50689) · [LMX adapter: audio.lm2:53001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53001)

  Source: [miniaudio.h:5035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5035) · [LMX adapter: audio.lm2:53001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53001) · [miniaudio.h:5027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5027) · [LMX adapter: audio.lm2:53001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53001)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_32af88b26d3a152f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L53019)

  **Call shape [`ma_delay_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L53019):**

  ```lm2
  audio\miniaudio\ma_delay_get_wet(input_pDelay)
  ```

  **Implementation in header:** [miniaudio.h:50671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50671) · [LMX adapter: audio.lm2:53001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53001)

  Source: [miniaudio.h:5033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5033) · [LMX adapter: audio.lm2:53001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53001) · [miniaudio.h:5027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5027) · [LMX adapter: audio.lm2:53001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53001)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_550d54b72419c9ed).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_init`](../../docs/core_catalog/bindings/audio.lm2#L45130)

  **Call shape [`ma_delay_init`](../../docs/core_catalog/bindings/audio.lm2#L45130):**

  ```lm2
  audio\miniaudio\ma_delay_init(input_pConfig input_pAllocationCallbacks input_pDelay)
  ```

  **Implementation in header:** [miniaudio.h:50580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50580) · [LMX adapter: audio.lm2:45118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45118)

  Source: [miniaudio.h:5029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5029) · [LMX adapter: audio.lm2:45118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45118) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:45118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45118)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_36db5ee6c1c037d5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43926)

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

  Use an available audio device and the arguments specified in the source. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_delay_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43926):**

  ```lm2
  audio\miniaudio\ma_delay_node_config_init(input_channels input_sampleRate input_delayInFrames input_decay)
  ```

  **Implementation in header:** [miniaudio.h:76676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76676) · [LMX adapter: audio.lm2:43917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43917)

  Source: [miniaudio.h:11102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11102) · [LMX adapter: audio.lm2:43917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43917) · [node_graph.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=en#line-130)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_19b4bb3fb8f23b05).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_node_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L53030)

  **Call shape [`ma_delay_node_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L53030):**

  ```lm2
  audio\miniaudio\ma_delay_node_get_decay(input_pDelayNode)
  ```

  **Implementation in header:** [miniaudio.h:76791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76791) · [LMX adapter: audio.lm2:53024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53024)

  Source: [miniaudio.h:11118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11118) · [LMX adapter: audio.lm2:53024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53024) · [miniaudio.h:76791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76791) · [LMX adapter: audio.lm2:53024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53024)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_37605cc4d409b4d0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_node_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L53036)

  **Call shape [`ma_delay_node_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L53036):**

  ```lm2
  audio\miniaudio\ma_delay_node_get_dry(input_pDelayNode)
  ```

  **Implementation in header:** [miniaudio.h:76773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76773) · [LMX adapter: audio.lm2:53024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53024)

  Source: [miniaudio.h:11116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11116) · [LMX adapter: audio.lm2:53024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53024) · [miniaudio.h:76773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76773) · [LMX adapter: audio.lm2:53024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53024)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fe395108790c3b11).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_node_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L53042)

  **Call shape [`ma_delay_node_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L53042):**

  ```lm2
  audio\miniaudio\ma_delay_node_get_wet(input_pDelayNode)
  ```

  **Implementation in header:** [miniaudio.h:76755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76755) · [LMX adapter: audio.lm2:53024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53024)

  Source: [miniaudio.h:11114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11114) · [LMX adapter: audio.lm2:53024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53024) · [miniaudio.h:76755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76755) · [LMX adapter: audio.lm2:53024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53024)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ac515ad5e1a68e69).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49393)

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

  Use an available audio device and the arguments specified in the source. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_delay_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49393):**

  ```lm2
  audio\miniaudio\ma_delay_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pDelayNode)
  ```

  **Implementation in header:** [miniaudio.h:76705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76705) · [LMX adapter: audio.lm2:49378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49378)

  Source: [miniaudio.h:11111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11111) · [LMX adapter: audio.lm2:49378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49378) · [node_graph.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=en#line-132)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e7dada42e3f608d4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_node_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L47862)

  **Call shape [`ma_delay_node_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L47862):**

  ```lm2
  audio\miniaudio\ma_delay_node_set_decay(input_pDelayNode input_value)
  ```

  **Implementation in header:** [miniaudio.h:76782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76782) · [LMX adapter: audio.lm2:47855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47855)

  Source: [miniaudio.h:11117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11117) · [LMX adapter: audio.lm2:47855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47855) · [miniaudio.h:76782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76782) · [LMX adapter: audio.lm2:47855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47855)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_841de1d61cd79994).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_node_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L47869)

  **Call shape [`ma_delay_node_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L47869):**

  ```lm2
  audio\miniaudio\ma_delay_node_set_dry(input_pDelayNode input_value)
  ```

  **Implementation in header:** [miniaudio.h:76764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76764) · [LMX adapter: audio.lm2:47855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47855)

  Source: [miniaudio.h:11115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11115) · [LMX adapter: audio.lm2:47855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47855) · [miniaudio.h:76764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76764) · [LMX adapter: audio.lm2:47855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47855)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d5c08856866e9996).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_node_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L47876)

  **Call shape [`ma_delay_node_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L47876):**

  ```lm2
  audio\miniaudio\ma_delay_node_set_wet(input_pDelayNode input_value)
  ```

  **Implementation in header:** [miniaudio.h:76746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76746) · [LMX adapter: audio.lm2:47855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47855)

  Source: [miniaudio.h:11113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11113) · [LMX adapter: audio.lm2:47855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47855) · [miniaudio.h:76746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76746) · [LMX adapter: audio.lm2:47855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47855)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_263794d73310664e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47889)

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

  Use an available audio device and the arguments specified in the source. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_delay_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47889):**

  ```lm2
  audio\miniaudio\ma_delay_node_uninit(input_pDelayNode input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:76735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76735) · [LMX adapter: audio.lm2:47881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47881)

  Source: [miniaudio.h:11112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11112) · [LMX adapter: audio.lm2:47881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47881) · [node_graph.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=en#line-238)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3c9ae9b9519f2529).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47908)

  **Call shape [`ma_delay_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47908):**

  ```lm2
  audio\miniaudio\ma_delay_process_pcm_frames(input_pDelay input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:50619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50619) · [LMX adapter: audio.lm2:47894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47894)

  Source: [miniaudio.h:5031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5031) · [LMX adapter: audio.lm2:47894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47894) · [miniaudio.h:50619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50619) · [LMX adapter: audio.lm2:47894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47894)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_294e09f03c70c041).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L47836)

  **Call shape [`ma_delay_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L47836):**

  ```lm2
  audio\miniaudio\ma_delay_set_decay(input_pDelay input_value)
  ```

  **Implementation in header:** [miniaudio.h:50698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50698) · [LMX adapter: audio.lm2:47829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47829)

  Source: [miniaudio.h:5036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5036) · [LMX adapter: audio.lm2:47829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47829) · [miniaudio.h:5027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5027) · [LMX adapter: audio.lm2:47829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47829)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_34cff744c49a9ba6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L47843)

  **Call shape [`ma_delay_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L47843):**

  ```lm2
  audio\miniaudio\ma_delay_set_dry(input_pDelay input_value)
  ```

  **Implementation in header:** [miniaudio.h:50680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50680) · [LMX adapter: audio.lm2:47829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47829)

  Source: [miniaudio.h:5034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5034) · [LMX adapter: audio.lm2:47829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47829) · [miniaudio.h:5027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5027) · [LMX adapter: audio.lm2:47829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47829)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7d3f18a8fe1c95ab).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L47850)

  **Call shape [`ma_delay_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L47850):**

  ```lm2
  audio\miniaudio\ma_delay_set_wet(input_pDelay input_value)
  ```

  **Implementation in header:** [miniaudio.h:50662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50662) · [LMX adapter: audio.lm2:47829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47829)

  Source: [miniaudio.h:5032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5032) · [LMX adapter: audio.lm2:47829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47829) · [miniaudio.h:5027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5027) · [LMX adapter: audio.lm2:47829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47829)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8565fb8781e90288).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_delay_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47921)

  **Call shape [`ma_delay_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47921):**

  ```lm2
  audio\miniaudio\ma_delay_uninit(input_pDelay input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:50610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50610) · [LMX adapter: audio.lm2:47913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47913)

  Source: [miniaudio.h:5030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5030) · [LMX adapter: audio.lm2:47913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47913) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:47913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47913)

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

- [`audio\ma_hishelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43474)

  **Call shape [`ma_hishelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43474):**

  ```lm2
  audio\miniaudio\ma_hishelf2_config_init(input_format input_channels input_sampleRate input_gainDB input_shelfSlope input_frequency)
  ```

  **Implementation in header:** [miniaudio.h:50391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50391) · [LMX adapter: audio.lm2:43462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43462)

  Source: [miniaudio.h:4987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4987) · [LMX adapter: audio.lm2:43462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43462) · [miniaudio.h:50391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50391) · [LMX adapter: audio.lm2:43462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43462)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eb8c5cdce37ee216).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45459)

  **Call shape [`ma_hishelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45459):**

  ```lm2
  audio\miniaudio\ma_hishelf2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Implementation in header:** [miniaudio.h:50441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50441) · [LMX adapter: audio.lm2:45450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45450)

  Source: [miniaudio.h:4994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4994) · [LMX adapter: audio.lm2:45450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45450) · [miniaudio.h:50441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50441) · [LMX adapter: audio.lm2:45450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45450)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7f0ab69ad4746834).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53144)

  **Call shape [`ma_hishelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53144):**

  ```lm2
  audio\miniaudio\ma_hishelf2_get_latency(input_pFilter)
  ```

  **Implementation in header:** [miniaudio.h:50549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50549) · [LMX adapter: audio.lm2:53138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53138)

  Source: [miniaudio.h:5000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5000) · [LMX adapter: audio.lm2:53138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53138) · [miniaudio.h:50549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50549) · [LMX adapter: audio.lm2:53138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53138)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2515d3e9e609f551).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L45431)

  **Call shape [`ma_hishelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L45431):**

  ```lm2
  audio\miniaudio\ma_hishelf2_init(input_pConfig input_pAllocationCallbacks input_pFilter)
  ```

  **Implementation in header:** [miniaudio.h:50473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50473) · [LMX adapter: audio.lm2:45419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45419)

  Source: [miniaudio.h:4996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4996) · [LMX adapter: audio.lm2:45419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45419) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:45419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45419)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_039456249d853f9d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45414)

  **Call shape [`ma_hishelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45414):**

  ```lm2
  audio\miniaudio\ma_hishelf2_init_preallocated(input_pConfig input_pHeap input_pFilter)
  ```

  **Implementation in header:** [miniaudio.h:50449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50449) · [LMX adapter: audio.lm2:45402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45402)

  Source: [miniaudio.h:4995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4995) · [LMX adapter: audio.lm2:45402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45402) · [miniaudio.h:50449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50449) · [LMX adapter: audio.lm2:45402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45402)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_927d4e5be7adebe7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48615)

  **Call shape [`ma_hishelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48615):**

  ```lm2
  audio\miniaudio\ma_hishelf2_process_pcm_frames(input_pFilter input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:50540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50540) · [LMX adapter: audio.lm2:48601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48601)

  Source: [miniaudio.h:4999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4999) · [LMX adapter: audio.lm2:48601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48601) · [miniaudio.h:50540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50540) · [LMX adapter: audio.lm2:48601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48601)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1622f46bc7206674).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45445)

  **Call shape [`ma_hishelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45445):**

  ```lm2
  audio\miniaudio\ma_hishelf2_reinit(input_pConfig input_pFilter)
  ```

  **Implementation in header:** [miniaudio.h:50512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50512) · [LMX adapter: audio.lm2:45436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45436)

  Source: [miniaudio.h:4998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4998) · [LMX adapter: audio.lm2:45436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45436) · [miniaudio.h:50512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50512) · [LMX adapter: audio.lm2:45436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45436)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_49c30f91819ca0fe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48628)

  **Call shape [`ma_hishelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48628):**

  ```lm2
  audio\miniaudio\ma_hishelf2_uninit(input_pFilter input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:50503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50503) · [LMX adapter: audio.lm2:48620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48620)

  Source: [miniaudio.h:4997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4997) · [LMX adapter: audio.lm2:48620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48620) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:48620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48620)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6c1a3106b8ec8da2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43828)

  **Call shape [`ma_hishelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43828):**

  ```lm2
  audio\miniaudio\ma_hishelf_node_config_init(input_channels input_sampleRate input_gainDB input_q input_frequency)
  ```

  **Implementation in header:** [miniaudio.h:76584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76584) · [LMX adapter: audio.lm2:43818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43818)

  Source: [miniaudio.h:11082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11082) · [LMX adapter: audio.lm2:43818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43818) · [miniaudio.h:76584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76584) · [LMX adapter: audio.lm2:43818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43818)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f3cc14e0489a414e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49413)

  **Call shape [`ma_hishelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49413):**

  ```lm2
  audio\miniaudio\ma_hishelf_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:76613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76613) · [LMX adapter: audio.lm2:49398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49398)

  Source: [miniaudio.h:11091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11091) · [LMX adapter: audio.lm2:49398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49398) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:49398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49398)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f5f6787799c1e59e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45473)

  **Call shape [`ma_hishelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45473):**

  ```lm2
  audio\miniaudio\ma_hishelf_node_reinit(input_pConfig input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:76650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76650) · [LMX adapter: audio.lm2:45464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45464)

  Source: [miniaudio.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11092) · [LMX adapter: audio.lm2:45464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45464) · [miniaudio.h:76650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76650) · [LMX adapter: audio.lm2:45464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45464)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_835004481fa06ce1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hishelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48641)

  **Call shape [`ma_hishelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48641):**

  ```lm2
  audio\miniaudio\ma_hishelf_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:76661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76661) · [LMX adapter: audio.lm2:48633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48633)

  Source: [miniaudio.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11093) · [LMX adapter: audio.lm2:48633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48633) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:48633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48633)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2959a5965437e461).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43490)

  **Call shape [`ma_loshelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43490):**

  ```lm2
  audio\miniaudio\ma_loshelf2_config_init(input_format input_channels input_sampleRate input_gainDB input_shelfSlope input_frequency)
  ```

  **Implementation in header:** [miniaudio.h:50218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50218) · [LMX adapter: audio.lm2:43478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43478)

  Source: [miniaudio.h:4956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4956) · [LMX adapter: audio.lm2:43478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43478) · [miniaudio.h:50218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50218) · [LMX adapter: audio.lm2:43478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43478)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_75add2890f10475d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45859)

  **Call shape [`ma_loshelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45859):**

  ```lm2
  audio\miniaudio\ma_loshelf2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Implementation in header:** [miniaudio.h:50268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50268) · [LMX adapter: audio.lm2:45850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45850)

  Source: [miniaudio.h:4963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4963) · [LMX adapter: audio.lm2:45850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45850) · [miniaudio.h:50268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50268) · [LMX adapter: audio.lm2:45850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45850)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fd97ca549bff5cc5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53205)

  **Call shape [`ma_loshelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53205):**

  ```lm2
  audio\miniaudio\ma_loshelf2_get_latency(input_pFilter)
  ```

  **Implementation in header:** [miniaudio.h:50376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50376) · [LMX adapter: audio.lm2:53199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53199)

  Source: [miniaudio.h:4969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4969) · [LMX adapter: audio.lm2:53199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53199) · [miniaudio.h:50376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50376) · [LMX adapter: audio.lm2:53199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53199)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6ec99b42ab45de90).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L45831)

  **Call shape [`ma_loshelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L45831):**

  ```lm2
  audio\miniaudio\ma_loshelf2_init(input_pConfig input_pAllocationCallbacks input_pFilter)
  ```

  **Implementation in header:** [miniaudio.h:50300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50300) · [LMX adapter: audio.lm2:45819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45819)

  Source: [miniaudio.h:4965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4965) · [LMX adapter: audio.lm2:45819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45819) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:45819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45819)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_505870fea12163ca).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45814)

  **Call shape [`ma_loshelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45814):**

  ```lm2
  audio\miniaudio\ma_loshelf2_init_preallocated(input_pConfig input_pHeap input_pFilter)
  ```

  **Implementation in header:** [miniaudio.h:50276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50276) · [LMX adapter: audio.lm2:45802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45802)

  Source: [miniaudio.h:4964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4964) · [LMX adapter: audio.lm2:45802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45802) · [miniaudio.h:50276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50276) · [LMX adapter: audio.lm2:45802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45802)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a12ac573dc501057).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49134)

  **Call shape [`ma_loshelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49134):**

  ```lm2
  audio\miniaudio\ma_loshelf2_process_pcm_frames(input_pFilter input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:50367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50367) · [LMX adapter: audio.lm2:49120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49120)

  Source: [miniaudio.h:4968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4968) · [LMX adapter: audio.lm2:49120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49120) · [miniaudio.h:50367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50367) · [LMX adapter: audio.lm2:49120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49120)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8e8e5f774cd2dd4b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45845)

  **Call shape [`ma_loshelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45845):**

  ```lm2
  audio\miniaudio\ma_loshelf2_reinit(input_pConfig input_pFilter)
  ```

  **Implementation in header:** [miniaudio.h:50339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50339) · [LMX adapter: audio.lm2:45836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45836)

  Source: [miniaudio.h:4967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4967) · [LMX adapter: audio.lm2:45836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45836) · [miniaudio.h:50339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50339) · [LMX adapter: audio.lm2:45836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45836)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c004d86957694cb1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49147)

  **Call shape [`ma_loshelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49147):**

  ```lm2
  audio\miniaudio\ma_loshelf2_uninit(input_pFilter input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:50330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50330) · [LMX adapter: audio.lm2:49139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49139)

  Source: [miniaudio.h:4966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4966) · [LMX adapter: audio.lm2:49139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49139) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:49139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49139)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_235d14bff0338350).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43842)

  **Call shape [`ma_loshelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43842):**

  ```lm2
  audio\miniaudio\ma_loshelf_node_config_init(input_channels input_sampleRate input_gainDB input_q input_frequency)
  ```

  **Implementation in header:** [miniaudio.h:76490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76490) · [LMX adapter: audio.lm2:43832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43832)

  Source: [miniaudio.h:11059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11059) · [LMX adapter: audio.lm2:43832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43832) · [miniaudio.h:76490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76490) · [LMX adapter: audio.lm2:43832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43832)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_143891e3b3462727).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49453)

  **Call shape [`ma_loshelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49453):**

  ```lm2
  audio\miniaudio\ma_loshelf_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:76519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76519) · [LMX adapter: audio.lm2:49438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49438)

  Source: [miniaudio.h:11068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11068) · [LMX adapter: audio.lm2:49438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49438) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:49438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49438)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6c7ec1519985b5c3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45873)

  **Call shape [`ma_loshelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45873):**

  ```lm2
  audio\miniaudio\ma_loshelf_node_reinit(input_pConfig input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:76556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76556) · [LMX adapter: audio.lm2:45864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45864)

  Source: [miniaudio.h:11069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11069) · [LMX adapter: audio.lm2:45864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45864) · [miniaudio.h:76556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76556) · [LMX adapter: audio.lm2:45864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45864)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e0403f478f81dc63).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_loshelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49160)

  **Call shape [`ma_loshelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49160):**

  ```lm2
  audio\miniaudio\ma_loshelf_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:76567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76567) · [LMX adapter: audio.lm2:49152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49152)

  Source: [miniaudio.h:11070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11070) · [LMX adapter: audio.lm2:49152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49152) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:49152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49152)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d69cb0e24afe2d25).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43458)

  **Call shape [`ma_peak2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43458):**

  ```lm2
  audio\miniaudio\ma_peak2_config_init(input_format input_channels input_sampleRate input_gainDB input_q input_frequency)
  ```

  **Implementation in header:** [miniaudio.h:50043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50043) · [LMX adapter: audio.lm2:43446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43446)

  Source: [miniaudio.h:4925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4925) · [LMX adapter: audio.lm2:43446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43446) · [miniaudio.h:50043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50043) · [LMX adapter: audio.lm2:43446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43446)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1be1b055b07388db).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46379)

  **Call shape [`ma_peak2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46379):**

  ```lm2
  audio\miniaudio\ma_peak2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_f69ee4c50297bfdc"></a>
  **LMX example · `ma_peak2_get_heap_size`**

  Boost the region around 2 kHz by 3 dB. Before creating this equalizer band, check a 64-byte allowance.

  ```lm2
  EqualizerBand:
      const: @audio\miniaudio\ma_peak2_config: band
      return: int
      run:
          size_t: bytes := 0
          audio\miniaudio\ma_result: status := audio\miniaudio\ma_peak2_get_heap_size(band, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 64
  ```

  The size covers filter state. The audio buffer is separate.

  **Implementation in header:** [miniaudio.h:50095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50095) · [LMX adapter: audio.lm2:46370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46370)

  Source: [miniaudio.h:4932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4932) · [LMX adapter: audio.lm2:46370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46370) · [miniaudio.h:50095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50095) · [LMX adapter: audio.lm2:46370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46370)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f69ee4c50297bfdc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53382)

  **Call shape [`ma_peak2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53382):**

  ```lm2
  audio\miniaudio\ma_peak2_get_latency(input_pFilter)
  ```

  **Implementation in header:** [miniaudio.h:50203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50203) · [LMX adapter: audio.lm2:53376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53376)

  Source: [miniaudio.h:4938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4938) · [LMX adapter: audio.lm2:53376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53376) · [miniaudio.h:50203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50203) · [LMX adapter: audio.lm2:53376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53376)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7667bfe2a30957a0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak2_init`](../../docs/core_catalog/bindings/audio.lm2#L46351)

  **Call shape [`ma_peak2_init`](../../docs/core_catalog/bindings/audio.lm2#L46351):**

  ```lm2
  audio\miniaudio\ma_peak2_init(input_pConfig input_pAllocationCallbacks input_pFilter)
  ```

  **Implementation in header:** [miniaudio.h:50127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50127) · [LMX adapter: audio.lm2:46339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46339)

  Source: [miniaudio.h:4934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4934) · [LMX adapter: audio.lm2:46339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46339) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:46339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46339)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_990c6a089889f176).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46334)

  **Call shape [`ma_peak2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46334):**

  ```lm2
  audio\miniaudio\ma_peak2_init_preallocated(input_pConfig input_pHeap input_pFilter)
  ```

  **Implementation in header:** [miniaudio.h:50103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50103) · [LMX adapter: audio.lm2:46322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46322)

  Source: [miniaudio.h:4933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4933) · [LMX adapter: audio.lm2:46322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46322) · [miniaudio.h:50103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50103) · [LMX adapter: audio.lm2:46322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46322)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_dd827a65a03b43a2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50127)

  **Call shape [`ma_peak2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50127):**

  ```lm2
  audio\miniaudio\ma_peak2_process_pcm_frames(input_pFilter input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:50194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50194) · [LMX adapter: audio.lm2:50113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50113)

  Source: [miniaudio.h:4937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4937) · [LMX adapter: audio.lm2:50113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50113) · [miniaudio.h:50194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50194) · [LMX adapter: audio.lm2:50113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50113)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bab67edf3b61c8b7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46365)

  **Call shape [`ma_peak2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46365):**

  ```lm2
  audio\miniaudio\ma_peak2_reinit(input_pConfig input_pFilter)
  ```

  **Implementation in header:** [miniaudio.h:50166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50166) · [LMX adapter: audio.lm2:46356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46356)

  Source: [miniaudio.h:4936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4936) · [LMX adapter: audio.lm2:46356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46356) · [miniaudio.h:50166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50166) · [LMX adapter: audio.lm2:46356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46356)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6f96eac3e3fefdc0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50140)

  **Call shape [`ma_peak2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50140):**

  ```lm2
  audio\miniaudio\ma_peak2_uninit(input_pFilter input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:50157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50157) · [LMX adapter: audio.lm2:50132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50132)

  Source: [miniaudio.h:4935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4935) · [LMX adapter: audio.lm2:50132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50132) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:50132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50132)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8b81211b8da8aa86).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43856)

  **Call shape [`ma_peak_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43856):**

  ```lm2
  audio\miniaudio\ma_peak_node_config_init(input_channels input_sampleRate input_gainDB input_q input_frequency)
  ```

  **Implementation in header:** [miniaudio.h:76395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76395) · [LMX adapter: audio.lm2:43846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43846)

  Source: [miniaudio.h:11036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11036) · [LMX adapter: audio.lm2:43846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43846) · [miniaudio.h:76395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76395) · [LMX adapter: audio.lm2:43846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43846)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_24a6bfcb1586e992).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49570)

  **Call shape [`ma_peak_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49570):**

  ```lm2
  audio\miniaudio\ma_peak_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:76424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76424) · [LMX adapter: audio.lm2:49555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49555)

  Source: [miniaudio.h:11045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11045) · [LMX adapter: audio.lm2:49555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49555) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:49555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49555)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_09ad9e98ec9f6455).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46393)

  **Call shape [`ma_peak_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46393):**

  ```lm2
  audio\miniaudio\ma_peak_node_reinit(input_pConfig input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:76462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76462) · [LMX adapter: audio.lm2:46384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46384)

  Source: [miniaudio.h:11046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11046) · [LMX adapter: audio.lm2:46384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46384) · [miniaudio.h:76462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76462) · [LMX adapter: audio.lm2:46384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46384)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1c6af14e20ecd8f4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_peak_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50153)

  **Call shape [`ma_peak_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50153):**

  ```lm2
  audio\miniaudio\ma_peak_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:76473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76473) · [LMX adapter: audio.lm2:50145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50145)

  Source: [miniaudio.h:11047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11047) · [LMX adapter: audio.lm2:50145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50145) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:50145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50145)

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

- [`audio\ma_hpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43350)

  **Call shape [`ma_hpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43350):**

  ```lm2
  audio\miniaudio\ma_hpf1_config_init(input_format input_channels input_sampleRate input_cutoffFrequency)
  ```

  **Implementation in header:** [miniaudio.h:48561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48561) · [LMX adapter: audio.lm2:43340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43340)

  Source: [miniaudio.h:4746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4746) · [LMX adapter: audio.lm2:43340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43340) · [miniaudio.h:48561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48561) · [LMX adapter: audio.lm2:43340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43340)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1967fcc8c16afc4c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45535)

  **Call shape [`ma_hpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45535):**

  ```lm2
  audio\miniaudio\ma_hpf1_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Implementation in header:** [miniaudio.h:48626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48626) · [LMX adapter: audio.lm2:45526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45526)

  Source: [miniaudio.h:4761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4761) · [LMX adapter: audio.lm2:45526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45526) · [miniaudio.h:48626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48626) · [LMX adapter: audio.lm2:45526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45526)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6723b32695c87456).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53166)

  **Call shape [`ma_hpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53166):**

  ```lm2
  audio\miniaudio\ma_hpf1_get_latency(input_pHPF)
  ```

  **Implementation in header:** [miniaudio.h:48821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48821) · [LMX adapter: audio.lm2:53160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53160)

  Source: [miniaudio.h:4767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4767) · [LMX adapter: audio.lm2:53160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53160) · [miniaudio.h:48821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48821) · [LMX adapter: audio.lm2:53160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53160)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b1621a9752d9f7a0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L45507)

  **Call shape [`ma_hpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L45507):**

  ```lm2
  audio\miniaudio\ma_hpf1_init(input_pConfig input_pAllocationCallbacks input_pHPF)
  ```

  **Implementation in header:** [miniaudio.h:48669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48669) · [LMX adapter: audio.lm2:45495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45495)

  Source: [miniaudio.h:4763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4763) · [LMX adapter: audio.lm2:45495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45495) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:45495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45495)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e9c7106eaa013121).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45490)

  **Call shape [`ma_hpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45490):**

  ```lm2
  audio\miniaudio\ma_hpf1_init_preallocated(input_pConfig input_pHeap input_pLPF)
  ```

  **Implementation in header:** [miniaudio.h:48645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48645) · [LMX adapter: audio.lm2:45478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45478)

  Source: [miniaudio.h:4762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4762) · [LMX adapter: audio.lm2:45478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45478) · [miniaudio.h:48645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48645) · [LMX adapter: audio.lm2:45478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45478)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d5f9705e50873729).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48660)

  **Call shape [`ma_hpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48660):**

  ```lm2
  audio\miniaudio\ma_hpf1_process_pcm_frames(input_pHPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:48785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48785) · [LMX adapter: audio.lm2:48646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48646)

  Source: [miniaudio.h:4766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4766) · [LMX adapter: audio.lm2:48646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48646) · [miniaudio.h:48785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48785) · [LMX adapter: audio.lm2:48646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48646)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_989d7867f1403097).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45521)

  **Call shape [`ma_hpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45521):**

  ```lm2
  audio\miniaudio\ma_hpf1_reinit(input_pConfig input_pHPF)
  ```

  **Implementation in header:** [miniaudio.h:48710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48710) · [LMX adapter: audio.lm2:45512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45512)

  Source: [miniaudio.h:4765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4765) · [LMX adapter: audio.lm2:45512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45512) · [miniaudio.h:48710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48710) · [LMX adapter: audio.lm2:45512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45512)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fe72f52fcf61aa49).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48673)

  **Call shape [`ma_hpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48673):**

  ```lm2
  audio\miniaudio\ma_hpf1_uninit(input_pHPF input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:48699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48699) · [LMX adapter: audio.lm2:48665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48665)

  Source: [miniaudio.h:4764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4764) · [LMX adapter: audio.lm2:48665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48665) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:48665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48665)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_06dd8d3cf922d63d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43395)

  **Call shape [`ma_hpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43395):**

  ```lm2
  audio\miniaudio\ma_hpf2_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_q)
  ```

  **Implementation in header:** [miniaudio.h:48574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48574) · [LMX adapter: audio.lm2:43384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43384)

  Source: [miniaudio.h:4747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4747) · [LMX adapter: audio.lm2:43384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43384) · [miniaudio.h:48574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48574) · [LMX adapter: audio.lm2:43384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43384)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_183d5158ccc48fc6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45597)

  **Call shape [`ma_hpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45597):**

  ```lm2
  audio\miniaudio\ma_hpf2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Implementation in header:** [miniaudio.h:48861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48861) · [LMX adapter: audio.lm2:45588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45588)

  Source: [miniaudio.h:4774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4774) · [LMX adapter: audio.lm2:45588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45588) · [miniaudio.h:48861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48861) · [LMX adapter: audio.lm2:45588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45588)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_056b633c43e3da45).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53177)

  **Call shape [`ma_hpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53177):**

  ```lm2
  audio\miniaudio\ma_hpf2_get_latency(input_pHPF)
  ```

  **Implementation in header:** [miniaudio.h:48969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48969) · [LMX adapter: audio.lm2:53171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53171)

  Source: [miniaudio.h:4780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4780) · [LMX adapter: audio.lm2:53171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53171) · [miniaudio.h:48969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48969) · [LMX adapter: audio.lm2:53171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53171)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_67dacd07092da222).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L45569)

  **Call shape [`ma_hpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L45569):**

  ```lm2
  audio\miniaudio\ma_hpf2_init(input_pConfig input_pAllocationCallbacks input_pHPF)
  ```

  **Implementation in header:** [miniaudio.h:48893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48893) · [LMX adapter: audio.lm2:45557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45557)

  Source: [miniaudio.h:4776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4776) · [LMX adapter: audio.lm2:45557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45557) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:45557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45557)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_008c88d97cfcb761).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45552)

  **Call shape [`ma_hpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45552):**

  ```lm2
  audio\miniaudio\ma_hpf2_init_preallocated(input_pConfig input_pHeap input_pHPF)
  ```

  **Implementation in header:** [miniaudio.h:48869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48869) · [LMX adapter: audio.lm2:45540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45540)

  Source: [miniaudio.h:4775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4775) · [LMX adapter: audio.lm2:45540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45540) · [miniaudio.h:48869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48869) · [LMX adapter: audio.lm2:45540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45540)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_36de7c16e0fa4b0d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48692)

  **Call shape [`ma_hpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48692):**

  ```lm2
  audio\miniaudio\ma_hpf2_process_pcm_frames(input_pHPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:48960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48960) · [LMX adapter: audio.lm2:48678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48678)

  Source: [miniaudio.h:4779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4779) · [LMX adapter: audio.lm2:48678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48678) · [miniaudio.h:48960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48960) · [LMX adapter: audio.lm2:48678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48678)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1edbf765d9413b8d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45583)

  **Call shape [`ma_hpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45583):**

  ```lm2
  audio\miniaudio\ma_hpf2_reinit(input_pConfig input_pHPF)
  ```

  **Implementation in header:** [miniaudio.h:48932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48932) · [LMX adapter: audio.lm2:45574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45574)

  Source: [miniaudio.h:4778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4778) · [LMX adapter: audio.lm2:45574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45574) · [miniaudio.h:48932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48932) · [LMX adapter: audio.lm2:45574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45574)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c116b8e88ef302c1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48705)

  **Call shape [`ma_hpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48705):**

  ```lm2
  audio\miniaudio\ma_hpf2_uninit(input_pHPF input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:48923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48923) · [LMX adapter: audio.lm2:48697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48697)

  Source: [miniaudio.h:4777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4777) · [LMX adapter: audio.lm2:48697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48697) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:48697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48697)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_683430b3ce3a6cc4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43523)

  **Call shape [`ma_hpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43523):**

  ```lm2
  audio\miniaudio\ma_hpf_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  **Implementation in header:** [miniaudio.h:48979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48979) · [LMX adapter: audio.lm2:43511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43511)

  Source: [miniaudio.h:4792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4792) · [LMX adapter: audio.lm2:43511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43511) · [miniaudio.h:48979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48979) · [LMX adapter: audio.lm2:43511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43511)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ad236c6649166306).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45672)

  **Call shape [`ma_hpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45672):**

  ```lm2
  audio\miniaudio\ma_hpf_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_21e3932b005fe599"></a>
  **LMX example · `ma_hpf_get_heap_size`**

  Reduce low rumble with a high-pass filter set to 80 Hz. Reserve 512 bytes for its state.

  ```lm2
  RemoveRumble:
      const: @audio\miniaudio\ma_hpf_config: highPass
      return: int
      run:
          size_t: bytes := 0
          audio\miniaudio\ma_result: status := audio\miniaudio\ma_hpf_get_heap_size(highPass, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 512
  ```

  This checks the selected order and channel count before processing the first frame.

  **Implementation in header:** [miniaudio.h:49204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49204) · [LMX adapter: audio.lm2:45663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45663)

  Source: [miniaudio.h:4809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4809) · [LMX adapter: audio.lm2:45663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45663) · [miniaudio.h:49204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49204) · [LMX adapter: audio.lm2:45663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45663)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_21e3932b005fe599).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53155)

  **Call shape [`ma_hpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53155):**

  ```lm2
  audio\miniaudio\ma_hpf_get_latency(input_pHPF)
  ```

  **Implementation in header:** [miniaudio.h:49369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49369) · [LMX adapter: audio.lm2:53149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53149)

  Source: [miniaudio.h:4815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4815) · [LMX adapter: audio.lm2:53149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53149) · [miniaudio.h:49369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49369) · [LMX adapter: audio.lm2:53149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53149)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6b5cb7a1f09ac96b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_init`](../../docs/core_catalog/bindings/audio.lm2#L45631)

  **Call shape [`ma_hpf_init`](../../docs/core_catalog/bindings/audio.lm2#L45631):**

  ```lm2
  audio\miniaudio\ma_hpf_init(input_pConfig input_pAllocationCallbacks input_pHPF)
  ```

  **Implementation in header:** [miniaudio.h:49236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49236) · [LMX adapter: audio.lm2:45619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45619)

  Source: [miniaudio.h:4811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4811) · [LMX adapter: audio.lm2:45619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45619) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:45619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45619)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c030bf6db5461086).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45614)

  **Call shape [`ma_hpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45614):**

  ```lm2
  audio\miniaudio\ma_hpf_init_preallocated(input_pConfig input_pHeap input_pLPF)
  ```

  **Implementation in header:** [miniaudio.h:49225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49225) · [LMX adapter: audio.lm2:45602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45602)

  Source: [miniaudio.h:4810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4810) · [LMX adapter: audio.lm2:45602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45602) · [miniaudio.h:49225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49225) · [LMX adapter: audio.lm2:45602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45602)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_aee378d8faf6eb03).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43885)

  **Call shape [`ma_hpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43885):**

  ```lm2
  audio\miniaudio\ma_hpf_node_config_init(input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  **Implementation in header:** [miniaudio.h:76112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76112) · [LMX adapter: audio.lm2:43875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43875)

  Source: [miniaudio.h:10967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10967) · [LMX adapter: audio.lm2:43875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43875) · [miniaudio.h:76112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76112) · [LMX adapter: audio.lm2:43875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43875)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_451e5e6d2b47fb7b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49433)

  **Call shape [`ma_hpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49433):**

  ```lm2
  audio\miniaudio\ma_hpf_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:76141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76141) · [LMX adapter: audio.lm2:49418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49418)

  Source: [miniaudio.h:10976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10976) · [LMX adapter: audio.lm2:49418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49418) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:49418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49418)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_37e015f743ea069a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45658)

  **Call shape [`ma_hpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45658):**

  ```lm2
  audio\miniaudio\ma_hpf_node_reinit(input_pConfig input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:76178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76178) · [LMX adapter: audio.lm2:45650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45650)

  Source: [miniaudio.h:10977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10977) · [LMX adapter: audio.lm2:45650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45650) · [miniaudio.h:76178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76178) · [LMX adapter: audio.lm2:45650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45650)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_aabdc56743371408).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48717)

  **Call shape [`ma_hpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48717):**

  ```lm2
  audio\miniaudio\ma_hpf_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:76189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76189) · [LMX adapter: audio.lm2:48710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48710)

  Source: [miniaudio.h:10978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10978) · [LMX adapter: audio.lm2:48710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48710) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:48710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48710)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bfceadf2913c85ff).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48736)

  **Call shape [`ma_hpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48736):**

  ```lm2
  audio\miniaudio\ma_hpf_process_pcm_frames(input_pHPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:49293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49293) · [LMX adapter: audio.lm2:48722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48722)

  Source: [miniaudio.h:4814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4814) · [LMX adapter: audio.lm2:48722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48722) · [miniaudio.h:49293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49293) · [LMX adapter: audio.lm2:48722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48722)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_14cd2a43e1079f15).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45645)

  **Call shape [`ma_hpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45645):**

  ```lm2
  audio\miniaudio\ma_hpf_reinit(input_pConfig input_pHPF)
  ```

  **Implementation in header:** [miniaudio.h:49288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49288) · [LMX adapter: audio.lm2:45636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45636)

  Source: [miniaudio.h:4813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4813) · [LMX adapter: audio.lm2:45636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45636) · [miniaudio.h:49288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49288) · [LMX adapter: audio.lm2:45636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45636)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_77cb95ec628af8e8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_hpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48749)

  **Call shape [`ma_hpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48749):**

  ```lm2
  audio\miniaudio\ma_hpf_uninit(input_pHPF input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:49266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49266) · [LMX adapter: audio.lm2:48741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48741)

  Source: [miniaudio.h:4812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4812) · [LMX adapter: audio.lm2:48741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48741) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:48741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48741)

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

- [`audio\ma_lpf1_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L54509)

  **Call shape [`ma_lpf1_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L54509):**

  ```lm2
  audio\miniaudio\ma_lpf1_clear_cache(input_pLPF)
  ```

  **Implementation in header:** [miniaudio.h:47859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47859) · [LMX adapter: audio.lm2:54503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54503)

  Source: [miniaudio.h:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4677) · [LMX adapter: audio.lm2:54503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54503) · [miniaudio.h:47859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47859) · [LMX adapter: audio.lm2:54503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54503)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_381ffd9abd00d65e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43364)

  **Call shape [`ma_lpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43364):**

  ```lm2
  audio\miniaudio\ma_lpf1_config_init(input_format input_channels input_sampleRate input_cutoffFrequency)
  ```

  **Implementation in header:** [miniaudio.h:47673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47673) · [LMX adapter: audio.lm2:43354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43354)

  Source: [miniaudio.h:4657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4657) · [LMX adapter: audio.lm2:43354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43354) · [miniaudio.h:47673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47673) · [LMX adapter: audio.lm2:43354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43354)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_356c2f516e75e827).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45935)

  **Call shape [`ma_lpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45935):**

  ```lm2
  audio\miniaudio\ma_lpf1_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Implementation in header:** [miniaudio.h:47739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47739) · [LMX adapter: audio.lm2:45926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45926)

  Source: [miniaudio.h:4672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4672) · [LMX adapter: audio.lm2:45926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45926) · [miniaudio.h:4655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4655) · [LMX adapter: audio.lm2:45926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45926)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a4229bcf912495fe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53227)

  **Call shape [`ma_lpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53227):**

  ```lm2
  audio\miniaudio\ma_lpf1_get_latency(input_pLPF)
  ```

  **Implementation in header:** [miniaudio.h:47949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47949) · [LMX adapter: audio.lm2:53221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53221)

  Source: [miniaudio.h:4679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4679) · [LMX adapter: audio.lm2:53221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53221) · [miniaudio.h:47949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47949) · [LMX adapter: audio.lm2:53221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53221)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_04624f16795bb035).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L45907)

  **Call shape [`ma_lpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L45907):**

  ```lm2
  audio\miniaudio\ma_lpf1_init(input_pConfig input_pAllocationCallbacks input_pLPF)
  ```

  **Implementation in header:** [miniaudio.h:47782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47782) · [LMX adapter: audio.lm2:45895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45895)

  Source: [miniaudio.h:4674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4674) · [LMX adapter: audio.lm2:45895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45895) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:45895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45895)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_40f2930401a8e7bb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45890)

  **Call shape [`ma_lpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45890):**

  ```lm2
  audio\miniaudio\ma_lpf1_init_preallocated(input_pConfig input_pHeap input_pLPF)
  ```

  **Implementation in header:** [miniaudio.h:47758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47758) · [LMX adapter: audio.lm2:45878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45878)

  Source: [miniaudio.h:4673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4673) · [LMX adapter: audio.lm2:45878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45878) · [miniaudio.h:4655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4655) · [LMX adapter: audio.lm2:45878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45878)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bbecfe8fea0196da).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49179)

  **Call shape [`ma_lpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49179):**

  ```lm2
  audio\miniaudio\ma_lpf1_process_pcm_frames(input_pLPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:47913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47913) · [LMX adapter: audio.lm2:49165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49165)

  Source: [miniaudio.h:4678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4678) · [LMX adapter: audio.lm2:49165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49165) · [miniaudio.h:47913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47913) · [LMX adapter: audio.lm2:49165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49165)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ee56066cfac874c3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45921)

  **Call shape [`ma_lpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45921):**

  ```lm2
  audio\miniaudio\ma_lpf1_reinit(input_pConfig input_pLPF)
  ```

  **Implementation in header:** [miniaudio.h:47823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47823) · [LMX adapter: audio.lm2:45912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45912)

  Source: [miniaudio.h:4676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4676) · [LMX adapter: audio.lm2:45912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45912) · [miniaudio.h:4655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4655) · [LMX adapter: audio.lm2:45912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45912)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6615eb0932a4df20).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49192)

  **Call shape [`ma_lpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49192):**

  ```lm2
  audio\miniaudio\ma_lpf1_uninit(input_pLPF input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:47812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47812) · [LMX adapter: audio.lm2:49184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49184)

  Source: [miniaudio.h:4675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4675) · [LMX adapter: audio.lm2:49184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49184) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:49184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49184)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d68ef82de3687549).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf2_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L54520)

  **Call shape [`ma_lpf2_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L54520):**

  ```lm2
  audio\miniaudio\ma_lpf2_clear_cache(input_pLPF)
  ```

  **Implementation in header:** [miniaudio.h:48078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48078) · [LMX adapter: audio.lm2:54514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54514)

  Source: [miniaudio.h:4691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4691) · [LMX adapter: audio.lm2:54514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54514) · [miniaudio.h:48078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48078) · [LMX adapter: audio.lm2:54514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54514)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eb1b973a8ff8ee07).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43410)

  **Call shape [`ma_lpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43410):**

  ```lm2
  audio\miniaudio\ma_lpf2_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_q)
  ```

  **Implementation in header:** [miniaudio.h:47687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47687) · [LMX adapter: audio.lm2:43399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43399)

  Source: [miniaudio.h:4658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4658) · [LMX adapter: audio.lm2:43399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43399) · [miniaudio.h:47687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47687) · [LMX adapter: audio.lm2:43399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43399)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_34e29b148af3d893).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45997)

  **Call shape [`ma_lpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L45997):**

  ```lm2
  audio\miniaudio\ma_lpf2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Implementation in header:** [miniaudio.h:47989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47989) · [LMX adapter: audio.lm2:45988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45988)

  Source: [miniaudio.h:4686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4686) · [LMX adapter: audio.lm2:45988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45988) · [miniaudio.h:4655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4655) · [LMX adapter: audio.lm2:45988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45988)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2237b1fc20dd11af).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53238)

  **Call shape [`ma_lpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53238):**

  ```lm2
  audio\miniaudio\ma_lpf2_get_latency(input_pLPF)
  ```

  **Implementation in header:** [miniaudio.h:48108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48108) · [LMX adapter: audio.lm2:53232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53232)

  Source: [miniaudio.h:4693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4693) · [LMX adapter: audio.lm2:53232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53232) · [miniaudio.h:48108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48108) · [LMX adapter: audio.lm2:53232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53232)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_21ad37b69b100aa5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L45969)

  **Call shape [`ma_lpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L45969):**

  ```lm2
  audio\miniaudio\ma_lpf2_init(input_pConfig input_pAllocationCallbacks input_pLPF)
  ```

  **Implementation in header:** [miniaudio.h:48021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48021) · [LMX adapter: audio.lm2:45957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45957)

  Source: [miniaudio.h:4688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4688) · [LMX adapter: audio.lm2:45957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45957) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:45957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45957)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b9b5dce9ace274f2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45952)

  **Call shape [`ma_lpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L45952):**

  ```lm2
  audio\miniaudio\ma_lpf2_init_preallocated(input_pConfig input_pHeap input_pHPF)
  ```

  **Implementation in header:** [miniaudio.h:47997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-47997) · [LMX adapter: audio.lm2:45940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45940)

  Source: [miniaudio.h:4687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4687) · [LMX adapter: audio.lm2:45940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45940) · [miniaudio.h:4655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4655) · [LMX adapter: audio.lm2:45940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45940)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_33a9538fa20e1d9f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49211)

  **Call shape [`ma_lpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49211):**

  ```lm2
  audio\miniaudio\ma_lpf2_process_pcm_frames(input_pLPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:48099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48099) · [LMX adapter: audio.lm2:49197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49197)

  Source: [miniaudio.h:4692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4692) · [LMX adapter: audio.lm2:49197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49197) · [miniaudio.h:48099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48099) · [LMX adapter: audio.lm2:49197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49197)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a649ab06feb7b9e1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45983)

  **Call shape [`ma_lpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L45983):**

  ```lm2
  audio\miniaudio\ma_lpf2_reinit(input_pConfig input_pLPF)
  ```

  **Implementation in header:** [miniaudio.h:48060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48060) · [LMX adapter: audio.lm2:45974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45974)

  Source: [miniaudio.h:4690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4690) · [LMX adapter: audio.lm2:45974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45974) · [miniaudio.h:4655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4655) · [LMX adapter: audio.lm2:45974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45974)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4fbb70f03de1080e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49224)

  **Call shape [`ma_lpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49224):**

  ```lm2
  audio\miniaudio\ma_lpf2_uninit(input_pLPF input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:48051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48051) · [LMX adapter: audio.lm2:49216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49216)

  Source: [miniaudio.h:4689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4689) · [LMX adapter: audio.lm2:49216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49216) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:49216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49216)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0bfc9750cdf9c486).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L54498)

  **Call shape [`ma_lpf_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L54498):**

  ```lm2
  audio\miniaudio\ma_lpf_clear_cache(input_pLPF)
  ```

  **Implementation in header:** [miniaudio.h:48432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48432) · [LMX adapter: audio.lm2:54492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54492)

  Source: [miniaudio.h:4727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4727) · [LMX adapter: audio.lm2:54492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54492) · [miniaudio.h:48432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48432) · [LMX adapter: audio.lm2:54492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54492)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8683bc0b83315f8f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43539)

  **Call shape [`ma_lpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43539):**

  ```lm2
  audio\miniaudio\ma_lpf_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  **Implementation in header:** [miniaudio.h:48118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48118) · [LMX adapter: audio.lm2:43527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43527)

  Source: [miniaudio.h:4705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4705) · [LMX adapter: audio.lm2:43527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43527) · [miniaudio.h:48118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48118) · [LMX adapter: audio.lm2:43527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43527)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_aaf089216e2ff744).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46072)

  **Call shape [`ma_lpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46072):**

  ```lm2
  audio\miniaudio\ma_lpf_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_c744461ae794c69f"></a>
  **LMX example · `ma_lpf_get_heap_size`**

  Configure a low-pass filter at 6 kHz for a 48 kHz recording. Check a 512-byte allowance.

  ```lm2
  SoftenTreble:
      const: @audio\miniaudio\ma_lpf_config: lowPass
      return: int
      run:
          size_t: bytes := 0
          audio\miniaudio\ma_result: status := audio\miniaudio\ma_lpf_get_heap_size(lowPass, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 512
  ```

  If more channels are added, update the settings and query the size again.

  **Implementation in header:** [miniaudio.h:48343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48343) · [LMX adapter: audio.lm2:46063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46063)

  Source: [miniaudio.h:4722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4722) · [LMX adapter: audio.lm2:46063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46063) · [miniaudio.h:48343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48343) · [LMX adapter: audio.lm2:46063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46063)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c744461ae794c69f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53216)

  **Call shape [`ma_lpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53216):**

  ```lm2
  audio\miniaudio\ma_lpf_get_latency(input_pLPF)
  ```

  **Implementation in header:** [miniaudio.h:48546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48546) · [LMX adapter: audio.lm2:53210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53210)

  Source: [miniaudio.h:4729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4729) · [LMX adapter: audio.lm2:53210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53210) · [miniaudio.h:48546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48546) · [LMX adapter: audio.lm2:53210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53210)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3e13466f1f5d141b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_init`](../../docs/core_catalog/bindings/audio.lm2#L46031)

  **Call shape [`ma_lpf_init`](../../docs/core_catalog/bindings/audio.lm2#L46031):**

  ```lm2
  audio\miniaudio\ma_lpf_init(input_pConfig input_pAllocationCallbacks input_pLPF)
  ```

  **Implementation in header:** [miniaudio.h:48375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48375) · [LMX adapter: audio.lm2:46019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46019)

  Source: [miniaudio.h:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4724) · [LMX adapter: audio.lm2:46019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46019) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:46019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46019)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7df4c4eddbfab38c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46014)

  **Call shape [`ma_lpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46014):**

  ```lm2
  audio\miniaudio\ma_lpf_init_preallocated(input_pConfig input_pHeap input_pLPF)
  ```

  **Implementation in header:** [miniaudio.h:48364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48364) · [LMX adapter: audio.lm2:46002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46002)

  Source: [miniaudio.h:4723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4723) · [LMX adapter: audio.lm2:46002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46002) · [miniaudio.h:48364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48364) · [LMX adapter: audio.lm2:46002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46002)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_14f2225f6b877316).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43899)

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

  Use an available audio device and the arguments specified in the source. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_lpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43899):**

  ```lm2
  audio\miniaudio\ma_lpf_node_config_init(input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  **Implementation in header:** [miniaudio.h:76018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76018) · [LMX adapter: audio.lm2:43889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43889)

  Source: [miniaudio.h:10944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10944) · [LMX adapter: audio.lm2:43889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43889) · [node_graph.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=en#line-112)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_27d262449720761c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49473)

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

  Use an available audio device and the arguments specified in the source. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_lpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49473):**

  ```lm2
  audio\miniaudio\ma_lpf_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:76047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76047) · [LMX adapter: audio.lm2:49458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49458)

  Source: [miniaudio.h:10953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10953) · [LMX adapter: audio.lm2:49458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49458) · [node_graph.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=en#line-114)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_27a84a18f527813d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46058)

  **Call shape [`ma_lpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46058):**

  ```lm2
  audio\miniaudio\ma_lpf_node_reinit(input_pConfig input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:76084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76084) · [LMX adapter: audio.lm2:46050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46050)

  Source: [miniaudio.h:10954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10954) · [LMX adapter: audio.lm2:46050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46050) · [miniaudio.h:76084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76084) · [LMX adapter: audio.lm2:46050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46050)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9a638dc3ea49e50c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49236)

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

  Use an available audio device and the arguments specified in the source. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_lpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49236):**

  ```lm2
  audio\miniaudio\ma_lpf_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:76095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76095) · [LMX adapter: audio.lm2:49229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49229)

  Source: [miniaudio.h:10955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10955) · [LMX adapter: audio.lm2:49229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49229) · [node_graph.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=en#line-241)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_59c8363983393daf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49255)

  **Call shape [`ma_lpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49255):**

  ```lm2
  audio\miniaudio\ma_lpf_process_pcm_frames(input_pLPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:48488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48488) · [LMX adapter: audio.lm2:49241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49241)

  Source: [miniaudio.h:4728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4728) · [LMX adapter: audio.lm2:49241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49241) · [miniaudio.h:48488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48488) · [LMX adapter: audio.lm2:49241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49241)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5904060f2a4ba5d8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46045)

  **Call shape [`ma_lpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46045):**

  ```lm2
  audio\miniaudio\ma_lpf_reinit(input_pConfig input_pLPF)
  ```

  **Implementation in header:** [miniaudio.h:48427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48427) · [LMX adapter: audio.lm2:46036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46036)

  Source: [miniaudio.h:4726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4726) · [LMX adapter: audio.lm2:46036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46036) · [miniaudio.h:48427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48427) · [LMX adapter: audio.lm2:46036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46036)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b83e6491ce14ed71).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_lpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49268)

  **Call shape [`ma_lpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49268):**

  ```lm2
  audio\miniaudio\ma_lpf_uninit(input_pLPF input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:48405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-48405) · [LMX adapter: audio.lm2:49260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49260)

  Source: [miniaudio.h:4725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4725) · [LMX adapter: audio.lm2:49260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49260) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:49260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49260)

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

- [`audio\ma_notch2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43425)

  **Call shape [`ma_notch2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43425):**

  ```lm2
  audio\miniaudio\ma_notch2_config_init(input_format input_channels input_sampleRate input_q input_frequency)
  ```

  **Implementation in header:** [miniaudio.h:49870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49870) · [LMX adapter: audio.lm2:43414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43414)

  Source: [miniaudio.h:4894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4894) · [LMX adapter: audio.lm2:43414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43414) · [miniaudio.h:49870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49870) · [LMX adapter: audio.lm2:43414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43414)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5727c5c57395e5b9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46276)

  **Call shape [`ma_notch2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46276):**

  ```lm2
  audio\miniaudio\ma_notch2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_ff861ef6b2869495"></a>
  **LMX example · `ma_notch2_get_heap_size`**

  Set up a notch filter to remove a narrow 50 Hz hum. Allow 64 bytes of workspace.

  ```lm2
  RejectHum:
      const: @audio\miniaudio\ma_notch2_config: notch
      return: int
      run:
          size_t: bytes := 0
          audio\miniaudio\ma_result: status := audio\miniaudio\ma_notch2_get_heap_size(notch, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 64
  ```

  The query covers all channels even though the hum frequency is shared.

  **Implementation in header:** [miniaudio.h:49919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49919) · [LMX adapter: audio.lm2:46267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46267)

  Source: [miniaudio.h:4901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4901) · [LMX adapter: audio.lm2:46267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46267) · [miniaudio.h:49919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49919) · [LMX adapter: audio.lm2:46267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46267)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ff861ef6b2869495).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53323)

  **Call shape [`ma_notch2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L53323):**

  ```lm2
  audio\miniaudio\ma_notch2_get_latency(input_pFilter)
  ```

  **Implementation in header:** [miniaudio.h:50027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50027) · [LMX adapter: audio.lm2:53317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53317)

  Source: [miniaudio.h:4907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4907) · [LMX adapter: audio.lm2:53317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53317) · [miniaudio.h:50027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50027) · [LMX adapter: audio.lm2:53317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53317)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_21f871748259a20e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch2_init`](../../docs/core_catalog/bindings/audio.lm2#L46248)

  **Call shape [`ma_notch2_init`](../../docs/core_catalog/bindings/audio.lm2#L46248):**

  ```lm2
  audio\miniaudio\ma_notch2_init(input_pConfig input_pAllocationCallbacks input_pFilter)
  ```

  **Implementation in header:** [miniaudio.h:49951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49951) · [LMX adapter: audio.lm2:46236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46236)

  Source: [miniaudio.h:4903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4903) · [LMX adapter: audio.lm2:46236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46236) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:46236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46236)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5ae4b38283425674).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46231)

  **Call shape [`ma_notch2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46231):**

  ```lm2
  audio\miniaudio\ma_notch2_init_preallocated(input_pConfig input_pHeap input_pFilter)
  ```

  **Implementation in header:** [miniaudio.h:49927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49927) · [LMX adapter: audio.lm2:46219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46219)

  Source: [miniaudio.h:4902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4902) · [LMX adapter: audio.lm2:46219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46219) · [miniaudio.h:49927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49927) · [LMX adapter: audio.lm2:46219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46219)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f35d71e6b1736fef).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49782)

  **Call shape [`ma_notch2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49782):**

  ```lm2
  audio\miniaudio\ma_notch2_process_pcm_frames(input_pFilter input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:50018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50018) · [LMX adapter: audio.lm2:49768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49768)

  Source: [miniaudio.h:4906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4906) · [LMX adapter: audio.lm2:49768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49768) · [miniaudio.h:50018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50018) · [LMX adapter: audio.lm2:49768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49768)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_48e7494f55cdeb9f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46262)

  **Call shape [`ma_notch2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46262):**

  ```lm2
  audio\miniaudio\ma_notch2_reinit(input_pConfig input_pFilter)
  ```

  **Implementation in header:** [miniaudio.h:49990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49990) · [LMX adapter: audio.lm2:46253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46253)

  Source: [miniaudio.h:4905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4905) · [LMX adapter: audio.lm2:46253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46253) · [miniaudio.h:49990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49990) · [LMX adapter: audio.lm2:46253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46253)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a10e5d6d25a0100b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49795)

  **Call shape [`ma_notch2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49795):**

  ```lm2
  audio\miniaudio\ma_notch2_uninit(input_pFilter input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:49981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-49981) · [LMX adapter: audio.lm2:49787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49787)

  Source: [miniaudio.h:4904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4904) · [LMX adapter: audio.lm2:49787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49787) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:49787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49787)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5fe5b7bfbdfcd9e5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43813)

  **Call shape [`ma_notch_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43813):**

  ```lm2
  audio\miniaudio\ma_notch_node_config_init(input_channels input_sampleRate input_q input_frequency)
  ```

  **Implementation in header:** [miniaudio.h:76301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76301) · [LMX adapter: audio.lm2:43804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43804)

  Source: [miniaudio.h:11013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11013) · [LMX adapter: audio.lm2:43804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43804) · [miniaudio.h:76301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76301) · [LMX adapter: audio.lm2:43804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43804)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a965eb5f959f94c9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49550)

  **Call shape [`ma_notch_node_init`](../../docs/core_catalog/bindings/audio.lm2#L49550):**

  ```lm2
  audio\miniaudio\ma_notch_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:76330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76330) · [LMX adapter: audio.lm2:49535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49535)

  Source: [miniaudio.h:11022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11022) · [LMX adapter: audio.lm2:49535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49535) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:49535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49535)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_28af2433d72e5df5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46289)

  **Call shape [`ma_notch_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L46289):**

  ```lm2
  audio\miniaudio\ma_notch_node_reinit(input_pConfig input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:76367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76367) · [LMX adapter: audio.lm2:46281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46281)

  Source: [miniaudio.h:11023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11023) · [LMX adapter: audio.lm2:46281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46281) · [miniaudio.h:76367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76367) · [LMX adapter: audio.lm2:46281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46281)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3e65afcebb5d34f2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_notch_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49807)

  **Call shape [`ma_notch_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49807):**

  ```lm2
  audio\miniaudio\ma_notch_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:76378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76378) · [LMX adapter: audio.lm2:49800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49800)

  Source: [miniaudio.h:11024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11024) · [LMX adapter: audio.lm2:49800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49800) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:49800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49800)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_15ee2d0a1a3e00b1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
