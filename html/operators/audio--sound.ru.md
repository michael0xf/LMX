# Воспроизведение и управление звуком

Воспроизведение и управление звуком — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Группа: `audio`.

Объект звука связывает источник с воспроизведением. После загрузки можно задать громкость, повторение и позицию, запустить звук и менять параметры во время проигрывания. Затухание и отложенный запуск используют время движка или PCM-кадры выбранного интерфейса.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Создание аудиоустройств и обработка PCM с явным владением. |

<a id="purpose-sound"></a>
## Воспроизведение и управление звуком

- `audio\cs_get_channel_count`
- `audio\cs_get_context_ptr`
- `audio\cs_get_global_context`
- `audio\cs_get_global_user_allocator_context`
- `audio\cs_get_sample_count`
- `audio\cs_get_sample_rate`
- `audio\cs_music_crossfade`
- `audio\cs_music_get_time`
- `audio\cs_music_pause`
- `audio\cs_music_play`
- `audio\cs_music_resume`
- `audio\cs_music_set_loop`
- `audio\cs_music_set_pitch`
- `audio\cs_music_set_time`
- `audio\cs_music_set_volume`
- `audio\cs_music_stop`
- `audio\cs_music_switch_to`
- `audio\cs_play_sound`
- `audio\cs_set_context_ptr`
- `audio\cs_set_global_context`
- `audio\cs_set_global_pause`
- `audio\cs_set_global_user_allocator_context`
- `audio\cs_set_global_volume`
- `audio\cs_set_playing_sounds_volume`
- `audio\cs_sound_get_is_looped`
- `audio\cs_sound_get_is_paused`
- `audio\cs_sound_get_pitch`
- `audio\cs_sound_get_time`
- `audio\cs_sound_get_volume`
- `audio\cs_sound_is_active`
- `audio\cs_sound_params_default`
- `audio\cs_sound_set_is_looped`
- `audio\cs_sound_set_is_paused`
- `audio\cs_sound_set_pitch`
- `audio\cs_sound_set_time`
- `audio\cs_sound_set_volume`
- `audio\cs_sound_stop`
- `audio\cs_stop_all_playing_sounds`
- `audio\ma_sound_at_end`
- `audio\ma_sound_config_init`
- `audio\ma_sound_config_init_2`
- `audio\ma_sound_get_current_fade_volume`
- `audio\ma_sound_get_cursor_in_pcm_frames`
- `audio\ma_sound_get_cursor_in_seconds`
- `audio\ma_sound_get_data_format`
- `audio\ma_sound_get_data_source`
- `audio\ma_sound_get_engine`
- `audio\ma_sound_get_length_in_pcm_frames`
- `audio\ma_sound_get_length_in_seconds`
- `audio\ma_sound_get_max_distance`
- `audio\ma_sound_get_max_gain`
- `audio\ma_sound_get_min_distance`
- `audio\ma_sound_get_min_gain`
- `audio\ma_sound_get_pitch`
- `audio\ma_sound_get_rolloff`
- `audio\ma_sound_get_time_in_milliseconds`
- `audio\ma_sound_get_time_in_pcm_frames`
- `audio\ma_sound_get_volume`
- `audio\ma_sound_group_config_init`
- `audio\ma_sound_group_config_init_2`
- `audio\ma_sound_group_get_current_fade_volume`
- `audio\ma_sound_group_get_engine`
- `audio\ma_sound_group_get_max_distance`
- `audio\ma_sound_group_get_max_gain`
- `audio\ma_sound_group_get_min_distance`
- `audio\ma_sound_group_get_min_gain`
- `audio\ma_sound_group_get_pitch`
- `audio\ma_sound_group_get_rolloff`
- `audio\ma_sound_group_get_time_in_pcm_frames`
- `audio\ma_sound_group_get_volume`
- `audio\ma_sound_group_init`
- `audio\ma_sound_group_init_ex`
- `audio\ma_sound_group_is_playing`
- `audio\ma_sound_group_set_fade_in_milliseconds`
- `audio\ma_sound_group_set_fade_in_pcm_frames`
- `audio\ma_sound_group_set_max_distance`
- `audio\ma_sound_group_set_max_gain`
- `audio\ma_sound_group_set_min_distance`
- `audio\ma_sound_group_set_min_gain`
- `audio\ma_sound_group_set_pitch`
- `audio\ma_sound_group_set_rolloff`
- `audio\ma_sound_group_set_start_time_in_milliseconds`
- `audio\ma_sound_group_set_start_time_in_pcm_frames`
- `audio\ma_sound_group_set_stop_time_in_milliseconds`
- `audio\ma_sound_group_set_stop_time_in_pcm_frames`
- `audio\ma_sound_group_set_volume`
- `audio\ma_sound_group_start`
- `audio\ma_sound_group_stop`
- `audio\ma_sound_group_uninit`
- `audio\ma_sound_init_copy`
- `audio\ma_sound_init_ex`
- `audio\ma_sound_init_from_data_source`
- `audio\ma_sound_init_from_file`
- `audio\ma_sound_init_from_file_w`
- `audio\ma_sound_is_looping`
- `audio\ma_sound_is_playing`
- `audio\ma_sound_reset_fade`
- `audio\ma_sound_reset_start_time`
- `audio\ma_sound_reset_stop_time`
- `audio\ma_sound_reset_stop_time_and_fade`
- `audio\ma_sound_seek_to_pcm_frame`
- `audio\ma_sound_seek_to_second`
- `audio\ma_sound_set_end_callback`
- `audio\ma_sound_set_fade_in_milliseconds`
- `audio\ma_sound_set_fade_in_pcm_frames`
- `audio\ma_sound_set_fade_start_in_milliseconds`
- `audio\ma_sound_set_fade_start_in_pcm_frames`
- `audio\ma_sound_set_looping`
- `audio\ma_sound_set_max_distance`
- `audio\ma_sound_set_max_gain`
- `audio\ma_sound_set_min_distance`
- `audio\ma_sound_set_min_gain`
- `audio\ma_sound_set_pitch`
- `audio\ma_sound_set_rolloff`
- `audio\ma_sound_set_start_time_in_milliseconds`
- `audio\ma_sound_set_start_time_in_pcm_frames`
- `audio\ma_sound_set_stop_time_in_milliseconds`
- `audio\ma_sound_set_stop_time_in_pcm_frames`
- `audio\ma_sound_set_stop_time_with_fade_in_milliseconds`
- `audio\ma_sound_set_stop_time_with_fade_in_pcm_frames`
- `audio\ma_sound_set_volume`
- `audio\ma_sound_start`
- `audio\ma_sound_stop`
- `audio\ma_sound_stop_with_fade_in_milliseconds`
- `audio\ma_sound_stop_with_fade_in_pcm_frames`
- `audio\ma_sound_uninit`

<a id="example-capi_148441c4effa8003"></a>
### Пример: `audio\cs_get_channel_count`

Чтение числа каналов подготовленного монофонического PCM-источника.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_bundles_extra_cute_sound\capi_148441c4effa8003(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `audio` | Живой `cs_audio_source_t`, загруженный из корректного монофонического PCM WAV; источник содержит один канал. |

Условия примера:

- Подготовьте монофонический источник поддерживаемым загрузчиком, сохраняйте его до завершения запроса и освободите соответствующей функцией. Воспроизведение на устройстве не требуется.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx#L61)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
