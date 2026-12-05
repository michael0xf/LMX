# Пространственный звук

Пространственный звук — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Пространственная обработка связывает положение и направление источника с положением слушателя. Параметры затухания, направленности и Doppler задают изменение громкости и высоты; геометрические данные должны использовать одну систему координат.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L923) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L43170) | Создание аудиоустройств и обработка PCM с явным владением. |

<a id="purpose-spatial"></a>
## Пространственный звук


<a id="family-audio-gain"></a>
### Громкость и панорама

**Аргументы:** `pan_0_to_1` — Панорама музыки: 0 — левый канал, 1 — правый, 0.5 — центр.

- [`audio\cs_set_global_pan`](../../docs/core_catalog/bindings/audio.lm2#L981)


<a id="family-audio-sound"></a>
### Звуки и группы звуков

| Аргументы | Назначение и использование |
| --- | --- |
| `pSound`, `pGroup`, `sound` | Звук, группа, движок или объект пространственной обработки; `listenerIndex` выбирает слушателя движка. |
| `x`, `y`, `z` | Компоненты положения, направления или скорости в пространственной системе приложения. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Внутренний/внешний углы конуса в радианах и внешнее усиление; варианты с `p` получают эти значения. |
| `pan`, `pan_0_to_1`, `panMode` | Панорама miniaudio: от −1 до 1; cute_sound `pan_0_to_1`: от 0 до 1. `panMode` выбирает способ распределения. |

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
### Каналы и их расположение

| Аргументы | Назначение и использование |
| --- | --- |
| `pPanner`, `pConfig` | Состояние и настройки распределения каналов. |
| `pan`, `mode` | Панорама от −1 (лево) до 1 (право) и режим распределения. |
| `pFramesIn`, `pFramesOut`, `frameCount`, `channels` | PCM-буферы, число кадров и каналов. |
| `pChannelMap`, `channelPosition`, `channel`, `pChannelIndex` | Карта каналов, искомая позиция/индекс и место для найденного индекса. |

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
### Движок

| Аргументы | Назначение и использование |
| --- | --- |
| `pEngine`, `listenerIndex` | Звук, группа, движок или объект пространственной обработки; `listenerIndex` выбирает слушателя движка. |
| `x`, `y`, `z`, `absolutePosX`, `absolutePosY`, `absolutePosZ` | Компоненты положения, направления или скорости в пространственной системе приложения. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Внутренний/внешний углы конуса в радианах и внешнее усиление; варианты с `p` получают эти значения. |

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
### Слушатель

| Аргументы | Назначение и использование |
| --- | --- |
| `pSound`, `pGroup`, `pListener`, `listenerIndex` | Звук, группа, движок или объект пространственной обработки; `listenerIndex` выбирает слушателя движка. |
| `x`, `y`, `z` | Компоненты положения, направления или скорости в пространственной системе приложения. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Внутренний/внешний углы конуса в радианах и внешнее усиление; варианты с `p` получают эти значения. |
| `channelsOut` | Вход/выход пространственной обработки, число PCM-кадров и каналов на каждой стороне. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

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
### Положение и пространственная обработка

| Аргументы | Назначение и использование |
| --- | --- |
| `pListener`, `pSpatializer` | Звук, группа, движок или объект пространственной обработки; `listenerIndex` выбирает слушателя движка. |
| `x`, `y`, `z` | Компоненты положения, направления или скорости в пространственной системе приложения. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Внутренний/внешний углы конуса в радианах и внешнее усиление; варианты с `p` получают эти значения. |
| `pFramesIn`, `pFramesOut`, `frameCount`, `channelsIn`, `channelsOut` | Вход/выход пространственной обработки, число PCM-кадров и каналов на каждой стороне. |
| `pRelativePos`, `pRelativeDir`, `pVolume` | `pRelativePos`/`pRelativeDir` получают положение и направление относительно слушателя; `pVolume` — текущее общее усиление. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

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


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
