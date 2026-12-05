# Пространственный звук

Пространственный звук — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Пространственная обработка связывает положение и направление источника с положением слушателя. Параметры затухания, направленности и Doppler задают изменение громкости и высоты; геометрические данные должны использовать одну систему координат.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Создание аудиоустройств и обработка PCM с явным владением. |

<a id="purpose-spatial"></a>
## Пространственный звук


<a id="family-audio-gain"></a>
### Громкость и панорама

**Аргументы:** `pan_0_to_1` — Панорама музыки: 0 — левый канал, 1 — правый, 0.5 — центр.

- [`audio\cs_set_global_pan`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L877)


<a id="family-audio-sound"></a>
### Звуки и группы звуков

| Аргументы | Назначение и использование |
| --- | --- |
| `pSound`, `pGroup`, `sound` | Звук, группа, движок или объект пространственной обработки; `listenerIndex` выбирает слушателя движка. |
| `x`, `y`, `z` | Компоненты положения, направления или скорости в пространственной системе приложения. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Внутренний/внешний углы конуса в радианах и внешнее усиление; варианты с `p` получают эти значения. |
| `pan`, `pan_0_to_1`, `panMode` | Панорама miniaudio: от −1 до 1; cute_sound `pan_0_to_1`: от 0 до 1. `panMode` выбирает способ распределения. |

- [`audio\cs_sound_get_pan`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L972)
- [`audio\cs_sound_set_pan`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L1069)
- [`audio\ma_sound_get_attenuation_model`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18105)
- [`audio\ma_sound_get_cone`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18117)
- [`audio\ma_sound_get_direction`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18199)
- [`audio\ma_sound_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18223)
- [`audio\ma_sound_get_doppler_factor`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18235)
- [`audio\ma_sound_get_pan`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18345)
- [`audio\ma_sound_get_pan_mode`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18357)
- [`audio\ma_sound_get_position`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18393)
- [`audio\ma_sound_get_positioning`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18405)
- [`audio\ma_sound_get_velocity`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18453)
- [`audio\ma_sound_group_get_attenuation_model`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18500)
- [`audio\ma_sound_group_get_cone`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18512)
- [`audio\ma_sound_group_get_direction`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18539)
- [`audio\ma_sound_group_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18563)
- [`audio\ma_sound_group_get_doppler_factor`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18575)
- [`audio\ma_sound_group_get_pan`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18659)
- [`audio\ma_sound_group_get_pan_mode`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18671)
- [`audio\ma_sound_group_get_position`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18707)
- [`audio\ma_sound_group_get_positioning`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18719)
- [`audio\ma_sound_group_get_velocity`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18755)
- [`audio\ma_sound_group_is_spatialization_enabled`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18820)
- [`audio\ma_sound_group_set_attenuation_model`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18832)
- [`audio\ma_sound_group_set_cone`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18845)
- [`audio\ma_sound_group_set_direction`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18860)
- [`audio\ma_sound_group_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18875)
- [`audio\ma_sound_group_set_doppler_factor`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18888)
- [`audio\ma_sound_group_set_pan`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18983)
- [`audio\ma_sound_group_set_pan_mode`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18996)
- [`audio\ma_sound_group_set_position`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19035)
- [`audio\ma_sound_group_set_positioning`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19050)
- [`audio\ma_sound_group_set_spatialization_enabled`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19076)
- [`audio\ma_sound_group_set_velocity`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19141)
- [`audio\ma_sound_is_spatialization_enabled`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19309)
- [`audio\ma_sound_set_attenuation_model`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19395)
- [`audio\ma_sound_set_cone`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19408)
- [`audio\ma_sound_set_direction`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19423)
- [`audio\ma_sound_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19438)
- [`audio\ma_sound_set_doppler_factor`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19451)
- [`audio\ma_sound_set_pan`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19605)
- [`audio\ma_sound_set_pan_mode`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19618)
- [`audio\ma_sound_set_position`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19657)
- [`audio\ma_sound_set_positioning`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19672)
- [`audio\ma_sound_set_spatialization_enabled`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19698)
- [`audio\ma_sound_set_velocity`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19791)


