# Audio engine and processing graph

Audio engine and processing graph — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

An audio engine combines sources, a processing graph and output. Nodes connect through output and input buses; reading the output node pulls processing through the graph. Engine and node settings are supplied through their configurations.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L923) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L43170) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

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

- [`audio\cs_update`](../../docs/core_catalog/bindings/audio.lm2#L961) — Call this function once per game-tick.
- [`audio\ma_engine_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47330)
- [`audio\ma_engine_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L49357)
- [`audio\ma_engine_get_device`](../../docs/core_catalog/bindings/audio.lm2#L49362)
- [`audio\ma_engine_get_endpoint`](../../docs/core_catalog/bindings/audio.lm2#L49367)
- [`audio\ma_engine_get_gain_db`](../../docs/core_catalog/bindings/audio.lm2#L49372)
- [`audio\ma_engine_get_log`](../../docs/core_catalog/bindings/audio.lm2#L49382)
- [`audio\ma_engine_get_node_graph`](../../docs/core_catalog/bindings/audio.lm2#L49387)
- [`audio\ma_engine_get_resource_manager`](../../docs/core_catalog/bindings/audio.lm2#L49392)
- [`audio\ma_engine_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L49397)
- [`audio\ma_engine_get_time`](../../docs/core_catalog/bindings/audio.lm2#L49402)
- [`audio\ma_engine_get_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L49407)
- [`audio\ma_engine_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49412)
- [`audio\ma_engine_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L49417)
- [`audio\ma_engine_init`](../../docs/core_catalog/bindings/audio.lm2#L48204)
- [`audio\ma_engine_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L45838)
- [`audio\ma_engine_node_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48298)
- [`audio\ma_engine_node_init`](../../docs/core_catalog/bindings/audio.lm2#L47967)
- [`audio\ma_engine_node_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48458)
- [`audio\ma_engine_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49453)
- [`audio\ma_engine_play_sound`](../../docs/core_catalog/bindings/audio.lm2#L49489)
- [`audio\ma_engine_play_sound_ex`](../../docs/core_catalog/bindings/audio.lm2#L46240)
- [`audio\ma_engine_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46981)
- [`audio\ma_engine_set_gain_db`](../../docs/core_catalog/bindings/audio.lm2#L43882)
- [`audio\ma_engine_set_time`](../../docs/core_catalog/bindings/audio.lm2#L44786)
- [`audio\ma_engine_set_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L44791)
- [`audio\ma_engine_set_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44796)
- [`audio\ma_engine_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L43893)
- [`audio\ma_engine_start`](../../docs/core_catalog/bindings/audio.lm2#L49422)
- [`audio\ma_engine_stop`](../../docs/core_catalog/bindings/audio.lm2#L49427)
- [`audio\ma_engine_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49432)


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

- [`audio\ma_fader_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47577)
- [`audio\ma_fader_get_current_volume`](../../docs/core_catalog/bindings/audio.lm2#L49524)
- [`audio\ma_fader_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L49537)
- [`audio\ma_fader_init`](../../docs/core_catalog/bindings/audio.lm2#L48215)
- [`audio\ma_fader_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46253)
- [`audio\ma_fader_set_fade`](../../docs/core_catalog/bindings/audio.lm2#L44455)
- [`audio\ma_fader_set_fade_ex`](../../docs/core_catalog/bindings/audio.lm2#L44522)
- [`audio\ma_gainer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47475)
- [`audio\ma_gainer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48303)
- [`audio\ma_gainer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L49698)
- [`audio\ma_gainer_init`](../../docs/core_catalog/bindings/audio.lm2#L48006)
- [`audio\ma_gainer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48497)
- [`audio\ma_gainer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46294)
- [`audio\ma_gainer_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L43904)
- [`audio\ma_gainer_set_gains`](../../docs/core_catalog/bindings/audio.lm2#L49687)
- [`audio\ma_gainer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L43915)
- [`audio\ma_gainer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49676)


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

- [`audio\ma_node_attach_output_bus`](../../docs/core_catalog/bindings/audio.lm2#L45526)
- [`audio\ma_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47335)
- [`audio\ma_node_detach_all_output_buses`](../../docs/core_catalog/bindings/audio.lm2#L50106)
- [`audio\ma_node_detach_output_bus`](../../docs/core_catalog/bindings/audio.lm2#L44996)
- [`audio\ma_node_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L50271)
- [`audio\ma_node_get_input_bus_count`](../../docs/core_catalog/bindings/audio.lm2#L50111)
- [`audio\ma_node_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L44974)
- [`audio\ma_node_get_node_graph`](../../docs/core_catalog/bindings/audio.lm2#L50116)
- [`audio\ma_node_get_output_bus_count`](../../docs/core_catalog/bindings/audio.lm2#L50121)
- [`audio\ma_node_get_output_bus_volume`](../../docs/core_catalog/bindings/audio.lm2#L45001)
- [`audio\ma_node_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L45006)
- [`audio\ma_node_get_state`](../../docs/core_catalog/bindings/audio.lm2#L50126)
- [`audio\ma_node_get_state_by_time`](../../docs/core_catalog/bindings/audio.lm2#L44963)
- [`audio\ma_node_get_state_by_time_range`](../../docs/core_catalog/bindings/audio.lm2#L45850)
- [`audio\ma_node_get_state_time`](../../docs/core_catalog/bindings/audio.lm2#L45017)
- [`audio\ma_node_get_time`](../../docs/core_catalog/bindings/audio.lm2#L50131)
- [`audio\ma_node_graph_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47438)
- [`audio\ma_node_graph_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L50141)
- [`audio\ma_node_graph_get_endpoint`](../../docs/core_catalog/bindings/audio.lm2#L50146)
- [`audio\ma_node_graph_get_processing_size_in_frames`](../../docs/core_catalog/bindings/audio.lm2#L50151)
- [`audio\ma_node_graph_get_time`](../../docs/core_catalog/bindings/audio.lm2#L50156)
- [`audio\ma_node_graph_init`](../../docs/core_catalog/bindings/audio.lm2#L48086)
- [`audio\ma_node_graph_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46994)
- [`audio\ma_node_graph_set_time`](../../docs/core_catalog/bindings/audio.lm2#L44952)
- [`audio\ma_node_graph_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50167)
- [`audio\ma_node_init`](../../docs/core_catalog/bindings/audio.lm2#L50236)
- [`audio\ma_node_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L50284)
- [`audio\ma_node_set_output_bus_volume`](../../docs/core_catalog/bindings/audio.lm2#L45334)
- [`audio\ma_node_set_state`](../../docs/core_catalog/bindings/audio.lm2#L45022)
- [`audio\ma_node_set_state_time`](../../docs/core_catalog/bindings/audio.lm2#L45862)
- [`audio\ma_node_set_time`](../../docs/core_catalog/bindings/audio.lm2#L44985)
- [`audio\ma_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50325)
- [`audio\ma_splitter_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47443)
- [`audio\ma_splitter_node_init`](../../docs/core_catalog/bindings/audio.lm2#L50259)
- [`audio\ma_splitter_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51206)


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
