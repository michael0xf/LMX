# Spatial audio

Spatial audio — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

Spatial processing relates a source's position and direction to the listener. Attenuation, directionality and Doppler settings determine changes in gain and pitch; geometry must use a common coordinate system.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L1028) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L48473) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-spatial"></a>
## Spatial audio


<a id="family-audio-gain"></a>
### Gain and panning

**Arguments:** `pan_0_to_1` — Music pan: 0 is left, 1 is right, 0.5 is center.

- [`audio\cs_set_global_pan`](../../docs/core_catalog/bindings/audio.lm2#L69804)


<a id="family-audio-sound"></a>
### Sounds and sound groups

| Arguments | Meaning and use |
| --- | --- |
| `pSound`, `pGroup`, `sound` | Sound, group, engine or spatial-processing object; `listenerIndex` selects an engine listener. |
| `x`, `y`, `z` | Position, direction or velocity components in the application’s spatial coordinate system. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Inner/outer cone angles in radians and outer gain; the `p` variants receive these values. |
| `pan`, `pan_0_to_1`, `panMode` | miniaudio pan ranges from −1 to 1; cute_sound `pan_0_to_1` from 0 to 1. `panMode` selects the panning method. |

- [`audio\cs_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L69812)
- [`audio\cs_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L69820)
- [`audio\ma_sound_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L70694)
- [`audio\ma_sound_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L70695)
- [`audio\ma_sound_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L70701)
- [`audio\ma_sound_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L70703)
- [`audio\ma_sound_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L70704)
- [`audio\ma_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L70713)
- [`audio\ma_sound_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L70714)
- [`audio\ma_sound_get_position`](../../docs/core_catalog/bindings/audio.lm2#L70717)
- [`audio\ma_sound_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L70718)
- [`audio\ma_sound_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L70722)
- [`audio\ma_sound_group_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L70726)
- [`audio\ma_sound_group_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L70727)
- [`audio\ma_sound_group_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L70729)
- [`audio\ma_sound_group_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L70731)
- [`audio\ma_sound_group_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L70732)
- [`audio\ma_sound_group_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L70739)
- [`audio\ma_sound_group_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L70740)
- [`audio\ma_sound_group_get_position`](../../docs/core_catalog/bindings/audio.lm2#L70743)
- [`audio\ma_sound_group_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L70744)
- [`audio\ma_sound_group_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L70747)
- [`audio\ma_sound_group_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L70752)
- [`audio\ma_sound_group_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L70753)
- [`audio\ma_sound_group_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L70754)
- [`audio\ma_sound_group_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L70755)
- [`audio\ma_sound_group_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L70756)
- [`audio\ma_sound_group_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L70757)
- [`audio\ma_sound_group_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L70764)
- [`audio\ma_sound_group_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L70765)
- [`audio\ma_sound_group_set_position`](../../docs/core_catalog/bindings/audio.lm2#L70768)
- [`audio\ma_sound_group_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L70769)
- [`audio\ma_sound_group_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L70771)
- [`audio\ma_sound_group_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L70776)
- [`audio\ma_sound_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L70788)
- [`audio\ma_sound_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L70795)
- [`audio\ma_sound_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L70796)
- [`audio\ma_sound_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L70797)
- [`audio\ma_sound_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L70798)
- [`audio\ma_sound_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L70799)
- [`audio\ma_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L70810)
- [`audio\ma_sound_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L70811)
- [`audio\ma_sound_set_position`](../../docs/core_catalog/bindings/audio.lm2#L70814)
- [`audio\ma_sound_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L70815)
- [`audio\ma_sound_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L70817)
- [`audio\ma_sound_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L70824)


<a id="family-audio-channels"></a>
### Channels and channel maps

| Arguments | Meaning and use |
| --- | --- |
| `pPanner`, `pConfig` | Panner state and settings. |
| `pan`, `mode` | Pan from −1 (left) to 1 (right), and panning mode. |
| `pFramesIn`, `pFramesOut`, `frameCount`, `channels` | PCM buffers, frame count and channel count. |
| `pChannelMap`, `channelPosition`, `channel`, `pChannelIndex` | Channel map, sought position/index and destination for the resulting index. |

- [`audio\ma_channel_map_contains_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L70073)
- [`audio\ma_channel_map_find_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L70076)
- [`audio\ma_channel_position_to_string`](../../docs/core_catalog/bindings/audio.lm2#L70084)
- [`audio\ma_panner_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70515)
- [`audio\ma_panner_get_mode`](../../docs/core_catalog/bindings/audio.lm2#L70516)
- [`audio\ma_panner_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L70517)
- [`audio\ma_panner_init`](../../docs/core_catalog/bindings/audio.lm2#L70518)
- [`audio\ma_panner_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70519)
- [`audio\ma_panner_set_mode`](../../docs/core_catalog/bindings/audio.lm2#L70520)
- [`audio\ma_panner_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L70521)


<a id="family-audio-engine"></a>
### Engine

| Arguments | Meaning and use |
| --- | --- |
| `pEngine`, `listenerIndex` | Sound, group, engine or spatial-processing object; `listenerIndex` selects an engine listener. |
| `x`, `y`, `z`, `absolutePosX`, `absolutePosY`, `absolutePosZ` | Position, direction or velocity components in the application’s spatial coordinate system. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Inner/outer cone angles in radians and outer gain; the `p` variants receive these values. |

- [`audio\ma_engine_find_closest_listener`](../../docs/core_catalog/bindings/audio.lm2#L70243)
- [`audio\ma_engine_get_listener_count`](../../docs/core_catalog/bindings/audio.lm2#L70248)
- [`audio\ma_engine_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L70258)
- [`audio\ma_engine_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L70259)
- [`audio\ma_engine_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L70260)
- [`audio\ma_engine_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L70261)
- [`audio\ma_engine_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L70262)
- [`audio\ma_engine_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L70263)
- [`audio\ma_engine_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L70264)
- [`audio\ma_engine_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L70265)
- [`audio\ma_engine_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L70266)
- [`audio\ma_engine_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L70267)
- [`audio\ma_engine_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L70268)
- [`audio\ma_engine_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L70269)


<a id="family-audio-listener"></a>
### Listener

| Arguments | Meaning and use |
| --- | --- |
| `pSound`, `pGroup`, `pListener`, `listenerIndex` | Sound, group, engine or spatial-processing object; `listenerIndex` selects an engine listener. |
| `x`, `y`, `z` | Position, direction or velocity components in the application’s spatial coordinate system. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Inner/outer cone angles in radians and outer gain; the `p` variants receive these values. |
| `channelsOut` | Spatial-processing input/output, PCM-frame count and channels on each side. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_sound_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L70702)
- [`audio\ma_sound_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L70708)
- [`audio\ma_sound_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L70715)
- [`audio\ma_sound_group_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L70730)
- [`audio\ma_sound_group_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L70734)
- [`audio\ma_sound_group_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L70741)
- [`audio\ma_sound_group_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L70766)
- [`audio\ma_sound_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L70812)
- [`audio\ma_spatializer_listener_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70852)
- [`audio\ma_spatializer_listener_get_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L70853)
- [`audio\ma_spatializer_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L70854)
- [`audio\ma_spatializer_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L70855)
- [`audio\ma_spatializer_listener_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70856)
- [`audio\ma_spatializer_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L70857)
- [`audio\ma_spatializer_listener_get_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L70858)
- [`audio\ma_spatializer_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L70859)
- [`audio\ma_spatializer_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L70860)
- [`audio\ma_spatializer_listener_init`](../../docs/core_catalog/bindings/audio.lm2#L70861)
- [`audio\ma_spatializer_listener_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70862)
- [`audio\ma_spatializer_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L70863)
- [`audio\ma_spatializer_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L70864)
- [`audio\ma_spatializer_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L70865)
- [`audio\ma_spatializer_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L70866)
- [`audio\ma_spatializer_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L70867)
- [`audio\ma_spatializer_listener_set_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L70868)
- [`audio\ma_spatializer_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L70869)
- [`audio\ma_spatializer_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L70870)
- [`audio\ma_spatializer_listener_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70871)


<a id="family-audio-spatial"></a>
### Position and spatial processing

| Arguments | Meaning and use |
| --- | --- |
| `pListener`, `pSpatializer` | Sound, group, engine or spatial-processing object; `listenerIndex` selects an engine listener. |
| `x`, `y`, `z` | Position, direction or velocity components in the application’s spatial coordinate system. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Inner/outer cone angles in radians and outer gain; the `p` variants receive these values. |
| `pFramesIn`, `pFramesOut`, `frameCount`, `channelsIn`, `channelsOut` | Spatial-processing input/output, PCM-frame count and channels on each side. |
| `pRelativePos`, `pRelativeDir`, `pVolume` | `pRelativePos`/`pRelativeDir` receive listener-relative position/direction; `pVolume` receives current master gain. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_spatializer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70831)
- [`audio\ma_spatializer_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L70832)
- [`audio\ma_spatializer_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L70833)
- [`audio\ma_spatializer_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L70834)
- [`audio\ma_spatializer_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L70835)
- [`audio\ma_spatializer_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L70836)
- [`audio\ma_spatializer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70837)
- [`audio\ma_spatializer_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L70838)
- [`audio\ma_spatializer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L70839)
- [`audio\ma_spatializer_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L70840)
- [`audio\ma_spatializer_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L70841)
- [`audio\ma_spatializer_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L70842)
- [`audio\ma_spatializer_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L70843)
- [`audio\ma_spatializer_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L70844)
- [`audio\ma_spatializer_get_position`](../../docs/core_catalog/bindings/audio.lm2#L70845)
- [`audio\ma_spatializer_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L70846)
- [`audio\ma_spatializer_get_relative_position_and_direction`](../../docs/core_catalog/bindings/audio.lm2#L70847)
- [`audio\ma_spatializer_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L70848)
- [`audio\ma_spatializer_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L70849)
- [`audio\ma_spatializer_init`](../../docs/core_catalog/bindings/audio.lm2#L70850)
- [`audio\ma_spatializer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70851)
- [`audio\ma_spatializer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70872)
- [`audio\ma_spatializer_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L70873)
- [`audio\ma_spatializer_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L70874)
- [`audio\ma_spatializer_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L70875)
- [`audio\ma_spatializer_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L70876)
- [`audio\ma_spatializer_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L70877)
- [`audio\ma_spatializer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L70878)
- [`audio\ma_spatializer_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L70879)
- [`audio\ma_spatializer_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L70880)
- [`audio\ma_spatializer_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L70881)
- [`audio\ma_spatializer_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L70882)
- [`audio\ma_spatializer_set_position`](../../docs/core_catalog/bindings/audio.lm2#L70883)
- [`audio\ma_spatializer_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L70884)
- [`audio\ma_spatializer_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L70885)
- [`audio\ma_spatializer_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L70886)
- [`audio\ma_spatializer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70887)


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
