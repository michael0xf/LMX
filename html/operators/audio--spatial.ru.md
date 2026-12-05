# Пространственный звук

Пространственный звук — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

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

- `audio\cs_set_global_pan`


<a id="family-audio-sound"></a>
### Звуки и группы звуков

- `audio\cs_sound_get_pan`
- `audio\cs_sound_set_pan`
- `audio\ma_sound_get_attenuation_model`
- `audio\ma_sound_get_cone`
- `audio\ma_sound_get_direction`
- `audio\ma_sound_get_directional_attenuation_factor`
- `audio\ma_sound_get_doppler_factor`
- `audio\ma_sound_get_pan`
- `audio\ma_sound_get_pan_mode`
- `audio\ma_sound_get_position`
- `audio\ma_sound_get_positioning`
- `audio\ma_sound_get_velocity`
- `audio\ma_sound_group_get_attenuation_model`
- `audio\ma_sound_group_get_cone`
- `audio\ma_sound_group_get_direction`
- `audio\ma_sound_group_get_directional_attenuation_factor`
- `audio\ma_sound_group_get_doppler_factor`
- `audio\ma_sound_group_get_pan`
- `audio\ma_sound_group_get_pan_mode`
- `audio\ma_sound_group_get_position`
- `audio\ma_sound_group_get_positioning`
- `audio\ma_sound_group_get_velocity`
- `audio\ma_sound_group_is_spatialization_enabled`
- `audio\ma_sound_group_set_attenuation_model`
- `audio\ma_sound_group_set_cone`
- `audio\ma_sound_group_set_direction`
- `audio\ma_sound_group_set_directional_attenuation_factor`
- `audio\ma_sound_group_set_doppler_factor`
- `audio\ma_sound_group_set_pan`
- `audio\ma_sound_group_set_pan_mode`
- `audio\ma_sound_group_set_position`
- `audio\ma_sound_group_set_positioning`
- `audio\ma_sound_group_set_spatialization_enabled`
- `audio\ma_sound_group_set_velocity`
- `audio\ma_sound_is_spatialization_enabled`
- `audio\ma_sound_set_attenuation_model`
- `audio\ma_sound_set_cone`
- `audio\ma_sound_set_direction`
- `audio\ma_sound_set_directional_attenuation_factor`
- `audio\ma_sound_set_doppler_factor`
- `audio\ma_sound_set_pan`
- `audio\ma_sound_set_pan_mode`
- `audio\ma_sound_set_position`
- `audio\ma_sound_set_positioning`
- `audio\ma_sound_set_spatialization_enabled`
- `audio\ma_sound_set_velocity`


<a id="family-audio-channels"></a>
### Каналы и их расположение

- `audio\ma_channel_map_contains_channel_position`
- `audio\ma_channel_map_find_channel_position`
- `audio\ma_channel_position_to_string`
- `audio\ma_panner_config_init`
- `audio\ma_panner_get_mode`
- `audio\ma_panner_get_pan`
- `audio\ma_panner_init`
- `audio\ma_panner_process_pcm_frames`
- `audio\ma_panner_set_mode`
- `audio\ma_panner_set_pan`


<a id="family-audio-engine"></a>
### Движок

- `audio\ma_engine_find_closest_listener`
- `audio\ma_engine_get_listener_count`
- `audio\ma_engine_listener_get_cone`
- `audio\ma_engine_listener_get_direction`
- `audio\ma_engine_listener_get_position`
- `audio\ma_engine_listener_get_velocity`
- `audio\ma_engine_listener_get_world_up`
- `audio\ma_engine_listener_is_enabled`
- `audio\ma_engine_listener_set_cone`
- `audio\ma_engine_listener_set_direction`
- `audio\ma_engine_listener_set_enabled`
- `audio\ma_engine_listener_set_position`
- `audio\ma_engine_listener_set_velocity`
- `audio\ma_engine_listener_set_world_up`


<a id="family-audio-listener"></a>
### Слушатель

- `audio\ma_sound_get_direction_to_listener`
- `audio\ma_sound_get_listener_index`
- `audio\ma_sound_get_pinned_listener_index`
- `audio\ma_sound_group_get_direction_to_listener`
- `audio\ma_sound_group_get_listener_index`
- `audio\ma_sound_group_get_pinned_listener_index`
- `audio\ma_sound_group_set_pinned_listener_index`
- `audio\ma_sound_set_pinned_listener_index`
- `audio\ma_spatializer_listener_config_init`
- `audio\ma_spatializer_listener_get_channel_map`
- `audio\ma_spatializer_listener_get_cone`
- `audio\ma_spatializer_listener_get_direction`
- `audio\ma_spatializer_listener_get_heap_size`
- `audio\ma_spatializer_listener_get_position`
- `audio\ma_spatializer_listener_get_speed_of_sound`
- `audio\ma_spatializer_listener_get_velocity`
- `audio\ma_spatializer_listener_get_world_up`
- `audio\ma_spatializer_listener_init`
- `audio\ma_spatializer_listener_init_preallocated`
- `audio\ma_spatializer_listener_is_enabled`
- `audio\ma_spatializer_listener_set_cone`
- `audio\ma_spatializer_listener_set_direction`
- `audio\ma_spatializer_listener_set_enabled`
- `audio\ma_spatializer_listener_set_position`
- `audio\ma_spatializer_listener_set_speed_of_sound`
- `audio\ma_spatializer_listener_set_velocity`
- `audio\ma_spatializer_listener_set_world_up`
- `audio\ma_spatializer_listener_uninit`


<a id="family-audio-spatial"></a>
### Положение и пространственная обработка

- `audio\ma_spatializer_config_init`
- `audio\ma_spatializer_get_attenuation_model`
- `audio\ma_spatializer_get_cone`
- `audio\ma_spatializer_get_direction`
- `audio\ma_spatializer_get_directional_attenuation_factor`
- `audio\ma_spatializer_get_doppler_factor`
- `audio\ma_spatializer_get_heap_size`
- `audio\ma_spatializer_get_input_channels`
- `audio\ma_spatializer_get_master_volume`
- `audio\ma_spatializer_get_max_distance`
- `audio\ma_spatializer_get_max_gain`
- `audio\ma_spatializer_get_min_distance`
- `audio\ma_spatializer_get_min_gain`
- `audio\ma_spatializer_get_output_channels`
- `audio\ma_spatializer_get_position`
- `audio\ma_spatializer_get_positioning`
- `audio\ma_spatializer_get_relative_position_and_direction`
- `audio\ma_spatializer_get_rolloff`
- `audio\ma_spatializer_get_velocity`
- `audio\ma_spatializer_init`
- `audio\ma_spatializer_init_preallocated`
- `audio\ma_spatializer_process_pcm_frames`
- `audio\ma_spatializer_set_attenuation_model`
- `audio\ma_spatializer_set_cone`
- `audio\ma_spatializer_set_direction`
- `audio\ma_spatializer_set_directional_attenuation_factor`
- `audio\ma_spatializer_set_doppler_factor`
- `audio\ma_spatializer_set_master_volume`
- `audio\ma_spatializer_set_max_distance`
- `audio\ma_spatializer_set_max_gain`
- `audio\ma_spatializer_set_min_distance`
- `audio\ma_spatializer_set_min_gain`
- `audio\ma_spatializer_set_position`
- `audio\ma_spatializer_set_positioning`
- `audio\ma_spatializer_set_rolloff`
- `audio\ma_spatializer_set_velocity`
- `audio\ma_spatializer_uninit`


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
