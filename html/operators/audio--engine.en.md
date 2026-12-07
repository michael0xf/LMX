# Audio engine and processing graph

Audio engine and processing graph — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

An audio engine combines sources, a processing graph and output. Nodes connect through output and input buses; reading the output node pulls processing through the graph. Engine and node settings are supplied through their configurations.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L735) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L37149) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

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

- [`audio\cs_update`](../../docs/core_catalog/bindings/audio.lm2#L856)

  Call this function once per game-tick.

  **Call shape [`cs_update`](../../docs/core_catalog/bindings/audio.lm2#L856):**

  ```lm2
  audio\cute_sound\cs_update(input_dt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cute_sound.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L207) · [cute_sound.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_55d0ac352aafe132).

- [`audio\ma_engine_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47212)

  **Call shape [`ma_engine_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47212):**

  ```lm2
  audio\miniaudio\ma_engine_config_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [miniaudio.h:11330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11330)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9787b3d79c4b5692).

- [`audio\ma_engine_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L37338)

  **Call shape [`ma_engine_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L37338):**

  ```lm2
  audio\miniaudio\ma_engine_get_channels(input_pEngine)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11376)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_02d3cceefb2e8775).

- [`audio\ma_engine_get_device`](../../docs/core_catalog/bindings/audio.lm2#L47574)

  **Call shape [`ma_engine_get_device`](../../docs/core_catalog/bindings/audio.lm2#L47574):**

  ```lm2
  audio\miniaudio\ma_engine_get_device(input_pEngine)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11367)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ac907b91c7a09a25).

- [`audio\ma_engine_get_endpoint`](../../docs/core_catalog/bindings/audio.lm2#L47592)

  **Call shape [`ma_engine_get_endpoint`](../../docs/core_catalog/bindings/audio.lm2#L47592):**

  ```lm2
  audio\miniaudio\ma_engine_get_endpoint(input_pEngine)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11369)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3a2be6c3c8104f13).

- [`audio\ma_engine_get_gain_db`](../../docs/core_catalog/bindings/audio.lm2#L47560)

  **Call shape [`ma_engine_get_gain_db`](../../docs/core_catalog/bindings/audio.lm2#L47560):**

  ```lm2
  audio\miniaudio\ma_engine_get_gain_db(input_pEngine)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11384)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2da181cf1ed8689e).

- [`audio\ma_engine_get_log`](../../docs/core_catalog/bindings/audio.lm2#L47583)

  **Call shape [`ma_engine_get_log`](../../docs/core_catalog/bindings/audio.lm2#L47583):**

  ```lm2
  audio\miniaudio\ma_engine_get_log(input_pEngine)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11368)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7f2df14b5825c11f).

- [`audio\ma_engine_get_node_graph`](../../docs/core_catalog/bindings/audio.lm2#L47601)

  **Call shape [`ma_engine_get_node_graph`](../../docs/core_catalog/bindings/audio.lm2#L47601):**

  ```lm2
  audio\miniaudio\ma_engine_get_node_graph(input_pEngine)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11363)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a807224648320ead).

- [`audio\ma_engine_get_resource_manager`](../../docs/core_catalog/bindings/audio.lm2#L47610)

  **Call shape [`ma_engine_get_resource_manager`](../../docs/core_catalog/bindings/audio.lm2#L47610):**

  ```lm2
  audio\miniaudio\ma_engine_get_resource_manager(input_pEngine)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11365)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2a11342ccf67b69c).

- [`audio\ma_engine_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L37348)

  **Call shape [`ma_engine_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L37348):**

  ```lm2
  audio\miniaudio\ma_engine_get_sample_rate(input_pEngine)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11377)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a75e67638e298ec9).

