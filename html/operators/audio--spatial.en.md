# Spatial audio

Spatial audio — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

Spatial processing relates a source's position and direction to the listener. Attenuation, directionality and Doppler settings determine changes in gain and pitch; geometry must use a common coordinate system.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L923) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L43170) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-spatial"></a>
## Spatial audio


<a id="family-audio-gain"></a>
### Gain and panning

**Arguments:** `pan_0_to_1` — Music pan: 0 is left, 1 is right, 0.5 is center.

- [`audio\cs_set_global_pan`](../../docs/core_catalog/bindings/audio.lm2#L981)


<a id="family-audio-sound"></a>
### Sounds and sound groups

| Arguments | Meaning and use |
| --- | --- |
| `pSound`, `pGroup`, `sound` | Sound, group, engine or spatial-processing object; `listenerIndex` selects an engine listener. |
| `x`, `y`, `z` | Position, direction or velocity components in the application’s spatial coordinate system. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Inner/outer cone angles in radians and outer gain; the `p` variants receive these values. |
| `pan`, `pan_0_to_1`, `panMode` | miniaudio pan ranges from −1 to 1; cute_sound `pan_0_to_1` from 0 to 1. `panMode` selects the panning method. |

- [`audio\cs_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L1256)
- [`audio\cs_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L1075)
- [`audio\ma_sound_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L50842)
- [`audio\ma_sound_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L51036)
- [`audio\ma_sound_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L50857)
- [`audio\ma_sound_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L50867)
- [`audio\ma_sound_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L50872)
- [`audio\ma_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L50907)
- [`audio\ma_sound_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L50912)
- [`audio\ma_sound_get_position`](../../docs/core_catalog/bindings/audio.lm2#L50927)
- [`audio\ma_sound_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L50932)
- [`audio\ma_sound_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L50952)
- [`audio\ma_sound_group_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L49708)
- [`audio\ma_sound_group_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L49851)
- [`audio\ma_sound_group_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L49718)
- [`audio\ma_sound_group_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L49728)
- [`audio\ma_sound_group_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L49733)
- [`audio\ma_sound_group_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L49768)
- [`audio\ma_sound_group_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L49773)
- [`audio\ma_sound_group_get_position`](../../docs/core_catalog/bindings/audio.lm2#L49788)
- [`audio\ma_sound_group_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L49793)
- [`audio\ma_sound_group_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L49808)
- [`audio\ma_sound_group_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L49823)
- [`audio\ma_sound_group_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L44870)
- [`audio\ma_sound_group_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L44305)
- [`audio\ma_sound_group_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L44318)
- [`audio\ma_sound_group_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L43926)
- [`audio\ma_sound_group_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L43937)
- [`audio\ma_sound_group_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L43992)
- [`audio\ma_sound_group_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L44903)
- [`audio\ma_sound_group_set_position`](../../docs/core_catalog/bindings/audio.lm2#L44323)
- [`audio\ma_sound_group_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L44914)
- [`audio\ma_sound_group_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L44881)
- [`audio\ma_sound_group_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L44328)
- [`audio\ma_sound_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L50972)
- [`audio\ma_sound_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L45163)
- [`audio\ma_sound_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L44382)
- [`audio\ma_sound_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L44395)
- [`audio\ma_sound_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L44080)
- [`audio\ma_sound_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L44091)
- [`audio\ma_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L44146)
- [`audio\ma_sound_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L45234)
- [`audio\ma_sound_set_position`](../../docs/core_catalog/bindings/audio.lm2#L44400)
- [`audio\ma_sound_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L45245)
- [`audio\ma_sound_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L45174)
- [`audio\ma_sound_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L44405)


<a id="family-audio-channels"></a>
### Channels and channel maps

| Arguments | Meaning and use |
| --- | --- |
| `pPanner`, `pConfig` | Panner state and settings. |
| `pan`, `mode` | Pan from −1 (left) to 1 (right), and panning mode. |
| `pFramesIn`, `pFramesOut`, `frameCount`, `channels` | PCM buffers, frame count and channel count. |
| `pChannelMap`, `channelPosition`, `channel`, `pChannelIndex` | Channel map, sought position/index and destination for the resulting index. |

- [`audio\ma_channel_map_contains_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L43715)
- [`audio\ma_channel_map_find_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L43702)
- [`audio\ma_channel_position_to_string`](../../docs/core_catalog/bindings/audio.lm2#L47428)
- [`audio\ma_panner_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47565)
- [`audio\ma_panner_get_mode`](../../docs/core_catalog/bindings/audio.lm2#L50438)
- [`audio\ma_panner_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L50443)
- [`audio\ma_panner_init`](../../docs/core_catalog/bindings/audio.lm2#L48695)
- [`audio\ma_panner_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46353)
- [`audio\ma_panner_set_mode`](../../docs/core_catalog/bindings/audio.lm2#L45066)
- [`audio\ma_panner_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L44047)


<a id="family-audio-engine"></a>
### Engine

| Arguments | Meaning and use |
| --- | --- |
| `pEngine`, `listenerIndex` | Sound, group, engine or spatial-processing object; `listenerIndex` selects an engine listener. |
| `x`, `y`, `z`, `absolutePosX`, `absolutePosY`, `absolutePosZ` | Position, direction or velocity components in the application’s spatial coordinate system. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Inner/outer cone angles in radians and outer gain; the `p` variants receive these values. |

- [`audio\ma_engine_find_closest_listener`](../../docs/core_catalog/bindings/audio.lm2#L44292)
- [`audio\ma_engine_get_listener_count`](../../docs/core_catalog/bindings/audio.lm2#L49377)
- [`audio\ma_engine_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L45724)
- [`audio\ma_engine_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L44807)
- [`audio\ma_engine_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L44812)
- [`audio\ma_engine_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L44817)
- [`audio\ma_engine_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L44822)
- [`audio\ma_engine_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L44827)
- [`audio\ma_engine_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L45381)
- [`audio\ma_engine_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L45395)
- [`audio\ma_engine_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L45826)
- [`audio\ma_engine_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L45400)
- [`audio\ma_engine_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L45405)
- [`audio\ma_engine_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L45410)


<a id="family-audio-listener"></a>
### Listener

| Arguments | Meaning and use |
| --- | --- |
| `pSound`, `pGroup`, `pListener`, `listenerIndex` | Sound, group, engine or spatial-processing object; `listenerIndex` selects an engine listener. |
| `x`, `y`, `z` | Position, direction or velocity components in the application’s spatial coordinate system. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Inner/outer cone angles in radians and outer gain; the `p` variants receive these values. |
| `channelsOut` | Spatial-processing input/output, PCM-frame count and channels on each side. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` provides settings. `pAllocationCallbacks` controls allocation; preallocated-heap variants first query the size through `pHeapSizeInBytes`. |

- [`audio\ma_sound_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L50862)
- [`audio\ma_sound_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L50882)
- [`audio\ma_sound_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L50917)
- [`audio\ma_sound_group_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L49723)
- [`audio\ma_sound_group_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L49743)
- [`audio\ma_sound_group_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L49778)
- [`audio\ma_sound_group_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L44892)
- [`audio\ma_sound_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L45223)
- [`audio\ma_spatializer_listener_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47464)
- [`audio\ma_spatializer_listener_get_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L49995)
- [`audio\ma_spatializer_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L50049)
- [`audio\ma_spatializer_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L50000)
- [`audio\ma_spatializer_listener_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48388)
- [`audio\ma_spatializer_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L50005)
- [`audio\ma_spatializer_listener_get_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L50010)
- [`audio\ma_spatializer_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L50015)
- [`audio\ma_spatializer_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L50020)
- [`audio\ma_spatializer_listener_init`](../../docs/core_catalog/bindings/audio.lm2#L48074)
- [`audio\ma_spatializer_listener_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48553)
- [`audio\ma_spatializer_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L50025)
- [`audio\ma_spatializer_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L44341)
- [`audio\ma_spatializer_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L44354)
- [`audio\ma_spatializer_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L44925)
- [`audio\ma_spatializer_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L44359)
- [`audio\ma_spatializer_listener_set_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L44036)
- [`audio\ma_spatializer_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L44364)
- [`audio\ma_spatializer_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L44369)
- [`audio\ma_spatializer_listener_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50036)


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

- [`audio\ma_spatializer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47454)
- [`audio\ma_spatializer_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L51062)
- [`audio\ma_spatializer_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L51151)
- [`audio\ma_spatializer_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L51067)
- [`audio\ma_spatializer_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L51072)
- [`audio\ma_spatializer_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L51077)
- [`audio\ma_spatializer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48383)
- [`audio\ma_spatializer_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L51082)
- [`audio\ma_spatializer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L51175)
- [`audio\ma_spatializer_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L51087)
- [`audio\ma_spatializer_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L51092)
- [`audio\ma_spatializer_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L51097)
- [`audio\ma_spatializer_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L51102)
- [`audio\ma_spatializer_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L51107)
- [`audio\ma_spatializer_get_position`](../../docs/core_catalog/bindings/audio.lm2#L51112)
- [`audio\ma_spatializer_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L51117)
- [`audio\ma_spatializer_get_relative_position_and_direction`](../../docs/core_catalog/bindings/audio.lm2#L51164)
- [`audio\ma_spatializer_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L51122)
- [`audio\ma_spatializer_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51127)
- [`audio\ma_spatializer_init`](../../docs/core_catalog/bindings/audio.lm2#L48139)
- [`audio\ma_spatializer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48606)
- [`audio\ma_spatializer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46368)
- [`audio\ma_spatializer_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L45256)
- [`audio\ma_spatializer_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L44418)
- [`audio\ma_spatializer_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L44431)
- [`audio\ma_spatializer_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L44201)
- [`audio\ma_spatializer_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L44212)
- [`audio\ma_spatializer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L44278)
- [`audio\ma_spatializer_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L44223)
- [`audio\ma_spatializer_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L44234)
- [`audio\ma_spatializer_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L44245)
- [`audio\ma_spatializer_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L44256)
- [`audio\ma_spatializer_set_position`](../../docs/core_catalog/bindings/audio.lm2#L44436)
- [`audio\ma_spatializer_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L45267)
- [`audio\ma_spatializer_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L44267)
- [`audio\ma_spatializer_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L44441)
- [`audio\ma_spatializer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51138)


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