<a id="family-audio-channels"></a>
### Каналы и их расположение

| Аргументы | Назначение и использование |
| --- | --- |
| `pPanner`, `pConfig` | Состояние и настройки распределения каналов. |
| `pan`, `mode` | Панорама от −1 (лево) до 1 (право) и режим распределения. |
| `pFramesIn`, `pFramesOut`, `frameCount`, `channels` | PCM-буферы, число кадров и каналов. |
| `pChannelMap`, `channelPosition`, `channel`, `pChannelIndex` | Карта каналов, искомая позиция/индекс и место для найденного индекса. |

- [`audio\ma_channel_map_contains_channel_position`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9663)
- [`audio\ma_channel_map_find_channel_position`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9706)
- [`audio\ma_channel_position_to_string`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9818)
- [`audio\ma_panner_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15670)
- [`audio\ma_panner_get_mode`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15683)
- [`audio\ma_panner_get_pan`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15695)
- [`audio\ma_panner_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15707)
- [`audio\ma_panner_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15720)
- [`audio\ma_panner_set_mode`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15735)
- [`audio\ma_panner_set_pan`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15748)


<a id="family-audio-engine"></a>
### Движок

| Аргументы | Назначение и использование |
| --- | --- |
| `pEngine`, `listenerIndex` | Звук, группа, движок или объект пространственной обработки; `listenerIndex` выбирает слушателя движка. |
| `x`, `y`, `z`, `absolutePosX`, `absolutePosY`, `absolutePosZ` | Компоненты положения, направления или скорости в пространственной системе приложения. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Внутренний/внешний углы конуса в радианах и внешнее усиление; варианты с `p` получают эти значения. |

- [`audio\ma_engine_find_closest_listener`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12018)
- [`audio\ma_engine_get_listener_count`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12081)
- [`audio\ma_engine_listener_get_cone`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12202)
- [`audio\ma_engine_listener_get_direction`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12218)
- [`audio\ma_engine_listener_get_position`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12231)
- [`audio\ma_engine_listener_get_velocity`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12244)
- [`audio\ma_engine_listener_get_world_up`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12257)
- [`audio\ma_engine_listener_is_enabled`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12270)
- [`audio\ma_engine_listener_set_cone`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12283)
- [`audio\ma_engine_listener_set_direction`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12299)
- [`audio\ma_engine_listener_set_enabled`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12315)
- [`audio\ma_engine_listener_set_position`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12329)
- [`audio\ma_engine_listener_set_velocity`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12345)
- [`audio\ma_engine_listener_set_world_up`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12361)


<a id="family-audio-listener"></a>
### Слушатель

| Аргументы | Назначение и использование |
| --- | --- |
| `pSound`, `pGroup`, `pListener`, `listenerIndex` | Звук, группа, движок или объект пространственной обработки; `listenerIndex` выбирает слушателя движка. |
| `x`, `y`, `z` | Компоненты положения, направления или скорости в пространственной системе приложения. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Внутренний/внешний углы конуса в радианах и внешнее усиление; варианты с `p` получают эти значения. |
| `channelsOut` | Вход/выход пространственной обработки, число PCM-кадров и каналов на каждой стороне. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_sound_get_direction_to_listener`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18211)
- [`audio\ma_sound_get_listener_index`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18285)
- [`audio\ma_sound_get_pinned_listener_index`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18369)
- [`audio\ma_sound_group_get_direction_to_listener`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18551)
- [`audio\ma_sound_group_get_listener_index`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18599)
- [`audio\ma_sound_group_get_pinned_listener_index`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18683)
- [`audio\ma_sound_group_set_pinned_listener_index`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19009)
- [`audio\ma_sound_set_pinned_listener_index`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19631)
- [`audio\ma_spatializer_listener_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20146)
- [`audio\ma_spatializer_listener_get_channel_map`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20158)
- [`audio\ma_spatializer_listener_get_cone`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20170)
- [`audio\ma_spatializer_listener_get_direction`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20185)
- [`audio\ma_spatializer_listener_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20197)
- [`audio\ma_spatializer_listener_get_position`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20210)
- [`audio\ma_spatializer_listener_get_speed_of_sound`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20222)
- [`audio\ma_spatializer_listener_get_velocity`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20234)
- [`audio\ma_spatializer_listener_get_world_up`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20246)
- [`audio\ma_spatializer_listener_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20258)
- [`audio\ma_spatializer_listener_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20272)
- [`audio\ma_spatializer_listener_is_enabled`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20286)
- [`audio\ma_spatializer_listener_set_cone`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20298)
- [`audio\ma_spatializer_listener_set_direction`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20313)
- [`audio\ma_spatializer_listener_set_enabled`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20328)
- [`audio\ma_spatializer_listener_set_position`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20341)
- [`audio\ma_spatializer_listener_set_speed_of_sound`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20356)
- [`audio\ma_spatializer_listener_set_velocity`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20369)
- [`audio\ma_spatializer_listener_set_world_up`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20384)
- [`audio\ma_spatializer_listener_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20399)


<a id="family-audio-spatial"></a>
### Положение и пространственная обработка

| Аргументы | Назначение и использование |
| --- | --- |
| `pListener`, `pSpatializer` | Звук, группа, движок или объект пространственной обработки; `listenerIndex` выбирает слушателя движка. |
| `x`, `y`, `z` | Компоненты положения, направления или скорости в пространственной системе приложения. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Внутренний/внешний углы конуса в радианах и внешнее усиление; варианты с `p` получают эти значения. |
| `pFramesIn`, `pFramesOut`, `frameCount`, `channelsIn`, `channelsOut` | Вход/выход пространственной обработки, число PCM-кадров и каналов на каждой стороне. |
| `pRelativePos`, `pRelativeDir`, `pVolume` | `pRelativePos`/`pRelativeDir` получают положение и направление относительно слушателя; `pVolume` — текущее общее усиление. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_spatializer_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19881)
- [`audio\ma_spatializer_get_attenuation_model`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19894)
- [`audio\ma_spatializer_get_cone`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19906)
- [`audio\ma_spatializer_get_direction`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19921)
- [`audio\ma_spatializer_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19933)
- [`audio\ma_spatializer_get_doppler_factor`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19945)
- [`audio\ma_spatializer_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19957)
- [`audio\ma_spatializer_get_input_channels`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19970)
- [`audio\ma_spatializer_get_master_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19982)
- [`audio\ma_spatializer_get_max_distance`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19995)
- [`audio\ma_spatializer_get_max_gain`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20007)
- [`audio\ma_spatializer_get_min_distance`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20019)
- [`audio\ma_spatializer_get_min_gain`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20031)
- [`audio\ma_spatializer_get_output_channels`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20043)
- [`audio\ma_spatializer_get_position`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20055)
- [`audio\ma_spatializer_get_positioning`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20067)
- [`audio\ma_spatializer_get_relative_position_and_direction`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20079)
- [`audio\ma_spatializer_get_rolloff`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20094)
- [`audio\ma_spatializer_get_velocity`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20106)
- [`audio\ma_spatializer_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20118)
- [`audio\ma_spatializer_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20132)
- [`audio\ma_spatializer_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20412)
- [`audio\ma_spatializer_set_attenuation_model`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20428)
- [`audio\ma_spatializer_set_cone`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20441)
- [`audio\ma_spatializer_set_direction`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20456)
- [`audio\ma_spatializer_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20471)
- [`audio\ma_spatializer_set_doppler_factor`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20484)
- [`audio\ma_spatializer_set_master_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20497)
- [`audio\ma_spatializer_set_max_distance`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20510)
- [`audio\ma_spatializer_set_max_gain`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20523)
- [`audio\ma_spatializer_set_min_distance`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20536)
- [`audio\ma_spatializer_set_min_gain`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20549)
- [`audio\ma_spatializer_set_position`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20562)
- [`audio\ma_spatializer_set_positioning`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20577)
- [`audio\ma_spatializer_set_rolloff`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20590)
- [`audio\ma_spatializer_set_velocity`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20603)
- [`audio\ma_spatializer_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20618)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
