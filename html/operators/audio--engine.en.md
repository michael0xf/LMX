# Audio engine and processing graph

Audio engine and processing graph — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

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

- `audio\cs_update` — Call this function once per game-tick.
- `audio\ma_engine_config_init`
- `audio\ma_engine_get_channels`
- `audio\ma_engine_get_device`
- `audio\ma_engine_get_endpoint`
- `audio\ma_engine_get_gain_db`
- `audio\ma_engine_get_log`
- `audio\ma_engine_get_node_graph`
- `audio\ma_engine_get_resource_manager`
- `audio\ma_engine_get_sample_rate`
- `audio\ma_engine_get_time`
- `audio\ma_engine_get_time_in_milliseconds`
- `audio\ma_engine_get_time_in_pcm_frames`
- `audio\ma_engine_get_volume`
- `audio\ma_engine_init`
- `audio\ma_engine_node_config_init`
- `audio\ma_engine_node_get_heap_size`
- `audio\ma_engine_node_init`
- `audio\ma_engine_node_init_preallocated`
- `audio\ma_engine_node_uninit`
- `audio\ma_engine_play_sound`
- `audio\ma_engine_play_sound_ex`
- `audio\ma_engine_read_pcm_frames`
- `audio\ma_engine_set_gain_db`
- `audio\ma_engine_set_time`
- `audio\ma_engine_set_time_in_milliseconds`
- `audio\ma_engine_set_time_in_pcm_frames`
- `audio\ma_engine_set_volume`
- `audio\ma_engine_start`
- `audio\ma_engine_stop`
- `audio\ma_engine_uninit`


<a id="family-audio-gain"></a>
### Gain and panning

- `audio\ma_fader_config_init`
- `audio\ma_fader_get_current_volume`
- `audio\ma_fader_get_data_format`
- `audio\ma_fader_init`
- `audio\ma_fader_process_pcm_frames`
- `audio\ma_fader_set_fade`
- `audio\ma_fader_set_fade_ex`
- `audio\ma_gainer_config_init`
- `audio\ma_gainer_get_heap_size`
- `audio\ma_gainer_get_master_volume`
- `audio\ma_gainer_init`
- `audio\ma_gainer_init_preallocated`
- `audio\ma_gainer_process_pcm_frames`
- `audio\ma_gainer_set_gain`
- `audio\ma_gainer_set_gains`
- `audio\ma_gainer_set_master_volume`
- `audio\ma_gainer_uninit`


<a id="family-audio-graph"></a>
### Processing graph and nodes

- `audio\ma_node_attach_output_bus`
- `audio\ma_node_config_init`
- `audio\ma_node_detach_all_output_buses`
- `audio\ma_node_detach_output_bus`
- `audio\ma_node_get_heap_size`
- `audio\ma_node_get_input_bus_count`
- `audio\ma_node_get_input_channels`
- `audio\ma_node_get_node_graph`
- `audio\ma_node_get_output_bus_count`
- `audio\ma_node_get_output_bus_volume`
- `audio\ma_node_get_output_channels`
- `audio\ma_node_get_state`
- `audio\ma_node_get_state_by_time`
- `audio\ma_node_get_state_by_time_range`
- `audio\ma_node_get_state_time`
- `audio\ma_node_get_time`
- `audio\ma_node_graph_config_init`
- `audio\ma_node_graph_get_channels`
- `audio\ma_node_graph_get_endpoint`
- `audio\ma_node_graph_get_processing_size_in_frames`
- `audio\ma_node_graph_get_time`
- `audio\ma_node_graph_init`
- `audio\ma_node_graph_read_pcm_frames`
- `audio\ma_node_graph_set_time`
- `audio\ma_node_graph_uninit`
- `audio\ma_node_init`
- `audio\ma_node_init_preallocated`
- `audio\ma_node_set_output_bus_volume`
- `audio\ma_node_set_state`
- `audio\ma_node_set_state_time`
- `audio\ma_node_set_time`
- `audio\ma_node_uninit`
- `audio\ma_splitter_node_config_init`
- `audio\ma_splitter_node_init`
- `audio\ma_splitter_node_uninit`


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
