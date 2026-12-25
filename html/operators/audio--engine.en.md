# Audio engine and processing graph

Audio engine and processing graph — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

An audio engine combines sources, a processing graph and output. Nodes connect through output and input buses; reading the output node pulls processing through the graph. Engine and node settings are supplied through their configurations.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L883) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_miniaudio.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L39572) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-engine"></a>
## Audio engine and processing graph


<a id="family-audio-engine"></a>
### Engine

| Arguments | Meaning and use |
| --- | --- |
| `pEngine`, `pEngineNode` | Engine state and a node in its processing graph. |
| `dt`, `globalTime` | `cs_update` receives elapsed `dt` in seconds. `globalTime` is in PCM frames or milliseconds as specified by the method name. |
| `pFilePath`, `pGroup`, `pNode`, `nodeInputBusIndex` | Sound file, group or destination node; `nodeInputBusIndex` selects the input bus. |
| `pFramesOut` | Input and output PCM data; size the buffers for the format, channels and requested frame or sample count. |
| `frameCount`, `pFramesRead` | PCM-frame counts: one frame contains one sample per channel. `pFramesRead` receives the actual number of frames read. |
| `gainDB`, `volume` | Gain in dB or linear volume. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio.cs_update`](../../docs/core_catalog/bindings/audio.lm2#L986)

  Call this function once per game-tick.

  **Call shape [`cs_update`](../../docs/core_catalog/bindings/audio.lm2#L986):**

  ```lm2
  audio.cute_sound\cs_update(input_dt)
  ```

  **Implementation in header:** [cute_sound.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1070) · [LMX adapter: audio.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-981)

  Source: [cute_sound.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-207) · [LMX adapter: audio.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-981) · [cute_sound.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-210) · [LMX adapter: audio.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-981)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_55d0ac352aafe132).

  <a id="reading-method-capi_55d0ac352aafe132"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_config_init`](../../docs/core_catalog/bindings/audio.lm2#L49680)

  **Call shape [`ma_engine_config_init`](../../docs/core_catalog/bindings/audio.lm2#L49680):**

  ```lm2
  audio.miniaudio\ma_engine_config_init()
  ```

  **Implementation in header:** [miniaudio.h:77729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-77729) · [LMX adapter: audio.lm2:49675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49675)

  Source: [miniaudio.h:11330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11330) · [LMX adapter: audio.lm2:49675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49675)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9787b3d79c4b5692).

  <a id="reading-method-capi_9787b3d79c4b5692"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L49950)

  **Call shape [`ma_engine_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L49950):**

  ```lm2
  audio.miniaudio\ma_engine_get_channels(input_pEngine)
  ```

  **Implementation in header:** [miniaudio.h:78253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78253) · [LMX adapter: audio.lm2:49944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49944)

  Source: [miniaudio.h:11376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11376) · [LMX adapter: audio.lm2:49944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49944) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:49944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49944)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_02d3cceefb2e8775).

  <a id="reading-method-capi_02d3cceefb2e8775"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_get_device`](../../docs/core_catalog/bindings/audio.lm2#L51199)

  **Call shape [`ma_engine_get_device`](../../docs/core_catalog/bindings/audio.lm2#L51199):**

  ```lm2
  audio.miniaudio\ma_engine_get_device(input_pEngine)
  ```

  **Implementation in header:** [miniaudio.h:78180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78180) · [LMX adapter: audio.lm2:51193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51193)

  Source: [miniaudio.h:11367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11367) · [LMX adapter: audio.lm2:51193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51193) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:51193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51193)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ac907b91c7a09a25).

  <a id="reading-method-capi_ac907b91c7a09a25"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_get_endpoint`](../../docs/core_catalog/bindings/audio.lm2#L51219)

  **Call shape [`ma_engine_get_endpoint`](../../docs/core_catalog/bindings/audio.lm2#L51219):**

  ```lm2
  audio.miniaudio\ma_engine_get_endpoint(input_pEngine)
  ```

  **Implementation in header:** [miniaudio.h:78218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78218) · [LMX adapter: audio.lm2:51213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51213)

  Source: [miniaudio.h:11369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11369) · [LMX adapter: audio.lm2:51213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51213) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:51213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51213)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3a2be6c3c8104f13).

  <a id="reading-method-capi_3a2be6c3c8104f13"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_get_gain_db`](../../docs/core_catalog/bindings/audio.lm2#L51145)

  **Call shape [`ma_engine_get_gain_db`](../../docs/core_catalog/bindings/audio.lm2#L51145):**

  ```lm2
  audio.miniaudio\ma_engine_get_gain_db(input_pEngine)
  ```

  **Implementation in header:** [miniaudio.h:78349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78349) · [LMX adapter: audio.lm2:51139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51139)

  Source: [miniaudio.h:11384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11384) · [LMX adapter: audio.lm2:51139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51139) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:51139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51139)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2da181cf1ed8689e).

  <a id="reading-method-capi_2da181cf1ed8689e"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_get_log`](../../docs/core_catalog/bindings/audio.lm2#L51209)

  **Call shape [`ma_engine_get_log`](../../docs/core_catalog/bindings/audio.lm2#L51209):**

  ```lm2
  audio.miniaudio\ma_engine_get_log(input_pEngine)
  ```

  **Implementation in header:** [miniaudio.h:78197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78197) · [LMX adapter: audio.lm2:51203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51203)

  Source: [miniaudio.h:11368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11368) · [LMX adapter: audio.lm2:51203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51203) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:51203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51203)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7f2df14b5825c11f).

  <a id="reading-method-capi_7f2df14b5825c11f"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_get_node_graph`](../../docs/core_catalog/bindings/audio.lm2#L51229)

  **Call shape [`ma_engine_get_node_graph`](../../docs/core_catalog/bindings/audio.lm2#L51229):**

  ```lm2
  audio.miniaudio\ma_engine_get_node_graph(input_pEngine)
  ```

  **Implementation in header:** [miniaudio.h:78152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78152) · [LMX adapter: audio.lm2:51223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51223)

  Source: [miniaudio.h:11363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11363) · [LMX adapter: audio.lm2:51223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51223) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:51223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51223)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a807224648320ead).

  <a id="reading-method-capi_a807224648320ead"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_get_resource_manager`](../../docs/core_catalog/bindings/audio.lm2#L51239)

  **Call shape [`ma_engine_get_resource_manager`](../../docs/core_catalog/bindings/audio.lm2#L51239):**

  ```lm2
  audio.miniaudio\ma_engine_get_resource_manager(input_pEngine)
  ```

  **Implementation in header:** [miniaudio.h:78162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78162) · [LMX adapter: audio.lm2:51233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51233)

  Source: [miniaudio.h:11365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11365) · [LMX adapter: audio.lm2:51233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51233) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:51233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51233)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2a11342ccf67b69c).

  <a id="reading-method-capi_2a11342ccf67b69c"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L49962)

  **Call shape [`ma_engine_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L49962):**

  ```lm2
  audio.miniaudio\ma_engine_get_sample_rate(input_pEngine)
  ```

  <a id="worked-capi_a75e67638e298ec9"></a>
  **LMX example · `ma_engine_get_sample_rate`**

  Use the audio engine’s sample rate to size a half-second pause.

  ```lm2
  HalfSecond:
      const: engine :@audio.miniaudio\ma_engine
      return: audio.miniaudio\ma_uint32
      run:
          rate :audio.miniaudio\ma_uint32 audio.miniaudio\ma_engine_get_sample_rate(engine)
          return: rate / 2
  ```

  At 48,000 Hz the pause needs 24,000 silent frames.

  **Implementation in header:** [miniaudio.h:78258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78258) · [LMX adapter: audio.lm2:49944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49944)

  Source: [miniaudio.h:11377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11377) · [LMX adapter: audio.lm2:49944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49944) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:49944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49944)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a75e67638e298ec9).

  <a id="reading-method-capi_a75e67638e298ec9"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_get_time`](../../docs/core_catalog/bindings/audio.lm2#L49973)

  Deprecated. Use ma_engine_get_time_in_pcm_frames(). Will be removed in version 0.12.

  **Call shape [`ma_engine_get_time`](../../docs/core_catalog/bindings/audio.lm2#L49973):**

  ```lm2
  audio.miniaudio\ma_engine_get_time(input_pEngine)
  ```

  **Implementation in header:** [miniaudio.h:78243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78243) · [LMX adapter: audio.lm2:49966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49966)

  Source: [miniaudio.h:11374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11374) · [LMX adapter: audio.lm2:49966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49966) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:49966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49966)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cf9f0245cbacb3c3).

  <a id="reading-method-capi_cf9f0245cbacb3c3"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_get_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L49979)

  **Call shape [`ma_engine_get_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L49979):**

  ```lm2
  audio.miniaudio\ma_engine_get_time_in_milliseconds(input_pEngine)
  ```

  **Implementation in header:** [miniaudio.h:78228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78228) · [LMX adapter: audio.lm2:49966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49966)

  Source: [miniaudio.h:11371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11371) · [LMX adapter: audio.lm2:49966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49966) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:49966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49966)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_204cd355d69bd3bc).

  <a id="reading-method-capi_204cd355d69bd3bc"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49985)

  **Call shape [`ma_engine_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49985):**

  ```lm2
  audio.miniaudio\ma_engine_get_time_in_pcm_frames(input_pEngine)
  ```

  **Implementation in header:** [miniaudio.h:78223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78223) · [LMX adapter: audio.lm2:49966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49966)

  Source: [miniaudio.h:11370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11370) · [LMX adapter: audio.lm2:49966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49966) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:49966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49966)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b7944904f0eb46f0).

  <a id="reading-method-capi_b7944904f0eb46f0"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L51151)

  **Call shape [`ma_engine_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L51151):**

  ```lm2
  audio.miniaudio\ma_engine_get_volume(input_pEngine)
  ```

  **Implementation in header:** [miniaudio.h:78335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78335) · [LMX adapter: audio.lm2:51139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51139)

  Source: [miniaudio.h:11382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11382) · [LMX adapter: audio.lm2:51139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51139) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:51139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51139)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5bf06335f5fd0c4f).

  <a id="reading-method-capi_5bf06335f5fd0c4f"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_init`](../../docs/core_catalog/bindings/audio.lm2#L42045)

  **Upstream usage excerpt:**

  ```c
  if (argc < 2) {
      printf("No input file.");
      return -1;
  }

  result = ma_engine_init(NULL, &engine);
  if (result != MA_SUCCESS) {
      printf("Failed to initialize audio engine.");
      return -1;
  }

  ma_engine_play_sound(&engine, argv[1], NULL);

  ```

  Supply an audio file and a playback device. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_engine_init`](../../docs/core_catalog/bindings/audio.lm2#L42045):**

  ```lm2
  audio.miniaudio\ma_engine_init(input_pConfig input_pEngine)
  ```

  **Implementation in header:** [miniaudio.h:77795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-77795) · [LMX adapter: audio.lm2:42035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42035)

  Source: [miniaudio.h:11360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11360) · [LMX adapter: audio.lm2:42035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42035) · [engine_hello_world.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fengine_hello_world.c&lang=en#line-20)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6de7f70cafaee2e5).

  <a id="reading-method-capi_6de7f70cafaee2e5"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L45097)

  **Call shape [`ma_engine_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L45097):**

  ```lm2
  audio.miniaudio\ma_engine_node_config_init(input_pEngine input_type input_flags)
  ```

  **Implementation in header:** [miniaudio.h:76840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76840) · [LMX adapter: audio.lm2:45086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45086)

  Source: [miniaudio.h:11177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11177) · [LMX adapter: audio.lm2:45086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45086) · [miniaudio.h:76840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-76840) · [LMX adapter: audio.lm2:45086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45086)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_01ec5d9cc6a46e8a).

  <a id="reading-method-capi_01ec5d9cc6a46e8a"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_node_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42170)

  **Call shape [`ma_engine_node_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42170):**

  ```lm2
  audio.miniaudio\ma_engine_node_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Implementation in header:** [miniaudio.h:77452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-77452) · [LMX adapter: audio.lm2:42161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42161)

  Source: [miniaudio.h:11216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11216) · [LMX adapter: audio.lm2:42161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42161) · [miniaudio.h:77452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-77452) · [LMX adapter: audio.lm2:42161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42161)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9a7e602ceb4592d9).

  <a id="reading-method-capi_9a7e602ceb4592d9"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_node_init`](../../docs/core_catalog/bindings/audio.lm2#L42156)

  **Call shape [`ma_engine_node_init`](../../docs/core_catalog/bindings/audio.lm2#L42156):**

  ```lm2
  audio.miniaudio\ma_engine_node_init(input_pConfig input_pAllocationCallbacks input_pEngineNode)
  ```

  **Implementation in header:** [miniaudio.h:77624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-77624) · [LMX adapter: audio.lm2:42144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42144)

  Source: [miniaudio.h:11218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11218) · [LMX adapter: audio.lm2:42144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42144) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:42144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42144)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_25de12b35e642c68).

  <a id="reading-method-capi_25de12b35e642c68"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_node_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42139)

  **Call shape [`ma_engine_node_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42139):**

  ```lm2
  audio.miniaudio\ma_engine_node_init_preallocated(input_pConfig input_pHeap input_pEngineNode)
  ```

  **Implementation in header:** [miniaudio.h:77473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-77473) · [LMX adapter: audio.lm2:42127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42127)

  Source: [miniaudio.h:11217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11217) · [LMX adapter: audio.lm2:42127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42127) · [miniaudio.h:77473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-77473) · [LMX adapter: audio.lm2:42127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42127)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a0b07604bf4ec396).

  <a id="reading-method-capi_a0b07604bf4ec396"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L45232)

  **Call shape [`ma_engine_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L45232):**

  ```lm2
  audio.miniaudio\ma_engine_node_uninit(input_pEngineNode input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:77654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-77654) · [LMX adapter: audio.lm2:45224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45224)

  Source: [miniaudio.h:11219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11219) · [LMX adapter: audio.lm2:45224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45224) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:45224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45224)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_42ef92a0676187fa).

  <a id="reading-method-capi_42ef92a0676187fa"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_play_sound`](../../docs/core_catalog/bindings/audio.lm2#L45031)

  Fire and forget.

  **Upstream usage excerpt:**

  ```c
  if (result != MA_SUCCESS) {
      printf("Failed to initialize audio engine.");
      return -1;
  }

  ma_engine_play_sound(&engine, argv[1], NULL);

  printf("Press Enter to quit...");
  getchar();

  ma_engine_uninit(&engine);

  return 0;
  ```

  Supply an audio file and a playback device. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_engine_play_sound`](../../docs/core_catalog/bindings/audio.lm2#L45031):**

  ```lm2
  audio.miniaudio\ma_engine_play_sound(input_pEngine input_pFilePath input_pGroup)
  ```

  **Implementation in header:** [miniaudio.h:78629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78629) · [LMX adapter: audio.lm2:45019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45019)

  Source: [miniaudio.h:11403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11403) · [LMX adapter: audio.lm2:45019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45019) · [engine_hello_world.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fengine_hello_world.c&lang=en#line-26)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_919a857add33e6e8).

  <a id="reading-method-capi_919a857add33e6e8"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_play_sound_ex`](../../docs/core_catalog/bindings/audio.lm2#L45014)

  **Call shape [`ma_engine_play_sound_ex`](../../docs/core_catalog/bindings/audio.lm2#L45014):**

  ```lm2
  audio.miniaudio\ma_engine_play_sound_ex(input_pEngine input_pFilePath input_pNode input_nodeInputBusIndex)
  ```

  **Implementation in header:** [miniaudio.h:78511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78511) · [LMX adapter: audio.lm2:45001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45001)

  Source: [miniaudio.h:11402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11402) · [LMX adapter: audio.lm2:45001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45001) · [miniaudio.h:78511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78511) · [LMX adapter: audio.lm2:45001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45001)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9d3beee4737b0b77).

  <a id="reading-method-capi_9d3beee4737b0b77"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45251)

  **Call shape [`ma_engine_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45251):**

  ```lm2
  audio.miniaudio\ma_engine_read_pcm_frames(input_pEngine input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Implementation in header:** [miniaudio.h:78127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78127) · [LMX adapter: audio.lm2:45237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45237)

  Source: [miniaudio.h:11362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11362) · [LMX adapter: audio.lm2:45237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45237) · [miniaudio.h:78127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78127) · [LMX adapter: audio.lm2:45237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45237)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_53cdbb444a50cefb).

  <a id="reading-method-capi_53cdbb444a50cefb"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_set_gain_db`](../../docs/core_catalog/bindings/audio.lm2#L45068)

  **Call shape [`ma_engine_set_gain_db`](../../docs/core_catalog/bindings/audio.lm2#L45068):**

  ```lm2
  audio.miniaudio\ma_engine_set_gain_db(input_pEngine input_gainDB)
  ```

  **Implementation in header:** [miniaudio.h:78344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78344) · [LMX adapter: audio.lm2:45060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45060)

  Source: [miniaudio.h:11383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11383) · [LMX adapter: audio.lm2:45060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45060) · [miniaudio.h:78344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78344) · [LMX adapter: audio.lm2:45060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45060)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eae2c05d26e79ff2).

  <a id="reading-method-capi_eae2c05d26e79ff2"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_set_time`](../../docs/core_catalog/bindings/audio.lm2#L45205)

  Deprecated. Use ma_engine_set_time_in_pcm_frames(). Will be removed in version 0.12.

  **Call shape [`ma_engine_set_time`](../../docs/core_catalog/bindings/audio.lm2#L45205):**

  ```lm2
  audio.miniaudio\ma_engine_set_time(input_pEngine input_globalTime)
  ```

  **Implementation in header:** [miniaudio.h:78248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78248) · [LMX adapter: audio.lm2:45196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45196)

  Source: [miniaudio.h:11375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11375) · [LMX adapter: audio.lm2:45196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45196) · [miniaudio.h:78248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78248) · [LMX adapter: audio.lm2:45196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45196)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a03bdb621a14d71d).

  <a id="reading-method-capi_a03bdb621a14d71d"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_set_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L45212)

  **Call shape [`ma_engine_set_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L45212):**

  ```lm2
  audio.miniaudio\ma_engine_set_time_in_milliseconds(input_pEngine input_globalTime)
  ```

  **Implementation in header:** [miniaudio.h:78238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78238) · [LMX adapter: audio.lm2:45196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45196)

  Source: [miniaudio.h:11373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11373) · [LMX adapter: audio.lm2:45196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45196) · [miniaudio.h:78238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78238) · [LMX adapter: audio.lm2:45196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45196)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7ba0d6dfa296d605).

  <a id="reading-method-capi_7ba0d6dfa296d605"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_set_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45219)

  **Call shape [`ma_engine_set_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45219):**

  ```lm2
  audio.miniaudio\ma_engine_set_time_in_pcm_frames(input_pEngine input_globalTime)
  ```

  **Implementation in header:** [miniaudio.h:78233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78233) · [LMX adapter: audio.lm2:45196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45196)

  Source: [miniaudio.h:11372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11372) · [LMX adapter: audio.lm2:45196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45196) · [miniaudio.h:78233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78233) · [LMX adapter: audio.lm2:45196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45196)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_edc30f7f5cf26c80).

  <a id="reading-method-capi_edc30f7f5cf26c80"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L45081)

  **Call shape [`ma_engine_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L45081):**

  ```lm2
  audio.miniaudio\ma_engine_set_volume(input_pEngine input_volume)
  ```

  **Implementation in header:** [miniaudio.h:78326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78326) · [LMX adapter: audio.lm2:45072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45072)

  Source: [miniaudio.h:11381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11381) · [LMX adapter: audio.lm2:45072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45072) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:45072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45072)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fb54a38901680d58).

  <a id="reading-method-capi_fb54a38901680d58"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_start`](../../docs/core_catalog/bindings/audio.lm2#L51161)

  **Call shape [`ma_engine_start`](../../docs/core_catalog/bindings/audio.lm2#L51161):**

  ```lm2
  audio.miniaudio\ma_engine_start(input_pEngine)
  ```

  **Implementation in header:** [miniaudio.h:78268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78268) · [LMX adapter: audio.lm2:51155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51155)

  Source: [miniaudio.h:11379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11379) · [LMX adapter: audio.lm2:51155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51155) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:51155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51155)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c5a06c30e9fa237b).

  <a id="reading-method-capi_c5a06c30e9fa237b"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_stop`](../../docs/core_catalog/bindings/audio.lm2#L51167)

  **Call shape [`ma_engine_stop`](../../docs/core_catalog/bindings/audio.lm2#L51167):**

  ```lm2
  audio.miniaudio\ma_engine_stop(input_pEngine)
  ```

  **Implementation in header:** [miniaudio.h:78297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78297) · [LMX adapter: audio.lm2:51155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51155)

  Source: [miniaudio.h:11380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11380) · [LMX adapter: audio.lm2:51155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51155) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-294) · [LMX adapter: audio.lm2:51155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51155)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b553552c33f56b5c).

  <a id="reading-method-capi_b553552c33f56b5c"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_engine_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51248)

  **Upstream usage excerpt:**

  ```c
      ma_engine_play_sound(&engine, argv[1], NULL);

      printf("Press Enter to quit...");
      getchar();

      ma_engine_uninit(&engine);

      return 0;
  }
  ```

  Supply an audio file and a playback device. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_engine_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51248):**

  ```lm2
  audio.miniaudio\ma_engine_uninit(input_pEngine)
  ```

  **Implementation in header:** [miniaudio.h:78069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-78069) · [LMX adapter: audio.lm2:51243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51243)

  Source: [miniaudio.h:11361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-11361) · [LMX adapter: audio.lm2:51243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51243) · [engine_hello_world.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fengine_hello_world.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_46422ae207f8687c).

  <a id="reading-method-capi_46422ae207f8687c"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

<a id="family-audio-gain"></a>
### Gain and panning

| Arguments | Meaning and use |
| --- | --- |
| `pGainer`, `pFader` | Gain or fade processor state. |
| `pFramesIn`, `pFramesOut` | Input and output PCM data; size the buffers for the format, channels and requested frame or sample count. |
| `format`, `channels`, `sampleRate` | Sample format, channel count and sample rate in Hz; In/Out variants specify the two sides of a conversion. |
| `frameCount`, `lengthInFrames`, `startOffsetInFrames`, `smoothTimeInFrames` | Block size, fade duration, start offset and smoothing time in PCM frames. |
| `volumeBeg`, `volumeEnd`, `pVolume` | Initial/final linear volume; `pVolume` receives the current master gain of `gainer`. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio.ma_fader_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40186)

  **Call shape [`ma_fader_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40186):**

  ```lm2
  audio.miniaudio\ma_fader_config_init(input_format input_channels input_sampleRate)
  ```

  **Implementation in header:** [miniaudio.h:51485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51485) · [LMX adapter: audio.lm2:40178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40178)

  Source: [miniaudio.h:5118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5118) · [LMX adapter: audio.lm2:40178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40178) · [miniaudio.h:51485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51485) · [LMX adapter: audio.lm2:40178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40178)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ee12363e797ff2ad).

  <a id="reading-method-capi_ee12363e797ff2ad"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_fader_get_current_volume`](../../docs/core_catalog/bindings/audio.lm2#L49996)

  **Call shape [`ma_fader_get_current_volume`](../../docs/core_catalog/bindings/audio.lm2#L49996):**

  ```lm2
  audio.miniaudio\ma_fader_get_current_volume(input_pFader)
  ```

  **Implementation in header:** [miniaudio.h:51652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51652) · [LMX adapter: audio.lm2:49990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49990)

  Source: [miniaudio.h:5134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5134) · [LMX adapter: audio.lm2:49990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49990) · [miniaudio.h:5127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5127) · [LMX adapter: audio.lm2:49990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49990)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1430f79dda70e46b).

  <a id="reading-method-capi_1430f79dda70e46b"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_fader_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L42199)

  **Call shape [`ma_fader_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L42199):**

  ```lm2
  audio.miniaudio\ma_fader_get_data_format(input_pFader input_pFormat input_pChannels input_pSampleRate)
  ```

  **Implementation in header:** [miniaudio.h:51598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51598) · [LMX adapter: audio.lm2:42189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42189)

  Source: [miniaudio.h:5131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5131) · [LMX adapter: audio.lm2:42189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42189) · [miniaudio.h:51598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51598) · [LMX adapter: audio.lm2:42189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42189)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2e85c27985fc128f).

  <a id="reading-method-capi_2e85c27985fc128f"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_fader_init`](../../docs/core_catalog/bindings/audio.lm2#L42184)

  **Call shape [`ma_fader_init`](../../docs/core_catalog/bindings/audio.lm2#L42184):**

  ```lm2
  audio.miniaudio\ma_fader_init(input_pConfig input_pFader)
  ```

  **Implementation in header:** [miniaudio.h:51498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51498) · [LMX adapter: audio.lm2:42175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42175)

  Source: [miniaudio.h:5129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5129) · [LMX adapter: audio.lm2:42175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42175) · [miniaudio.h:5116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5116) · [LMX adapter: audio.lm2:42175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42175)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0db1b849762f55ba).

  <a id="reading-method-capi_0db1b849762f55ba"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_fader_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45387)

  **Call shape [`ma_fader_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45387):**

  ```lm2
  audio.miniaudio\ma_fader_process_pcm_frames(input_pFader input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:51524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51524) · [LMX adapter: audio.lm2:45373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45373)

  Source: [miniaudio.h:5130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5130) · [LMX adapter: audio.lm2:45373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45373) · [miniaudio.h:51524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51524) · [LMX adapter: audio.lm2:45373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45373)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8f06fdf10677f8c3).

  <a id="reading-method-capi_8f06fdf10677f8c3"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_fader_set_fade`](../../docs/core_catalog/bindings/audio.lm2#L45349)

  **Call shape [`ma_fader_set_fade`](../../docs/core_catalog/bindings/audio.lm2#L45349):**

  ```lm2
  audio.miniaudio\ma_fader_set_fade(input_pFader input_volumeBeg input_volumeEnd input_lengthInFrames)
  ```

  **Implementation in header:** [miniaudio.h:51617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51617) · [LMX adapter: audio.lm2:45338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45338)

  Source: [miniaudio.h:5132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5132) · [LMX adapter: audio.lm2:45338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45338) · [miniaudio.h:51617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51617) · [LMX adapter: audio.lm2:45338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45338)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9ae25c16ecda077e).

  <a id="reading-method-capi_9ae25c16ecda077e"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_fader_set_fade_ex`](../../docs/core_catalog/bindings/audio.lm2#L45368)

  **Call shape [`ma_fader_set_fade_ex`](../../docs/core_catalog/bindings/audio.lm2#L45368):**

  ```lm2
  audio.miniaudio\ma_fader_set_fade_ex(input_pFader input_volumeBeg input_volumeEnd input_lengthInFrames input_startOffsetInFrames)
  ```

  **Implementation in header:** [miniaudio.h:51622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51622) · [LMX adapter: audio.lm2:45354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45354)

  Source: [miniaudio.h:5133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5133) · [LMX adapter: audio.lm2:45354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45354) · [miniaudio.h:51622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51622) · [LMX adapter: audio.lm2:45354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45354)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c8da51edf1ebc658).

  <a id="reading-method-capi_c8da51edf1ebc658"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_gainer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L39746)

  **Call shape [`ma_gainer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L39746):**

  ```lm2
  audio.miniaudio\ma_gainer_config_init(input_channels input_smoothTimeInFrames)
  ```

  **Implementation in header:** [miniaudio.h:50717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50717) · [LMX adapter: audio.lm2:39740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39740)

  Source: [miniaudio.h:5047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5047) · [LMX adapter: audio.lm2:39740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39740) · [miniaudio.h:50717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50717) · [LMX adapter: audio.lm2:39740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39740)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b934b723ad87ad0f).

  <a id="reading-method-capi_b934b723ad87ad0f"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_gainer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42247)

  **Call shape [`ma_gainer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42247):**

  ```lm2
  audio.miniaudio\ma_gainer_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_25c954cad7f5b8d5"></a>
  **LMX example · `ma_gainer_get_heap_size`**

  A stereo fade keeps old and new gain for both channels. Allow 16 bytes.

  ```lm2
  StereoGain:
      const: stereo :@audio.miniaudio\ma_gainer_config
      return: int
      run:
          bytes :size_t 0
          status :audio.miniaudio\ma_result audio.miniaudio\ma_gainer_get_heap_size(stereo, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 16
  ```

  Four four-byte floats fill this space. A successful check confirms the gain state fits.

  **Implementation in header:** [miniaudio.h:50767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50767) · [LMX adapter: audio.lm2:42238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42238)

  Source: [miniaudio.h:5063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5063) · [LMX adapter: audio.lm2:42238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42238) · [miniaudio.h:5045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5045) · [LMX adapter: audio.lm2:42238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42238)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_25c954cad7f5b8d5).

  <a id="reading-method-capi_25c954cad7f5b8d5"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_gainer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L42260)

  **Call shape [`ma_gainer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L42260):**

  ```lm2
  audio.miniaudio\ma_gainer_get_master_volume(input_pGainer input_pVolume)
  ```

  **Implementation in header:** [miniaudio.h:51265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51265) · [LMX adapter: audio.lm2:42252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42252)

  Source: [miniaudio.h:5071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5071) · [LMX adapter: audio.lm2:42252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42252) · [miniaudio.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5061) · [LMX adapter: audio.lm2:42252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42252)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f839fa768b175c7b).

  <a id="reading-method-capi_f839fa768b175c7b"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_gainer_init`](../../docs/core_catalog/bindings/audio.lm2#L42233)

  **Call shape [`ma_gainer_init`](../../docs/core_catalog/bindings/audio.lm2#L42233):**

  ```lm2
  audio.miniaudio\ma_gainer_init(input_pConfig input_pAllocationCallbacks input_pGainer)
  ```

  **Implementation in header:** [miniaudio.h:50828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50828) · [LMX adapter: audio.lm2:42221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42221)

  Source: [miniaudio.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5065) · [LMX adapter: audio.lm2:42221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42221) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:42221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42221)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6d8af87c04dd646c).

  <a id="reading-method-capi_6d8af87c04dd646c"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_gainer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42216)

  **Call shape [`ma_gainer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42216):**

  ```lm2
  audio.miniaudio\ma_gainer_init_preallocated(input_pConfig input_pHeap input_pGainer)
  ```

  **Implementation in header:** [miniaudio.h:50789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50789) · [LMX adapter: audio.lm2:42204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42204)

  Source: [miniaudio.h:5064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5064) · [LMX adapter: audio.lm2:42204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42204) · [miniaudio.h:5045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5045) · [LMX adapter: audio.lm2:42204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42204)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_502518392d0cab90).

  <a id="reading-method-capi_502518392d0cab90"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_gainer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45433)

  **Call shape [`ma_gainer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45433):**

  ```lm2
  audio.miniaudio\ma_gainer_process_pcm_frames(input_pGainer input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Implementation in header:** [miniaudio.h:51190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51190) · [LMX adapter: audio.lm2:45419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45419)

  Source: [miniaudio.h:5067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5067) · [LMX adapter: audio.lm2:45419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45419) · [miniaudio.h:51190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51190) · [LMX adapter: audio.lm2:45419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45419)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ed8b6fd03a292b12).

  <a id="reading-method-capi_ed8b6fd03a292b12"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_gainer_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L45401)

  **Call shape [`ma_gainer_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L45401):**

  ```lm2
  audio.miniaudio\ma_gainer_set_gain(input_pGainer input_newGain)
  ```

  **Implementation in header:** [miniaudio.h:51218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51218) · [LMX adapter: audio.lm2:45392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45392)

  Source: [miniaudio.h:5068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5068) · [LMX adapter: audio.lm2:45392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45392) · [miniaudio.h:51218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51218) · [LMX adapter: audio.lm2:45392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45392)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0aa2dac42d18a64c).

  <a id="reading-method-capi_0aa2dac42d18a64c"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_gainer_set_gains`](../../docs/core_catalog/bindings/audio.lm2#L45459)

  **Call shape [`ma_gainer_set_gains`](../../docs/core_catalog/bindings/audio.lm2#L45459):**

  ```lm2
  audio.miniaudio\ma_gainer_set_gains(input_pGainer input_pNewGains)
  ```

  **Implementation in header:** [miniaudio.h:51236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51236) · [LMX adapter: audio.lm2:45451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45451)

  Source: [miniaudio.h:5069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5069) · [LMX adapter: audio.lm2:45451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45451) · [miniaudio.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5061) · [LMX adapter: audio.lm2:45451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45451)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e0699f91bf7b94a6).

  <a id="reading-method-capi_e0699f91bf7b94a6"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_gainer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L45414)

  **Call shape [`ma_gainer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L45414):**

  ```lm2
  audio.miniaudio\ma_gainer_set_master_volume(input_pGainer input_volume)
  ```

  **Implementation in header:** [miniaudio.h:51254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-51254) · [LMX adapter: audio.lm2:45405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45405)

  Source: [miniaudio.h:5070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5070) · [LMX adapter: audio.lm2:45405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45405) · [miniaudio.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5061) · [LMX adapter: audio.lm2:45405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45405)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b24202a671bd12f3).

  <a id="reading-method-capi_b24202a671bd12f3"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_gainer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L45446)

  **Call shape [`ma_gainer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L45446):**

  ```lm2
  audio.miniaudio\ma_gainer_uninit(input_pGainer input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:50858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-50858) · [LMX adapter: audio.lm2:45438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45438)

  Source: [miniaudio.h:5066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-5066) · [LMX adapter: audio.lm2:45438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45438) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:45438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45438)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eba3c3c23be9a703).

  <a id="reading-method-capi_eba3c3c23be9a703"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