- [`audio\ma_engine_get_time`](../../docs/core_catalog/bindings/audio.lm2#L37358)

  Deprecated. Use ma_engine_get_time_in_pcm_frames(). Will be removed in version 0.12.

  **Call shape [`ma_engine_get_time`](../../docs/core_catalog/bindings/audio.lm2#L37358):**

  ```lm2
  audio\miniaudio\ma_engine_get_time(input_pEngine)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11374) · [miniaudio.h:11374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11374)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cf9f0245cbacb3c3).

- [`audio\ma_engine_get_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L37363)

  **Call shape [`ma_engine_get_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L37363):**

  ```lm2
  audio\miniaudio\ma_engine_get_time_in_milliseconds(input_pEngine)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11371)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_204cd355d69bd3bc).

- [`audio\ma_engine_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L37368)

  **Call shape [`ma_engine_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L37368):**

  ```lm2
  audio\miniaudio\ma_engine_get_time_in_pcm_frames(input_pEngine)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11370)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b7944904f0eb46f0).

- [`audio\ma_engine_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L47565)

  **Call shape [`ma_engine_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L47565):**

  ```lm2
  audio\miniaudio\ma_engine_get_volume(input_pEngine)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11382)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5bf06335f5fd0c4f).

- [`audio\ma_engine_init`](../../docs/core_catalog/bindings/audio.lm2#L39164)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Аудиофайл пользователя и аудиоустройство воспроизведения.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_engine_init`](../../docs/core_catalog/bindings/audio.lm2#L39164):**

  ```lm2
  audio\miniaudio\ma_engine_init(input_pConfig input_pEngine)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11360) · [engine_hello_world.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/engine_hello_world.c#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6de7f70cafaee2e5).

- [`audio\ma_engine_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43062)

  **Call shape [`ma_engine_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43062):**

  ```lm2
  audio\miniaudio\ma_engine_node_config_init(input_pEngine input_type input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11177)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_01ec5d9cc6a46e8a).

- [`audio\ma_engine_node_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39176)

  **Call shape [`ma_engine_node_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39176):**

  ```lm2
  audio\miniaudio\ma_engine_node_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11216)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9a7e602ceb4592d9).

- [`audio\ma_engine_node_init`](../../docs/core_catalog/bindings/audio.lm2#L39204)

  **Call shape [`ma_engine_node_init`](../../docs/core_catalog/bindings/audio.lm2#L39204):**

  ```lm2
  audio\miniaudio\ma_engine_node_init(input_pConfig input_pAllocationCallbacks input_pEngineNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11218)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_25de12b35e642c68).

- [`audio\ma_engine_node_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39190)

  **Call shape [`ma_engine_node_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39190):**

  ```lm2
  audio\miniaudio\ma_engine_node_init_preallocated(input_pConfig input_pHeap input_pEngineNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11217)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a0b07604bf4ec396).

- [`audio\ma_engine_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43210)

  **Call shape [`ma_engine_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43210):**

  ```lm2
  audio\miniaudio\ma_engine_node_uninit(input_pEngineNode input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11219)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_42ef92a0676187fa).

- [`audio\ma_engine_play_sound`](../../docs/core_catalog/bindings/audio.lm2#L42982)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Аудиофайл пользователя и аудиоустройство воспроизведения.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_engine_play_sound`](../../docs/core_catalog/bindings/audio.lm2#L42982):**

  ```lm2
  audio\miniaudio\ma_engine_play_sound(input_pEngine input_pFilePath input_pGroup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11403) · [miniaudio.h:11403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11403)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_919a857add33e6e8).

- [`audio\ma_engine_play_sound_ex`](../../docs/core_catalog/bindings/audio.lm2#L42967)

  **Call shape [`ma_engine_play_sound_ex`](../../docs/core_catalog/bindings/audio.lm2#L42967):**

  ```lm2
  audio\miniaudio\ma_engine_play_sound_ex(input_pEngine input_pFilePath input_pNode input_nodeInputBusIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11402)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9d3beee4737b0b77).

- [`audio\ma_engine_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43226)

  **Call shape [`ma_engine_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43226):**

  ```lm2
  audio\miniaudio\ma_engine_read_pcm_frames(input_pEngine input_pFramesOut input_frameCount input_pFramesRead)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11362)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_53cdbb444a50cefb).

- [`audio\ma_engine_set_gain_db`](../../docs/core_catalog/bindings/audio.lm2#L43188)

  **Call shape [`ma_engine_set_gain_db`](../../docs/core_catalog/bindings/audio.lm2#L43188):**

  ```lm2
  audio\miniaudio\ma_engine_set_gain_db(input_pEngine input_gainDB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11383)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eae2c05d26e79ff2).

