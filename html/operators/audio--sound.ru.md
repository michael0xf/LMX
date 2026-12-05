# Воспроизведение и управление звуком

Воспроизведение и управление звуком — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Группа: `audio`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx) |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_miniaudio.lm3) | [Каталог](../../docs/core_catalog/catalog/media_miniaudio.lmx) |

<a id="purpose-sound"></a>
## Воспроизведение и управление звуком

- [`audio\cs_get_channel_count`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L71)
- [`audio\cs_get_context_ptr`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L72)
- [`audio\cs_get_global_context`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L73)
- [`audio\cs_get_global_user_allocator_context`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L74)
- [`audio\cs_get_sample_count`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L75)
- [`audio\cs_get_sample_rate`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L76)
- [`audio\cs_music_crossfade`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L130)
- [`audio\cs_music_get_time`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L131)
- [`audio\cs_music_pause`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L132)
- [`audio\cs_music_play`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L133)
- [`audio\cs_music_resume`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L134)
- [`audio\cs_music_set_loop`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L135)
- [`audio\cs_music_set_pitch`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L136)
- [`audio\cs_music_set_time`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L137)
- [`audio\cs_music_set_volume`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L138)
- [`audio\cs_music_stop`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L139)
- [`audio\cs_music_switch_to`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L140)
- [`audio\cs_play_sound`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L148)
- [`audio\cs_set_context_ptr`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L161)
- [`audio\cs_set_global_context`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L162)
- [`audio\cs_set_global_pause`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L164)
- [`audio\cs_set_global_user_allocator_context`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L165)
- [`audio\cs_set_global_volume`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L166)
- [`audio\cs_set_playing_sounds_volume`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L167)
- [`audio\cs_sound_get_is_looped`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L169)
- [`audio\cs_sound_get_is_paused`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L170)
- [`audio\cs_sound_get_pitch`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L172)
- [`audio\cs_sound_get_time`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L173)
- [`audio\cs_sound_get_volume`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L174)
- [`audio\cs_sound_is_active`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L175)
- [`audio\cs_sound_params_default`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L176)
- [`audio\cs_sound_set_is_looped`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L177)
- [`audio\cs_sound_set_is_paused`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L178)
- [`audio\cs_sound_set_pitch`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L180)
- [`audio\cs_sound_set_time`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L181)
- [`audio\cs_sound_set_volume`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L182)
- [`audio\cs_sound_stop`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L183)
- [`audio\cs_stop_all_playing_sounds`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L184)
- [`audio\ma_sound_at_end`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3749)
- [`audio\ma_sound_config_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3750)
- [`audio\ma_sound_config_init_2`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3751)
- [`audio\ma_sound_get_current_fade_volume`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3756)
- [`audio\ma_sound_get_cursor_in_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3757)
- [`audio\ma_sound_get_cursor_in_seconds`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3758)
- [`audio\ma_sound_get_data_format`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3759)
- [`audio\ma_sound_get_data_source`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3760)
- [`audio\ma_sound_get_engine`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3765)
- [`audio\ma_sound_get_length_in_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3766)
- [`audio\ma_sound_get_length_in_seconds`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3767)
- [`audio\ma_sound_get_max_distance`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3769)
- [`audio\ma_sound_get_max_gain`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3770)
- [`audio\ma_sound_get_min_distance`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3771)
- [`audio\ma_sound_get_min_gain`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3772)
- [`audio\ma_sound_get_pitch`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3776)
- [`audio\ma_sound_get_rolloff`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3779)
- [`audio\ma_sound_get_time_in_milliseconds`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3780)
- [`audio\ma_sound_get_time_in_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3781)
- [`audio\ma_sound_get_volume`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3783)
- [`audio\ma_sound_group_config_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3784)
- [`audio\ma_sound_group_config_init_2`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3785)
- [`audio\ma_sound_group_get_current_fade_volume`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3788)
- [`audio\ma_sound_group_get_engine`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3793)
- [`audio\ma_sound_group_get_max_distance`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3795)
- [`audio\ma_sound_group_get_max_gain`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3796)
- [`audio\ma_sound_group_get_min_distance`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3797)
- [`audio\ma_sound_group_get_min_gain`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3798)
- [`audio\ma_sound_group_get_pitch`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3802)
- [`audio\ma_sound_group_get_rolloff`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3805)
- [`audio\ma_sound_group_get_time_in_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3806)
- [`audio\ma_sound_group_get_volume`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3808)
- [`audio\ma_sound_group_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3809)
- [`audio\ma_sound_group_init_ex`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3810)
- [`audio\ma_sound_group_is_playing`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3811)
- [`audio\ma_sound_group_set_fade_in_milliseconds`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3818)
- [`audio\ma_sound_group_set_fade_in_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3819)
- [`audio\ma_sound_group_set_max_distance`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3820)
- [`audio\ma_sound_group_set_max_gain`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3821)
- [`audio\ma_sound_group_set_min_distance`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3822)
- [`audio\ma_sound_group_set_min_gain`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3823)
- [`audio\ma_sound_group_set_pitch`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3827)
- [`audio\ma_sound_group_set_rolloff`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3830)
- [`audio\ma_sound_group_set_start_time_in_milliseconds`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3832)
- [`audio\ma_sound_group_set_start_time_in_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3833)
- [`audio\ma_sound_group_set_stop_time_in_milliseconds`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3834)
- [`audio\ma_sound_group_set_stop_time_in_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3835)
- [`audio\ma_sound_group_set_volume`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3837)
- [`audio\ma_sound_group_start`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3838)
- [`audio\ma_sound_group_stop`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3839)
- [`audio\ma_sound_group_uninit`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3840)
- [`audio\ma_sound_init_copy`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3841)
- [`audio\ma_sound_init_ex`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3842)
- [`audio\ma_sound_init_from_data_source`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3843)
- [`audio\ma_sound_init_from_file`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3845)
- [`audio\ma_sound_init_from_file_w`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3847)
- [`audio\ma_sound_is_looping`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3848)
- [`audio\ma_sound_is_playing`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3849)
- [`audio\ma_sound_reset_fade`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3852)
- [`audio\ma_sound_reset_start_time`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3853)
- [`audio\ma_sound_reset_stop_time`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3854)
- [`audio\ma_sound_reset_stop_time_and_fade`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3855)
- [`audio\ma_sound_seek_to_pcm_frame`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3856)
- [`audio\ma_sound_seek_to_second`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3857)
- [`audio\ma_sound_set_end_callback`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3864)
- [`audio\ma_sound_set_fade_in_milliseconds`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3865)
- [`audio\ma_sound_set_fade_in_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3866)
- [`audio\ma_sound_set_fade_start_in_milliseconds`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3867)
- [`audio\ma_sound_set_fade_start_in_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3868)
- [`audio\ma_sound_set_looping`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3869)
- [`audio\ma_sound_set_max_distance`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3870)
- [`audio\ma_sound_set_max_gain`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3871)
- [`audio\ma_sound_set_min_distance`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3872)
- [`audio\ma_sound_set_min_gain`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3873)
- [`audio\ma_sound_set_pitch`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3877)
- [`audio\ma_sound_set_rolloff`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3880)
- [`audio\ma_sound_set_start_time_in_milliseconds`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3882)
- [`audio\ma_sound_set_start_time_in_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3883)
- [`audio\ma_sound_set_stop_time_in_milliseconds`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3884)
- [`audio\ma_sound_set_stop_time_in_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3885)
- [`audio\ma_sound_set_stop_time_with_fade_in_milliseconds`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3886)
- [`audio\ma_sound_set_stop_time_with_fade_in_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3887)
- [`audio\ma_sound_set_volume`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3889)
- [`audio\ma_sound_start`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3890)
- [`audio\ma_sound_stop`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3891)
- [`audio\ma_sound_stop_with_fade_in_milliseconds`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3892)
- [`audio\ma_sound_stop_with_fade_in_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3893)
- [`audio\ma_sound_uninit`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3894)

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

[Пример и проверка результата](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx)

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
