# Audio engine and processing graph

Audio engine and processing graph — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

An audio engine combines sources, a processing graph and output. Nodes connect through output and input buses; reading the output node pulls processing through the graph. Engine and node settings are supplied through their configurations.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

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

- [`audio\cs_update`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L1144) — Call this function once per game-tick.
- [`audio\ma_engine_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12007)
- [`audio\ma_engine_get_channels`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12033)
- [`audio\ma_engine_get_device`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12045)
- [`audio\ma_engine_get_endpoint`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12057)
- [`audio\ma_engine_get_gain_db`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12069)
- [`audio\ma_engine_get_log`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12093)
- [`audio\ma_engine_get_node_graph`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12105)
- [`audio\ma_engine_get_resource_manager`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12117)
- [`audio\ma_engine_get_sample_rate`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12129)
- [`audio\ma_engine_get_time`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12141)
- [`audio\ma_engine_get_time_in_milliseconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12153)
- [`audio\ma_engine_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12165)
- [`audio\ma_engine_get_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12177)
- [`audio\ma_engine_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12189)
- [`audio\ma_engine_node_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12377)
- [`audio\ma_engine_node_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12391)
- [`audio\ma_engine_node_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12404)
- [`audio\ma_engine_node_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12418)
- [`audio\ma_engine_node_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12432)
- [`audio\ma_engine_play_sound`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12445)
- [`audio\ma_engine_play_sound_ex`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12459)
- [`audio\ma_engine_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12474)
- [`audio\ma_engine_set_gain_db`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12489)
- [`audio\ma_engine_set_time`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12502)
- [`audio\ma_engine_set_time_in_milliseconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12515)
- [`audio\ma_engine_set_time_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12528)
- [`audio\ma_engine_set_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12541)
- [`audio\ma_engine_start`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12554)
- [`audio\ma_engine_stop`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12566)
- [`audio\ma_engine_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12578)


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

- [`audio\ma_fader_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12638)
- [`audio\ma_fader_get_current_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12652)
- [`audio\ma_fader_get_data_format`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12664)
- [`audio\ma_fader_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12679)
- [`audio\ma_fader_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12692)
- [`audio\ma_fader_set_fade`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12707)
- [`audio\ma_fader_set_fade_ex`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12722)
- [`audio\ma_gainer_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12811)
- [`audio\ma_gainer_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12824)
- [`audio\ma_gainer_get_master_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12837)
- [`audio\ma_gainer_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12850)
- [`audio\ma_gainer_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12864)
- [`audio\ma_gainer_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12878)
- [`audio\ma_gainer_set_gain`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12893)
- [`audio\ma_gainer_set_gains`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12906)
- [`audio\ma_gainer_set_master_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12919)
- [`audio\ma_gainer_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12932)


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

- [`audio\ma_node_attach_output_bus`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14693)
- [`audio\ma_node_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14708)
- [`audio\ma_node_detach_all_output_buses`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14719)
- [`audio\ma_node_detach_output_bus`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14731)
- [`audio\ma_node_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14744)
- [`audio\ma_node_get_input_bus_count`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14758)
- [`audio\ma_node_get_input_channels`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14770)
- [`audio\ma_node_get_node_graph`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14783)
- [`audio\ma_node_get_output_bus_count`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14795)
- [`audio\ma_node_get_output_bus_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14807)
- [`audio\ma_node_get_output_channels`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14820)
- [`audio\ma_node_get_state`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14833)
- [`audio\ma_node_get_state_by_time`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14845)
- [`audio\ma_node_get_state_by_time_range`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14858)
- [`audio\ma_node_get_state_time`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14872)
- [`audio\ma_node_get_time`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14885)
- [`audio\ma_node_graph_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14897)
- [`audio\ma_node_graph_get_channels`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14909)
- [`audio\ma_node_graph_get_endpoint`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14921)
- [`audio\ma_node_graph_get_processing_size_in_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14933)
- [`audio\ma_node_graph_get_time`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14945)
- [`audio\ma_node_graph_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14957)
- [`audio\ma_node_graph_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14971)
- [`audio\ma_node_graph_set_time`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14986)
- [`audio\ma_node_graph_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14999)
- [`audio\ma_node_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15012)
- [`audio\ma_node_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15027)
- [`audio\ma_node_set_output_bus_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15042)
- [`audio\ma_node_set_state`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15056)
- [`audio\ma_node_set_state_time`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15069)
- [`audio\ma_node_set_time`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15083)
- [`audio\ma_node_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15096)
- [`audio\ma_splitter_node_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20667)
- [`audio\ma_splitter_node_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20679)
- [`audio\ma_splitter_node_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20694)


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