- [`audio\ma_engine_set_time`](../../docs/core_catalog/bindings/audio.lm2#L43164)

  Deprecated. Use ma_engine_set_time_in_pcm_frames(). Will be removed in version 0.12.

  **Call shape [`ma_engine_set_time`](../../docs/core_catalog/bindings/audio.lm2#L43164):**

  ```lm2
  audio\miniaudio\ma_engine_set_time(input_pEngine input_globalTime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11375) · [miniaudio.h:11375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11375)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a03bdb621a14d71d).

- [`audio\ma_engine_set_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L43170)

  **Call shape [`ma_engine_set_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L43170):**

  ```lm2
  audio\miniaudio\ma_engine_set_time_in_milliseconds(input_pEngine input_globalTime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11373)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7ba0d6dfa296d605).

- [`audio\ma_engine_set_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43176)

  **Call shape [`ma_engine_set_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43176):**

  ```lm2
  audio\miniaudio\ma_engine_set_time_in_pcm_frames(input_pEngine input_globalTime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11372)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_edc30f7f5cf26c80).

- [`audio\ma_engine_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L43199)

  **Call shape [`ma_engine_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L43199):**

  ```lm2
  audio\miniaudio\ma_engine_set_volume(input_pEngine input_volume)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11381)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fb54a38901680d58).

- [`audio\ma_engine_start`](../../docs/core_catalog/bindings/audio.lm2#L47526)

  **Call shape [`ma_engine_start`](../../docs/core_catalog/bindings/audio.lm2#L47526):**

  ```lm2
  audio\miniaudio\ma_engine_start(input_pEngine)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11379)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c5a06c30e9fa237b).

- [`audio\ma_engine_stop`](../../docs/core_catalog/bindings/audio.lm2#L47531)

  **Call shape [`ma_engine_stop`](../../docs/core_catalog/bindings/audio.lm2#L47531):**

  ```lm2
  audio\miniaudio\ma_engine_stop(input_pEngine)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11380)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b553552c33f56b5c).

- [`audio\ma_engine_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47618)

  **Upstream usage excerpt:**

  ```c
      ma_engine_play_sound(&engine, argv[1], NULL);

      printf("Press Enter to quit...");
      getchar();

      ma_engine_uninit(&engine);

      return 0;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Аудиофайл пользователя и аудиоустройство воспроизведения.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_engine_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47618):**

  ```lm2
  audio\miniaudio\ma_engine_uninit(input_pEngine)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:11361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11361) · [engine_hello_world.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/engine_hello_world.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_46422ae207f8687c).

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

- [`audio\ma_fader_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40768)

  **Call shape [`ma_fader_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40768):**

  ```lm2
  audio\miniaudio\ma_fader_config_init(input_format input_channels input_sampleRate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5118)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ee12363e797ff2ad).

