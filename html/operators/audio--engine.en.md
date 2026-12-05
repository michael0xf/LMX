# Audio engine and processing graph

Audio engine and processing graph — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

An audio engine combines sources, a processing graph and output. Nodes connect through output and input buses; reading the output node pulls processing through the graph. Engine and node settings are supplied through their configurations.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L1028) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L48473) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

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

- [`audio\cs_update`](../../docs/core_catalog/bindings/audio.lm2#L69826) — Call this function once per game-tick.
- [`audio\ma_engine_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70242)
- [`audio\ma_engine_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L70244)
- [`audio\ma_engine_get_device`](../../docs/core_catalog/bindings/audio.lm2#L70245)
- [`audio\ma_engine_get_endpoint`](../../docs/core_catalog/bindings/audio.lm2#L70246)
- [`audio\ma_engine_get_gain_db`](../../docs/core_catalog/bindings/audio.lm2#L70247)
- [`audio\ma_engine_get_log`](../../docs/core_catalog/bindings/audio.lm2#L70249)
- [`audio\ma_engine_get_node_graph`](../../docs/core_catalog/bindings/audio.lm2#L70250)
- [`audio\ma_engine_get_resource_manager`](../../docs/core_catalog/bindings/audio.lm2#L70251)
- [`audio\ma_engine_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L70252)
- [`audio\ma_engine_get_time`](../../docs/core_catalog/bindings/audio.lm2#L70253)
- [`audio\ma_engine_get_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70254)
- [`audio\ma_engine_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70255)
- [`audio\ma_engine_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L70256)
- [`audio\ma_engine_init`](../../docs/core_catalog/bindings/audio.lm2#L70257)
- [`audio\ma_engine_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70270)
- [`audio\ma_engine_node_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70271)
- [`audio\ma_engine_node_init`](../../docs/core_catalog/bindings/audio.lm2#L70272)
- [`audio\ma_engine_node_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70273)
- [`audio\ma_engine_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70274)
- [`audio\ma_engine_play_sound`](../../docs/core_catalog/bindings/audio.lm2#L70275)
- [`audio\ma_engine_play_sound_ex`](../../docs/core_catalog/bindings/audio.lm2#L70276)
- [`audio\ma_engine_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70277)
- [`audio\ma_engine_set_gain_db`](../../docs/core_catalog/bindings/audio.lm2#L70278)
- [`audio\ma_engine_set_time`](../../docs/core_catalog/bindings/audio.lm2#L70279)
- [`audio\ma_engine_set_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70280)
- [`audio\ma_engine_set_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70281)
- [`audio\ma_engine_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L70282)
- [`audio\ma_engine_start`](../../docs/core_catalog/bindings/audio.lm2#L70283)
- [`audio\ma_engine_stop`](../../docs/core_catalog/bindings/audio.lm2#L70284)
- [`audio\ma_engine_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70285)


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

- [`audio\ma_fader_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70290)
- [`audio\ma_fader_get_current_volume`](../../docs/core_catalog/bindings/audio.lm2#L70291)
- [`audio\ma_fader_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L70292)
- [`audio\ma_fader_init`](../../docs/core_catalog/bindings/audio.lm2#L70293)
- [`audio\ma_fader_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70294)
- [`audio\ma_fader_set_fade`](../../docs/core_catalog/bindings/audio.lm2#L70295)
- [`audio\ma_fader_set_fade_ex`](../../docs/core_catalog/bindings/audio.lm2#L70296)
- [`audio\ma_gainer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70303)
- [`audio\ma_gainer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70304)
- [`audio\ma_gainer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L70305)
- [`audio\ma_gainer_init`](../../docs/core_catalog/bindings/audio.lm2#L70306)
- [`audio\ma_gainer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70307)
- [`audio\ma_gainer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70308)
- [`audio\ma_gainer_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L70309)
- [`audio\ma_gainer_set_gains`](../../docs/core_catalog/bindings/audio.lm2#L70310)
- [`audio\ma_gainer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L70311)
- [`audio\ma_gainer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70312)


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

- [`audio\ma_node_attach_output_bus`](../../docs/core_catalog/bindings/audio.lm2#L70442)
- [`audio\ma_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70443)
- [`audio\ma_node_detach_all_output_buses`](../../docs/core_catalog/bindings/audio.lm2#L70444)
- [`audio\ma_node_detach_output_bus`](../../docs/core_catalog/bindings/audio.lm2#L70445)
- [`audio\ma_node_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70446)
- [`audio\ma_node_get_input_bus_count`](../../docs/core_catalog/bindings/audio.lm2#L70447)
- [`audio\ma_node_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L70448)
- [`audio\ma_node_get_node_graph`](../../docs/core_catalog/bindings/audio.lm2#L70449)
- [`audio\ma_node_get_output_bus_count`](../../docs/core_catalog/bindings/audio.lm2#L70450)
- [`audio\ma_node_get_output_bus_volume`](../../docs/core_catalog/bindings/audio.lm2#L70451)
- [`audio\ma_node_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L70452)
- [`audio\ma_node_get_state`](../../docs/core_catalog/bindings/audio.lm2#L70453)
- [`audio\ma_node_get_state_by_time`](../../docs/core_catalog/bindings/audio.lm2#L70454)
- [`audio\ma_node_get_state_by_time_range`](../../docs/core_catalog/bindings/audio.lm2#L70455)
- [`audio\ma_node_get_state_time`](../../docs/core_catalog/bindings/audio.lm2#L70456)
- [`audio\ma_node_get_time`](../../docs/core_catalog/bindings/audio.lm2#L70457)
- [`audio\ma_node_graph_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70458)
- [`audio\ma_node_graph_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L70459)
- [`audio\ma_node_graph_get_endpoint`](../../docs/core_catalog/bindings/audio.lm2#L70460)
- [`audio\ma_node_graph_get_processing_size_in_frames`](../../docs/core_catalog/bindings/audio.lm2#L70461)
- [`audio\ma_node_graph_get_time`](../../docs/core_catalog/bindings/audio.lm2#L70462)
- [`audio\ma_node_graph_init`](../../docs/core_catalog/bindings/audio.lm2#L70463)
- [`audio\ma_node_graph_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70464)
- [`audio\ma_node_graph_set_time`](../../docs/core_catalog/bindings/audio.lm2#L70465)
- [`audio\ma_node_graph_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70466)
- [`audio\ma_node_init`](../../docs/core_catalog/bindings/audio.lm2#L70467)
- [`audio\ma_node_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70468)
- [`audio\ma_node_set_output_bus_volume`](../../docs/core_catalog/bindings/audio.lm2#L70469)
- [`audio\ma_node_set_state`](../../docs/core_catalog/bindings/audio.lm2#L70470)
- [`audio\ma_node_set_state_time`](../../docs/core_catalog/bindings/audio.lm2#L70471)
- [`audio\ma_node_set_time`](../../docs/core_catalog/bindings/audio.lm2#L70472)
- [`audio\ma_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70473)
- [`audio\ma_splitter_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70891)
- [`audio\ma_splitter_node_init`](../../docs/core_catalog/bindings/audio.lm2#L70892)
- [`audio\ma_splitter_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70893)


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