<a id="family-audio-graph"></a>
### Processing graph and nodes

| Arguments | Meaning and use |
| --- | --- |
| `pNode`, `pOtherNode`, `pNodeGraph`, `pSplitterNode` | A node, the node connected to it and their owning graph; a splitter branches the signal. |
| `outputBusIndex`, `inputBusIndex`, `otherNodeInputBusIndex` | Output and input bus indices for a connection. |
| `globalTime`, `globalTimeBeg`, `globalTimeEnd`, `state` | A time or interval in PCM frames, and node state on that timeline. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Output buffer, requested PCM-frame count and actual frames obtained. |
| `volume` | Linear output-bus volume. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio.ma_node_attach_output_bus`](../../docs/core_catalog/bindings/audio.lm2#L46529)

  **Upstream usage excerpt:**

  ```c
          printf("ERROR: Failed to initialize low pass filter node.");
          return -1;
      }

      /* Connect the output bus of the low pass filter node to the input bus of the endpoint. */
      ma_node_attach_output_bus(&g_lpfNode, 0, ma_node_graph_get_endpoint(&g_nodeGraph), 0);

      /* Set the volume of the low pass filter to make it more of less impactful. */
      ma_node_set_output_bus_volume(&g_lpfNode, 0, LPF_BIAS);
  }


  /* Echo / Delay. */
  ```

  Use an available audio device and the arguments specified in the source. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_node_attach_output_bus`](../../docs/core_catalog/bindings/audio.lm2#L46529):**

  ```lm2
  audio.miniaudio\ma_node_attach_output_bus(input_pNode input_outputBusIndex input_pOtherNode input_otherNodeInputBusIndex)
  ```

  **Implementation in header:** [miniaudio.h:75135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75135) · [LMX adapter: audio.lm2:46515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46515)

  Source: [miniaudio.h:10818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10818) · [LMX adapter: audio.lm2:46515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46515) · [node_graph.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c95c0a2f9db14e1b).

  <a id="reading-method-capi_c95c0a2f9db14e1b"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L49688)

  **Call shape [`ma_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L49688):**

  ```lm2
  audio.miniaudio\ma_node_config_init()
  ```

  **Implementation in header:** [miniaudio.h:74590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-74590) · [LMX adapter: audio.lm2:49683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49683)

  Source: [miniaudio.h:10735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10735) · [LMX adapter: audio.lm2:49683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49683)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6f357d5926ab338c).

  <a id="reading-method-capi_6f357d5926ab338c"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_detach_all_output_buses`](../../docs/core_catalog/bindings/audio.lm2#L51426)

  **Call shape [`ma_node_detach_all_output_buses`](../../docs/core_catalog/bindings/audio.lm2#L51426):**

  ```lm2
  audio.miniaudio\ma_node_detach_all_output_buses(input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:75120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75120) · [LMX adapter: audio.lm2:51420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51420)

  Source: [miniaudio.h:10820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10820) · [LMX adapter: audio.lm2:51420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51420) · [miniaudio.h:10780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10780) · [LMX adapter: audio.lm2:51420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51420)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3ac06cd618d0b33f).

  <a id="reading-method-capi_3ac06cd618d0b33f"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_detach_output_bus`](../../docs/core_catalog/bindings/audio.lm2#L46494)

  **Call shape [`ma_node_detach_output_bus`](../../docs/core_catalog/bindings/audio.lm2#L46494):**

  ```lm2
  audio.miniaudio\ma_node_detach_output_bus(input_pNode input_outputBusIndex)
  ```

  **Implementation in header:** [miniaudio.h:75093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75093) · [LMX adapter: audio.lm2:46486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46486)

  Source: [miniaudio.h:10819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10819) · [LMX adapter: audio.lm2:46486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46486) · [miniaudio.h:75093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75093) · [LMX adapter: audio.lm2:46486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46486)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a71dedfe18716cef).

  <a id="reading-method-capi_a71dedfe18716cef"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46393)

  **Call shape [`ma_node_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46393):**

  ```lm2
  audio.miniaudio\ma_node_get_heap_size(input_pNodeGraph input_pConfig input_pHeapSizeInBytes)
  ```

  **Implementation in header:** [miniaudio.h:74826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-74826) · [LMX adapter: audio.lm2:46381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46381)

  Source: [miniaudio.h:10809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10809) · [LMX adapter: audio.lm2:46381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46381) · [miniaudio.h:10733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10733) · [LMX adapter: audio.lm2:46381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46381)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e2babac4e240f685).

  <a id="reading-method-capi_e2babac4e240f685"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_get_input_bus_count`](../../docs/core_catalog/bindings/audio.lm2#L50122)

  **Call shape [`ma_node_get_input_bus_count`](../../docs/core_catalog/bindings/audio.lm2#L50122):**

  ```lm2
  audio.miniaudio\ma_node_get_input_bus_count(input_pNode)
  ```

  <a id="worked-capi_3f436d8149f193f4"></a>
  **LMX example · `ma_node_get_input_bus_count`**

  Check whether speech and music can feed separate mixer inputs.

  ```lm2
  CanMixPair:
      const: mixer :@audio.miniaudio\ma_node
      return: int
      run:
          buses :audio.miniaudio\ma_uint32 audio.miniaudio\ma_node_get_input_bus_count(mixer)
          return: buses >= 2
  ```

  Two input buses suffice. Each bus may carry several audio channels.

  **Implementation in header:** [miniaudio.h:75003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75003) · [LMX adapter: audio.lm2:50116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50116)

  Source: [miniaudio.h:10814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10814) · [LMX adapter: audio.lm2:50116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50116) · [miniaudio.h:10780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10780) · [LMX adapter: audio.lm2:50116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50116)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3f436d8149f193f4).

  <a id="reading-method-capi_3f436d8149f193f4"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L42978)

  **Call shape [`ma_node_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L42978):**

  ```lm2
  audio.miniaudio\ma_node_get_input_channels(input_pNode input_inputBusIndex)
  ```

  **Implementation in header:** [miniaudio.h:75022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75022) · [LMX adapter: audio.lm2:42970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42970)

  Source: [miniaudio.h:10816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10816) · [LMX adapter: audio.lm2:42970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42970) · [miniaudio.h:75022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75022) · [LMX adapter: audio.lm2:42970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42970)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d8745a146d393f0c).

  <a id="reading-method-capi_d8745a146d393f0c"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_get_node_graph`](../../docs/core_catalog/bindings/audio.lm2#L50148)

  **Call shape [`ma_node_get_node_graph`](../../docs/core_catalog/bindings/audio.lm2#L50148):**

  ```lm2
  audio.miniaudio\ma_node_get_node_graph(input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:74994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-74994) · [LMX adapter: audio.lm2:50142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50142)

  Source: [miniaudio.h:10813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10813) · [LMX adapter: audio.lm2:50142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50142) · [miniaudio.h:10780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10780) · [LMX adapter: audio.lm2:50142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50142)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5d8d03719b7f8016).

  <a id="reading-method-capi_5d8d03719b7f8016"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_get_output_bus_count`](../../docs/core_catalog/bindings/audio.lm2#L50128)

  **Call shape [`ma_node_get_output_bus_count`](../../docs/core_catalog/bindings/audio.lm2#L50128):**

  ```lm2
  audio.miniaudio\ma_node_get_output_bus_count(input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:75012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75012) · [LMX adapter: audio.lm2:50116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50116)

  Source: [miniaudio.h:10815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10815) · [LMX adapter: audio.lm2:50116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50116) · [miniaudio.h:10780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10780) · [LMX adapter: audio.lm2:50116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50116)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_363b70dc619c1132).

  <a id="reading-method-capi_363b70dc619c1132"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_get_output_bus_volume`](../../docs/core_catalog/bindings/audio.lm2#L42990)

  **Call shape [`ma_node_get_output_bus_volume`](../../docs/core_catalog/bindings/audio.lm2#L42990):**

  ```lm2
  audio.miniaudio\ma_node_get_output_bus_volume(input_pNode input_outputBusIndex)
  ```

  **Implementation in header:** [miniaudio.h:75178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75178) · [LMX adapter: audio.lm2:42982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42982)

  Source: [miniaudio.h:10822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10822) · [LMX adapter: audio.lm2:42982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42982) · [miniaudio.h:75178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75178) · [LMX adapter: audio.lm2:42982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42982)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2bd8a2fffe8c7354).

  <a id="reading-method-capi_2bd8a2fffe8c7354"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L43002)

  **Call shape [`ma_node_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L43002):**

  ```lm2
  audio.miniaudio\ma_node_get_output_channels(input_pNode input_outputBusIndex)
  ```

  **Implementation in header:** [miniaudio.h:75037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75037) · [LMX adapter: audio.lm2:42994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42994)

  Source: [miniaudio.h:10817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10817) · [LMX adapter: audio.lm2:42994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42994) · [miniaudio.h:75037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75037) · [LMX adapter: audio.lm2:42994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42994)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5b4b55a02ef04297).

  <a id="reading-method-capi_5b4b55a02ef04297"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_get_state`](../../docs/core_catalog/bindings/audio.lm2#L50112)

  **Call shape [`ma_node_get_state`](../../docs/core_catalog/bindings/audio.lm2#L50112):**

  ```lm2
  audio.miniaudio\ma_node_get_state(input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:75206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75206) · [LMX adapter: audio.lm2:50106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50106)

  Source: [miniaudio.h:10824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10824) · [LMX adapter: audio.lm2:50106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50106) · [miniaudio.h:10780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10780) · [LMX adapter: audio.lm2:50106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50106)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5b2078ee6e18c986).

  <a id="reading-method-capi_5b2078ee6e18c986"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_get_state_by_time`](../../docs/core_catalog/bindings/audio.lm2#L43015)

  **Call shape [`ma_node_get_state_by_time`](../../docs/core_catalog/bindings/audio.lm2#L43015):**

  ```lm2
  audio.miniaudio\ma_node_get_state_by_time(input_pNode input_globalTime)
  ```

  **Implementation in header:** [miniaudio.h:75247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75247) · [LMX adapter: audio.lm2:43007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43007)

  Source: [miniaudio.h:10827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10827) · [LMX adapter: audio.lm2:43007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43007) · [miniaudio.h:75247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75247) · [LMX adapter: audio.lm2:43007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43007)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0a76bc1ba227b892).

  <a id="reading-method-capi_0a76bc1ba227b892"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_get_state_by_time_range`](../../docs/core_catalog/bindings/audio.lm2#L43029)

  **Call shape [`ma_node_get_state_by_time_range`](../../docs/core_catalog/bindings/audio.lm2#L43029):**

  ```lm2
  audio.miniaudio\ma_node_get_state_by_time_range(input_pNode input_globalTimeBeg input_globalTimeEnd)
  ```

  **Implementation in header:** [miniaudio.h:75256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75256) · [LMX adapter: audio.lm2:43020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43020)

  Source: [miniaudio.h:10828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10828) · [LMX adapter: audio.lm2:43020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43020) · [miniaudio.h:75256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75256) · [LMX adapter: audio.lm2:43020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43020)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e9151160fe5b64ce).

  <a id="reading-method-capi_e9151160fe5b64ce"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_get_state_time`](../../docs/core_catalog/bindings/audio.lm2#L42965)

  **Call shape [`ma_node_get_state_time`](../../docs/core_catalog/bindings/audio.lm2#L42965):**

  ```lm2
  audio.miniaudio\ma_node_get_state_time(input_pNode input_state)
  ```

  **Implementation in header:** [miniaudio.h:75233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75233) · [LMX adapter: audio.lm2:42957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42957)

  Source: [miniaudio.h:10826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10826) · [LMX adapter: audio.lm2:42957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42957) · [miniaudio.h:10780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10780) · [LMX adapter: audio.lm2:42957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42957)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_866a76334ad74f61).

  <a id="reading-method-capi_866a76334ad74f61"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_get_time`](../../docs/core_catalog/bindings/audio.lm2#L50138)

  **Call shape [`ma_node_get_time`](../../docs/core_catalog/bindings/audio.lm2#L50138):**

  ```lm2
  audio.miniaudio\ma_node_get_time(input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:75288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75288) · [LMX adapter: audio.lm2:50132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50132)

  Source: [miniaudio.h:10829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10829) · [LMX adapter: audio.lm2:50132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50132) · [miniaudio.h:10780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10780) · [LMX adapter: audio.lm2:50132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50132)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fb7090328d100f10).

  <a id="reading-method-capi_fb7090328d100f10"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_graph_config_init`](../../docs/core_catalog/bindings/audio.lm2#L39755)

  **Upstream usage excerpt:**

  ```c
  int iarg;
  ma_result result;

  /* We'll set up our nodes starting from the end and working our way back to the start. We'll need to set up the graph first. */
  {
      ma_node_graph_config nodeGraphConfig = ma_node_graph_config_init(CHANNELS);

      result = ma_node_graph_init(&nodeGraphConfig, NULL, &g_nodeGraph);
      if (result != MA_SUCCESS) {
          printf("ERROR: Failed to initialize node graph.");
          return -1;
      }
  }
  ```

  Use an available audio device and the arguments specified in the source. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_node_graph_config_init`](../../docs/core_catalog/bindings/audio.lm2#L39755):**

  ```lm2
  audio.miniaudio\ma_node_graph_config_init(input_channels)
  ```

  **Implementation in header:** [miniaudio.h:73795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-73795) · [LMX adapter: audio.lm2:39750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39750)

  Source: [miniaudio.h:10840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10840) · [LMX adapter: audio.lm2:39750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39750) · [node_graph.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=en#line-100)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f408c22376022b49).

  <a id="reading-method-capi_f408c22376022b49"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_graph_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L50159)

  **Call shape [`ma_node_graph_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L50159):**

  ```lm2
  audio.miniaudio\ma_node_graph_get_channels(input_pNodeGraph)
  ```

  **Implementation in header:** [miniaudio.h:74081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-74081) · [LMX adapter: audio.lm2:50153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50153)

  Source: [miniaudio.h:10863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10863) · [LMX adapter: audio.lm2:50153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50153) · [miniaudio.h:10843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10843) · [LMX adapter: audio.lm2:50153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50153)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6270d641d818aa29).

  <a id="reading-method-capi_6270d641d818aa29"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_graph_get_endpoint`](../../docs/core_catalog/bindings/audio.lm2#L51437)

  **Upstream usage excerpt:**

  ```c
          printf("ERROR: Failed to initialize low pass filter node.");
          return -1;
      }

      /* Connect the output bus of the low pass filter node to the input bus of the endpoint. */
      ma_node_attach_output_bus(&g_lpfNode, 0, ma_node_graph_get_endpoint(&g_nodeGraph), 0);

      /* Set the volume of the low pass filter to make it more of less impactful. */
      ma_node_set_output_bus_volume(&g_lpfNode, 0, LPF_BIAS);
  }


  /* Echo / Delay. */
  ```

  Use an available audio device and the arguments specified in the source. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_node_graph_get_endpoint`](../../docs/core_catalog/bindings/audio.lm2#L51437):**

  ```lm2
  audio.miniaudio\ma_node_graph_get_endpoint(input_pNodeGraph)
  ```

  **Implementation in header:** [miniaudio.h:73970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-73970) · [LMX adapter: audio.lm2:51431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51431)

  Source: [miniaudio.h:10861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10861) · [LMX adapter: audio.lm2:51431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-51431) · [node_graph.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4cd34eb24a669938).

  <a id="reading-method-capi_4cd34eb24a669938"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_graph_get_processing_size_in_frames`](../../docs/core_catalog/bindings/audio.lm2#L50165)

  **Call shape [`ma_node_graph_get_processing_size_in_frames`](../../docs/core_catalog/bindings/audio.lm2#L50165):**

  ```lm2
  audio.miniaudio\ma_node_graph_get_processing_size_in_frames(input_pNodeGraph)
  ```

  **Implementation in header:** [miniaudio.h:74108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-74108) · [LMX adapter: audio.lm2:50153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50153)

  Source: [miniaudio.h:10866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10866) · [LMX adapter: audio.lm2:50153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50153) · [miniaudio.h:10843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10843) · [LMX adapter: audio.lm2:50153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50153)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8fd851221de879b4).

  <a id="reading-method-capi_8fd851221de879b4"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_graph_get_time`](../../docs/core_catalog/bindings/audio.lm2#L50175)

  **Call shape [`ma_node_graph_get_time`](../../docs/core_catalog/bindings/audio.lm2#L50175):**

  ```lm2
  audio.miniaudio\ma_node_graph_get_time(input_pNodeGraph)
  ```

  **Implementation in header:** [miniaudio.h:74090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-74090) · [LMX adapter: audio.lm2:50169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50169)

  Source: [miniaudio.h:10864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10864) · [LMX adapter: audio.lm2:50169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50169) · [miniaudio.h:10843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10843) · [LMX adapter: audio.lm2:50169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-50169)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f1417526079c1862).

  <a id="reading-method-capi_f1417526079c1862"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_graph_init`](../../docs/core_catalog/bindings/audio.lm2#L42952)

  **Upstream usage excerpt:**

  ```c

  /* We'll set up our nodes starting from the end and working our way back to the start. We'll need to set up the graph first. */
  {
      ma_node_graph_config nodeGraphConfig = ma_node_graph_config_init(CHANNELS);

      result = ma_node_graph_init(&nodeGraphConfig, NULL, &g_nodeGraph);
      if (result != MA_SUCCESS) {
          printf("ERROR: Failed to initialize node graph.");
          return -1;
      }
  }


  ```

  Use an available audio device and the arguments specified in the source. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_node_graph_init`](../../docs/core_catalog/bindings/audio.lm2#L42952):**

  ```lm2
  audio.miniaudio\ma_node_graph_init(input_pConfig input_pAllocationCallbacks input_pNodeGraph)
  ```

  **Implementation in header:** [miniaudio.h:73877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-73877) · [LMX adapter: audio.lm2:42940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42940)

  Source: [miniaudio.h:10859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10859) · [LMX adapter: audio.lm2:42940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42940) · [node_graph.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=en#line-102)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b36aeb7c90e2f926).

  <a id="reading-method-capi_b36aeb7c90e2f926"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_graph_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46163)

  **Upstream usage excerpt:**

  ```c
  {
      /*
      Hearing the output of the node graph is as easy as reading straight into the output buffer. You just need to
      make sure you use a consistent data format or else you'll need to do your own conversion.
      */
      ma_node_graph_read_pcm_frames(&g_nodeGraph, pOutput, frameCount, NULL);

      (void)pInput;   /* Unused. */
      (void)pDevice;  /* Unused. */
  }

  int main(int argc, char** argv)
  {
  ```

  Use an available audio device and the arguments specified in the source. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_node_graph_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46163):**

  ```lm2
  audio.miniaudio\ma_node_graph_read_pcm_frames(input_pNodeGraph input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Implementation in header:** [miniaudio.h:73979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-73979) · [LMX adapter: audio.lm2:46149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46149)

  Source: [miniaudio.h:10862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10862) · [LMX adapter: audio.lm2:46149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46149) · [node_graph.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=en#line-87)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1f80946359537442).

  <a id="reading-method-capi_1f80946359537442"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_graph_set_time`](../../docs/core_catalog/bindings/audio.lm2#L46144)

  **Call shape [`ma_node_graph_set_time`](../../docs/core_catalog/bindings/audio.lm2#L46144):**

  ```lm2
  audio.miniaudio\ma_node_graph_set_time(input_pNodeGraph input_globalTime)
  ```

  **Implementation in header:** [miniaudio.h:74099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-74099) · [LMX adapter: audio.lm2:46136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46136)

  Source: [miniaudio.h:10865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10865) · [LMX adapter: audio.lm2:46136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46136) · [miniaudio.h:74099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-74099) · [LMX adapter: audio.lm2:46136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46136)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d9e990423c61539a).

  <a id="reading-method-capi_d9e990423c61539a"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_graph_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46176)

  **Upstream usage excerpt:**

  ```c

          /* Low Pass Filter */
          ma_lpf_node_uninit(&g_lpfNode, NULL);

          /* Node Graph */
          ma_node_graph_uninit(&g_nodeGraph, NULL);
      }

      return 0;
  }
  ```

  Use an available audio device and the arguments specified in the source. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_node_graph_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46176):**

  ```lm2
  audio.miniaudio\ma_node_graph_uninit(input_pNodeGraph input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:73950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-73950) · [LMX adapter: audio.lm2:46168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46168)

  Source: [miniaudio.h:10860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10860) · [LMX adapter: audio.lm2:46168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46168) · [node_graph.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=en#line-244)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3273860907c25166).

  <a id="reading-method-capi_3273860907c25166"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46376)

  **Call shape [`ma_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46376):**

  ```lm2
  audio.miniaudio\ma_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:74939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-74939) · [LMX adapter: audio.lm2:46361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46361)

  Source: [miniaudio.h:10811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10811) · [LMX adapter: audio.lm2:46361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46361) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:46361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46361)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2a95ad48febfccea).

  <a id="reading-method-capi_2a95ad48febfccea"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46356)

  **Call shape [`ma_node_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46356):**

  ```lm2
  audio.miniaudio\ma_node_init_preallocated(input_pNodeGraph input_pConfig input_pHeap input_pNode)
  ```

  **Implementation in header:** [miniaudio.h:74847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-74847) · [LMX adapter: audio.lm2:46341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46341)

  Source: [miniaudio.h:10810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10810) · [LMX adapter: audio.lm2:46341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46341) · [miniaudio.h:10733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10733) · [LMX adapter: audio.lm2:46341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46341)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6817930cdbac5535).

  <a id="reading-method-capi_6817930cdbac5535"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_set_output_bus_volume`](../../docs/core_catalog/bindings/audio.lm2#L46510)

  **Upstream usage excerpt:**

  ```c

      /* Connect the output bus of the low pass filter node to the input bus of the endpoint. */
      ma_node_attach_output_bus(&g_lpfNode, 0, ma_node_graph_get_endpoint(&g_nodeGraph), 0);

      /* Set the volume of the low pass filter to make it more of less impactful. */
      ma_node_set_output_bus_volume(&g_lpfNode, 0, LPF_BIAS);
  }


  /* Echo / Delay. */
  {
      ma_delay_node_config delayNodeConfig = ma_delay_node_config_init(CHANNELS, SAMPLE_RATE, (ma_uint32)(SAMPLE_RATE * DELAY_IN_SECONDS), DECAY);

  ```

  Use an available audio device and the arguments specified in the source. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_node_set_output_bus_volume`](../../docs/core_catalog/bindings/audio.lm2#L46510):**

  ```lm2
  audio.miniaudio\ma_node_set_output_bus_volume(input_pNode input_outputBusIndex input_volume)
  ```

  **Implementation in header:** [miniaudio.h:75163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75163) · [LMX adapter: audio.lm2:46499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46499)

  Source: [miniaudio.h:10821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10821) · [LMX adapter: audio.lm2:46499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46499) · [node_graph.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=en#line-124)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2179fd0711d30020).

  <a id="reading-method-capi_2179fd0711d30020"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_set_state`](../../docs/core_catalog/bindings/audio.lm2#L46466)

  **Call shape [`ma_node_set_state`](../../docs/core_catalog/bindings/audio.lm2#L46466):**

  ```lm2
  audio.miniaudio\ma_node_set_state(input_pNode input_state)
  ```

  **Implementation in header:** [miniaudio.h:75193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75193) · [LMX adapter: audio.lm2:46458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46458)

  Source: [miniaudio.h:10823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10823) · [LMX adapter: audio.lm2:46458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46458) · [miniaudio.h:10780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10780) · [LMX adapter: audio.lm2:46458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46458)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_67f9d7db42facdaf).

  <a id="reading-method-capi_67f9d7db42facdaf"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_set_state_time`](../../docs/core_catalog/bindings/audio.lm2#L46481)

  **Call shape [`ma_node_set_state_time`](../../docs/core_catalog/bindings/audio.lm2#L46481):**

  ```lm2
  audio.miniaudio\ma_node_set_state_time(input_pNode input_state input_globalTime)
  ```

  **Implementation in header:** [miniaudio.h:75217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75217) · [LMX adapter: audio.lm2:46471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46471)

  Source: [miniaudio.h:10825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10825) · [LMX adapter: audio.lm2:46471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46471) · [miniaudio.h:75217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75217) · [LMX adapter: audio.lm2:46471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46471)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_24e7152a21f387b9).

  <a id="reading-method-capi_24e7152a21f387b9"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_set_time`](../../docs/core_catalog/bindings/audio.lm2#L46542)

  **Call shape [`ma_node_set_time`](../../docs/core_catalog/bindings/audio.lm2#L46542):**

  ```lm2
  audio.miniaudio\ma_node_set_time(input_pNode input_localTime)
  ```

  **Implementation in header:** [miniaudio.h:75297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75297) · [LMX adapter: audio.lm2:46534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46534)

  Source: [miniaudio.h:10830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10830) · [LMX adapter: audio.lm2:46534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46534) · [miniaudio.h:75297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75297) · [LMX adapter: audio.lm2:46534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46534)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_14b48ac2e6e1ecbb).

  <a id="reading-method-capi_14b48ac2e6e1ecbb"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46555)

  **Call shape [`ma_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46555):**

  ```lm2
  audio.miniaudio\ma_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:74969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-74969) · [LMX adapter: audio.lm2:46547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46547)

  Source: [miniaudio.h:10812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10812) · [LMX adapter: audio.lm2:46547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46547) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:46547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46547)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_312025ca1d768c34).

  <a id="reading-method-capi_312025ca1d768c34"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_splitter_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L39764)

  **Upstream usage excerpt:**

  ```c
  }


  /* Splitter. */
  {
      ma_splitter_node_config splitterNodeConfig = ma_splitter_node_config_init(CHANNELS);

      result = ma_splitter_node_init(&g_nodeGraph, &splitterNodeConfig, NULL, &g_splitterNode);
      if (result != MA_SUCCESS) {
          printf("ERROR: Failed to initialize splitter node.");
          return -1;
      }

  ```

  Use an available audio device and the arguments specified in the source. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_splitter_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L39764):**

  ```lm2
  audio.miniaudio\ma_splitter_node_config_init(input_channels)
  ```

  **Implementation in header:** [miniaudio.h:75832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75832) · [LMX adapter: audio.lm2:39759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39759)

  Source: [miniaudio.h:10900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10900) · [LMX adapter: audio.lm2:39759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-39759) · [node_graph.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=en#line-148)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_40a46d3c5f3b79c0).

  <a id="reading-method-capi_40a46d3c5f3b79c0"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_splitter_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46453)

  **Upstream usage excerpt:**

  ```c

  /* Splitter. */
  {
      ma_splitter_node_config splitterNodeConfig = ma_splitter_node_config_init(CHANNELS);

      result = ma_splitter_node_init(&g_nodeGraph, &splitterNodeConfig, NULL, &g_splitterNode);
      if (result != MA_SUCCESS) {
          printf("ERROR: Failed to initialize splitter node.");
          return -1;
      }

      /* Connect output bus 0 to the input bus of the low pass filter node, and output bus 1 to the input bus of the delay node. */
      ma_node_attach_output_bus(&g_splitterNode, 0, &g_lpfNode,   0);
  ```

  Use an available audio device and the arguments specified in the source. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_splitter_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46453):**

  ```lm2
  audio.miniaudio\ma_splitter_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pSplitterNode)
  ```

  **Implementation in header:** [miniaudio.h:75875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75875) · [LMX adapter: audio.lm2:46438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46438)

  Source: [miniaudio.h:10908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10908) · [LMX adapter: audio.lm2:46438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-46438) · [node_graph.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=en#line-150)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b04e5793a90f5ee6).

  <a id="reading-method-capi_b04e5793a90f5ee6"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

- [`audio.ma_splitter_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49068)

  **Upstream usage excerpt:**

  ```c
      ma_data_source_node_uninit(&g_pSoundNodes[iSound].node, NULL);
      ma_decoder_uninit(&g_pSoundNodes[iSound].decoder);
  }

  /* Splitter. */
  ma_splitter_node_uninit(&g_splitterNode, NULL);

  /* Echo / Delay */
  ma_delay_node_uninit(&g_delayNode, NULL);

  /* Low Pass Filter */
  ma_lpf_node_uninit(&g_lpfNode, NULL);

  ```

  Use an available audio device and the arguments specified in the source. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_splitter_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49068):**

  ```lm2
  audio.miniaudio\ma_splitter_node_uninit(input_pSplitterNode input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:75917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-75917) · [LMX adapter: audio.lm2:49060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49060)

  Source: [miniaudio.h:10909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-10909) · [LMX adapter: audio.lm2:49060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-49060) · [node_graph.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=en#line-235)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_98ccbda2c3e50a4c).

  <a id="reading-method-capi_98ccbda2c3e50a4c"></a>

  [Explore: How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en)

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