- [`audio\ma_fader_get_current_volume`](../../docs/core_catalog/bindings/audio.lm2#L37378)

  **Call shape [`ma_fader_get_current_volume`](../../docs/core_catalog/bindings/audio.lm2#L37378):**

  ```lm2
  audio\miniaudio\ma_fader_get_current_volume(input_pFader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5134)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1430f79dda70e46b).

- [`audio\ma_fader_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L39231)

  **Call shape [`ma_fader_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L39231):**

  ```lm2
  audio\miniaudio\ma_fader_get_data_format(input_pFader input_pFormat input_pChannels input_pSampleRate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5131)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2e85c27985fc128f).

- [`audio\ma_fader_init`](../../docs/core_catalog/bindings/audio.lm2#L39216)

  **Call shape [`ma_fader_init`](../../docs/core_catalog/bindings/audio.lm2#L39216):**

  ```lm2
  audio\miniaudio\ma_fader_init(input_pConfig input_pFader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5129)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0db1b849762f55ba).

- [`audio\ma_fader_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43292)

  **Call shape [`ma_fader_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43292):**

  ```lm2
  audio\miniaudio\ma_fader_process_pcm_frames(input_pFader input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5130)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8f06fdf10677f8c3).

- [`audio\ma_fader_set_fade`](../../docs/core_catalog/bindings/audio.lm2#L43259)

  **Call shape [`ma_fader_set_fade`](../../docs/core_catalog/bindings/audio.lm2#L43259):**

  ```lm2
  audio\miniaudio\ma_fader_set_fade(input_pFader input_volumeBeg input_volumeEnd input_lengthInFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5132)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9ae25c16ecda077e).

- [`audio\ma_fader_set_fade_ex`](../../docs/core_catalog/bindings/audio.lm2#L43276)

  **Call shape [`ma_fader_set_fade_ex`](../../docs/core_catalog/bindings/audio.lm2#L43276):**

  ```lm2
  audio\miniaudio\ma_fader_set_fade_ex(input_pFader input_volumeBeg input_volumeEnd input_lengthInFrames input_startOffsetInFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5133)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c8da51edf1ebc658).

- [`audio\ma_gainer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L38322)

  **Call shape [`ma_gainer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L38322):**

  ```lm2
  audio\miniaudio\ma_gainer_config_init(input_channels input_smoothTimeInFrames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5047)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b934b723ad87ad0f).

- [`audio\ma_gainer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39283)

  **Call shape [`ma_gainer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39283):**

  ```lm2
  audio\miniaudio\ma_gainer_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5063)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_25c954cad7f5b8d5).

- [`audio\ma_gainer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L39243)

  **Call shape [`ma_gainer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L39243):**

  ```lm2
  audio\miniaudio\ma_gainer_get_master_volume(input_pGainer input_pVolume)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5071)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f839fa768b175c7b).

- [`audio\ma_gainer_init`](../../docs/core_catalog/bindings/audio.lm2#L39257)

  **Call shape [`ma_gainer_init`](../../docs/core_catalog/bindings/audio.lm2#L39257):**

  ```lm2
  audio\miniaudio\ma_gainer_init(input_pConfig input_pAllocationCallbacks input_pGainer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5065)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6d8af87c04dd646c).

- [`audio\ma_gainer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39271)

  **Call shape [`ma_gainer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39271):**

  ```lm2
  audio\miniaudio\ma_gainer_init_preallocated(input_pConfig input_pHeap input_pGainer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5064)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_502518392d0cab90).

- [`audio\ma_gainer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43342)

  **Call shape [`ma_gainer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43342):**

  ```lm2
  audio\miniaudio\ma_gainer_process_pcm_frames(input_pGainer input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5067)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ed8b6fd03a292b12).

- [`audio\ma_gainer_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L43315)

  **Call shape [`ma_gainer_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L43315):**

  ```lm2
  audio\miniaudio\ma_gainer_set_gain(input_pGainer input_newGain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5068)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0aa2dac42d18a64c).

- [`audio\ma_gainer_set_gains`](../../docs/core_catalog/bindings/audio.lm2#L43354)

  **Call shape [`ma_gainer_set_gains`](../../docs/core_catalog/bindings/audio.lm2#L43354):**

  ```lm2
  audio\miniaudio\ma_gainer_set_gains(input_pGainer input_pNewGains)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5069)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e0699f91bf7b94a6).

- [`audio\ma_gainer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L43326)

  **Call shape [`ma_gainer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L43326):**

  ```lm2
  audio\miniaudio\ma_gainer_set_master_volume(input_pGainer input_volume)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5070)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b24202a671bd12f3).

- [`audio\ma_gainer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43303)

  **Call shape [`ma_gainer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43303):**

  ```lm2
  audio\miniaudio\ma_gainer_uninit(input_pGainer input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:5066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5066)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eba3c3c23be9a703).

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

- [`audio\ma_node_attach_output_bus`](../../docs/core_catalog/bindings/audio.lm2#L44008)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Системное аудиоустройство; аргументы согласно программе.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_node_attach_output_bus`](../../docs/core_catalog/bindings/audio.lm2#L44008):**

  ```lm2
  audio\miniaudio\ma_node_attach_output_bus(input_pNode input_outputBusIndex input_pOtherNode input_otherNodeInputBusIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10818) · [node_graph.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c95c0a2f9db14e1b).

- [`audio\ma_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47220)

  **Call shape [`ma_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47220):**

  ```lm2
  audio\miniaudio\ma_node_config_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [miniaudio.h:10735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10735)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6f357d5926ab338c).

- [`audio\ma_node_detach_all_output_buses`](../../docs/core_catalog/bindings/audio.lm2#L47787)

  **Call shape [`ma_node_detach_all_output_buses`](../../docs/core_catalog/bindings/audio.lm2#L47787):**

  ```lm2
  audio\miniaudio\ma_node_detach_all_output_buses(input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10820)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3ac06cd618d0b33f).

- [`audio\ma_node_detach_output_bus`](../../docs/core_catalog/bindings/audio.lm2#L43978)

  **Call shape [`ma_node_detach_output_bus`](../../docs/core_catalog/bindings/audio.lm2#L43978):**

  ```lm2
  audio\miniaudio\ma_node_detach_output_bus(input_pNode input_outputBusIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10819)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a71dedfe18716cef).

- [`audio\ma_node_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L44189)

  **Call shape [`ma_node_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L44189):**

  ```lm2
  audio\miniaudio\ma_node_get_heap_size(input_pNodeGraph input_pConfig input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10809)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e2babac4e240f685).

- [`audio\ma_node_get_input_bus_count`](../../docs/core_catalog/bindings/audio.lm2#L37492)

  **Call shape [`ma_node_get_input_bus_count`](../../docs/core_catalog/bindings/audio.lm2#L37492):**

  ```lm2
  audio\miniaudio\ma_node_get_input_bus_count(input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10814)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3f436d8149f193f4).

- [`audio\ma_node_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L39878)

  **Call shape [`ma_node_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L39878):**

  ```lm2
  audio\miniaudio\ma_node_get_input_channels(input_pNode input_inputBusIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10816)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d8745a146d393f0c).

- [`audio\ma_node_get_node_graph`](../../docs/core_catalog/bindings/audio.lm2#L37515)

  **Call shape [`ma_node_get_node_graph`](../../docs/core_catalog/bindings/audio.lm2#L37515):**

  ```lm2
  audio\miniaudio\ma_node_get_node_graph(input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10813)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5d8d03719b7f8016).

- [`audio\ma_node_get_output_bus_count`](../../docs/core_catalog/bindings/audio.lm2#L37497)

  **Call shape [`ma_node_get_output_bus_count`](../../docs/core_catalog/bindings/audio.lm2#L37497):**

  ```lm2
  audio\miniaudio\ma_node_get_output_bus_count(input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10815)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_363b70dc619c1132).

- [`audio\ma_node_get_output_bus_volume`](../../docs/core_catalog/bindings/audio.lm2#L39900)

  **Call shape [`ma_node_get_output_bus_volume`](../../docs/core_catalog/bindings/audio.lm2#L39900):**

  ```lm2
  audio\miniaudio\ma_node_get_output_bus_volume(input_pNode input_outputBusIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10822)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2bd8a2fffe8c7354).

- [`audio\ma_node_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L39889)

  **Call shape [`ma_node_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L39889):**

  ```lm2
  audio\miniaudio\ma_node_get_output_channels(input_pNode input_outputBusIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10817)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5b4b55a02ef04297).

- [`audio\ma_node_get_state`](../../docs/core_catalog/bindings/audio.lm2#L37483)

  **Call shape [`ma_node_get_state`](../../docs/core_catalog/bindings/audio.lm2#L37483):**

  ```lm2
  audio\miniaudio\ma_node_get_state(input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10824)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5b2078ee6e18c986).

- [`audio\ma_node_get_state_by_time`](../../docs/core_catalog/bindings/audio.lm2#L39912)

  **Call shape [`ma_node_get_state_by_time`](../../docs/core_catalog/bindings/audio.lm2#L39912):**

  ```lm2
  audio\miniaudio\ma_node_get_state_by_time(input_pNode input_globalTime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10827)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0a76bc1ba227b892).

- [`audio\ma_node_get_state_by_time_range`](../../docs/core_catalog/bindings/audio.lm2#L39926)

  **Call shape [`ma_node_get_state_by_time_range`](../../docs/core_catalog/bindings/audio.lm2#L39926):**

  ```lm2
  audio\miniaudio\ma_node_get_state_by_time_range(input_pNode input_globalTimeBeg input_globalTimeEnd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10828)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_e9151160fe5b64ce).

- [`audio\ma_node_get_state_time`](../../docs/core_catalog/bindings/audio.lm2#L39866)

  **Call shape [`ma_node_get_state_time`](../../docs/core_catalog/bindings/audio.lm2#L39866):**

  ```lm2
  audio\miniaudio\ma_node_get_state_time(input_pNode input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10826)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_866a76334ad74f61).

- [`audio\ma_node_get_time`](../../docs/core_catalog/bindings/audio.lm2#L37506)

  **Call shape [`ma_node_get_time`](../../docs/core_catalog/bindings/audio.lm2#L37506):**

  ```lm2
  audio\miniaudio\ma_node_get_time(input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10829)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fb7090328d100f10).

- [`audio\ma_node_graph_config_init`](../../docs/core_catalog/bindings/audio.lm2#L38331)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Системное аудиоустройство; аргументы согласно программе.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_node_graph_config_init`](../../docs/core_catalog/bindings/audio.lm2#L38331):**

  ```lm2
  audio\miniaudio\ma_node_graph_config_init(input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10840) · [node_graph.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f408c22376022b49).

- [`audio\ma_node_graph_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L37525)

  **Call shape [`ma_node_graph_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L37525):**

  ```lm2
  audio\miniaudio\ma_node_graph_get_channels(input_pNodeGraph)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10863)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6270d641d818aa29).

- [`audio\ma_node_graph_get_endpoint`](../../docs/core_catalog/bindings/audio.lm2#L47797)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Системное аудиоустройство; аргументы согласно программе.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_node_graph_get_endpoint`](../../docs/core_catalog/bindings/audio.lm2#L47797):**

  ```lm2
  audio\miniaudio\ma_node_graph_get_endpoint(input_pNodeGraph)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10861) · [node_graph.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4cd34eb24a669938).

- [`audio\ma_node_graph_get_processing_size_in_frames`](../../docs/core_catalog/bindings/audio.lm2#L37530)

  **Call shape [`ma_node_graph_get_processing_size_in_frames`](../../docs/core_catalog/bindings/audio.lm2#L37530):**

  ```lm2
  audio\miniaudio\ma_node_graph_get_processing_size_in_frames(input_pNodeGraph)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10866)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8fd851221de879b4).

- [`audio\ma_node_graph_get_time`](../../docs/core_catalog/bindings/audio.lm2#L37539)

  **Call shape [`ma_node_graph_get_time`](../../docs/core_catalog/bindings/audio.lm2#L37539):**

  ```lm2
  audio\miniaudio\ma_node_graph_get_time(input_pNodeGraph)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10864)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f1417526079c1862).

- [`audio\ma_node_graph_init`](../../docs/core_catalog/bindings/audio.lm2#L39940)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Системное аудиоустройство; аргументы согласно программе.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_node_graph_init`](../../docs/core_catalog/bindings/audio.lm2#L39940):**

  ```lm2
  audio\miniaudio\ma_node_graph_init(input_pConfig input_pAllocationCallbacks input_pNodeGraph)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10859) · [node_graph.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b36aeb7c90e2f926).

- [`audio\ma_node_graph_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44281)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Системное аудиоустройство; аргументы согласно программе.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_node_graph_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44281):**

  ```lm2
  audio\miniaudio\ma_node_graph_read_pcm_frames(input_pNodeGraph input_pFramesOut input_frameCount input_pFramesRead)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10862) · [node_graph.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_1f80946359537442).

- [`audio\ma_node_graph_set_time`](../../docs/core_catalog/bindings/audio.lm2#L44265)

  **Call shape [`ma_node_graph_set_time`](../../docs/core_catalog/bindings/audio.lm2#L44265):**

  ```lm2
  audio\miniaudio\ma_node_graph_set_time(input_pNodeGraph input_globalTime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10865)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d9e990423c61539a).

- [`audio\ma_node_graph_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44031)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Системное аудиоустройство; аргументы согласно программе.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_node_graph_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44031):**

  ```lm2
  audio\miniaudio\ma_node_graph_uninit(input_pNodeGraph input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10860) · [node_graph.c:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_3273860907c25166).

- [`audio\ma_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44205)

  **Call shape [`ma_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44205):**

  ```lm2
  audio\miniaudio\ma_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10811)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2a95ad48febfccea).

- [`audio\ma_node_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L44175)

  **Call shape [`ma_node_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L44175):**

  ```lm2
  audio\miniaudio\ma_node_init_preallocated(input_pNodeGraph input_pConfig input_pHeap input_pNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10810)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6817930cdbac5535).

- [`audio\ma_node_set_output_bus_volume`](../../docs/core_catalog/bindings/audio.lm2#L43992)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Системное аудиоустройство; аргументы согласно программе.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_node_set_output_bus_volume`](../../docs/core_catalog/bindings/audio.lm2#L43992):**

  ```lm2
  audio\miniaudio\ma_node_set_output_bus_volume(input_pNode input_outputBusIndex input_volume)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10821) · [node_graph.c:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2179fd0711d30020).

- [`audio\ma_node_set_state`](../../docs/core_catalog/bindings/audio.lm2#L43952)

  **Call shape [`ma_node_set_state`](../../docs/core_catalog/bindings/audio.lm2#L43952):**

  ```lm2
  audio\miniaudio\ma_node_set_state(input_pNode input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10823)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_67f9d7db42facdaf).

- [`audio\ma_node_set_state_time`](../../docs/core_catalog/bindings/audio.lm2#L43966)

  **Call shape [`ma_node_set_state_time`](../../docs/core_catalog/bindings/audio.lm2#L43966):**

  ```lm2
  audio\miniaudio\ma_node_set_state_time(input_pNode input_state input_globalTime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10825)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_24e7152a21f387b9).

- [`audio\ma_node_set_time`](../../docs/core_catalog/bindings/audio.lm2#L44020)

  **Call shape [`ma_node_set_time`](../../docs/core_catalog/bindings/audio.lm2#L44020):**

  ```lm2
  audio\miniaudio\ma_node_set_time(input_pNode input_localTime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10830)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_14b48ac2e6e1ecbb).

- [`audio\ma_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43940)

  **Call shape [`ma_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43940):**

  ```lm2
  audio\miniaudio\ma_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10812)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_312025ca1d768c34).

- [`audio\ma_splitter_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L38340)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Системное аудиоустройство; аргументы согласно программе.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_splitter_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L38340):**

  ```lm2
  audio\miniaudio\ma_splitter_node_config_init(input_channels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10900) · [node_graph.c:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_40a46d3c5f3b79c0).

- [`audio\ma_splitter_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44253)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Системное аудиоустройство; аргументы согласно программе.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_splitter_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44253):**

  ```lm2
  audio\miniaudio\ma_splitter_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pSplitterNode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10908) · [node_graph.c:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b04e5793a90f5ee6).

- [`audio\ma_splitter_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46509)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Системное аудиоустройство; аргументы согласно программе.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  **Call shape [`ma_splitter_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46509):**

  ```lm2
  audio\miniaudio\ma_splitter_node_uninit(input_pSplitterNode input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [miniaudio.h:10909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10909) · [node_graph.c:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_98ccbda2c3e50a4c).

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
