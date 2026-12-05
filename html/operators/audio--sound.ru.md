# Воспроизведение и управление звуком

Воспроизведение и управление звуком — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Объект звука связывает источник с воспроизведением. После загрузки можно задать громкость, повторение и позицию, запустить звук и менять параметры во время проигрывания. Затухание и отложенный запуск используют время движка или PCM-кадры выбранного интерфейса.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Создание аудиоустройств и обработка PCM с явным владением. |

<a id="purpose-sound"></a>
## Воспроизведение и управление звуком

| Аргументы | Назначение и использование |
| --- | --- |
| `pSound`, `pGroup`, `sound`, `audio`, `pEngine` | Воспроизводимый звук, группа или загруженные данные и движок, которому принадлежит звук. |
| `volume_0_to_1`, `pitch` | Линейная громкость cute_sound и множитель высоты тона/скорости воспроизведения. |
| `volumeBeg`, `volumeEnd` | Начальная и конечная линейная громкость перехода; −1 в miniaudio выбирает текущую громкость. |
| `fadeLengthInFrames`, `absoluteGlobalTimeInFrames`, `pCursor`, `pLength` | Длительность/момент и позиции, выраженные в PCM-кадрах. |
| `fadeLengthInMilliseconds`, `absoluteGlobalTimeInMilliseconds` | Длительность перехода или момент начала в миллисекундах. |
| `fade_in_time`, `fade_out_time`, `time_in_seconds` | Времена cute_sound задаются в секундах. |
| `flags`, `pFilePath`, `pDataSource`, `pConfig` | Режим создания звука, файл/источник и настройки. |

- [`audio\cs_get_channel_count`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L519)
- [`audio\cs_get_context_ptr`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L531)
- [`audio\cs_get_global_context`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L542)
- [`audio\cs_get_global_user_allocator_context`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L553)
- [`audio\cs_get_sample_count`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L564)
- [`audio\cs_get_sample_rate`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L576)
- [`audio\cs_music_crossfade`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L653)
- [`audio\cs_music_get_time`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L666)
- [`audio\cs_music_pause`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L677)
- [`audio\cs_music_play`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L688)
- [`audio\cs_music_resume`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L701)
- [`audio\cs_music_set_loop`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L712)
- [`audio\cs_music_set_pitch`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L724)
- [`audio\cs_music_set_time`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L736)
- [`audio\cs_music_set_volume`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L748)
- [`audio\cs_music_stop`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L760)
- [`audio\cs_music_switch_to`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L772)
- [`audio\cs_play_sound`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L812)
- [`audio\cs_set_context_ptr`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L853)
- [`audio\cs_set_global_context`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L865)
- [`audio\cs_set_global_pause`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L889)
- [`audio\cs_set_global_user_allocator_context`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L901)
- [`audio\cs_set_global_volume`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L913)
- [`audio\cs_set_playing_sounds_volume`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L925)
- [`audio\cs_sound_get_is_looped`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L948)
- [`audio\cs_sound_get_is_paused`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L960)
- [`audio\cs_sound_get_pitch`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L984)
- [`audio\cs_sound_get_time`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L996)
- [`audio\cs_sound_get_volume`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L1008)
- [`audio\cs_sound_is_active`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L1020)
- [`audio\cs_sound_params_default`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L1032)
- [`audio\cs_sound_set_is_looped`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L1043)
- [`audio\cs_sound_set_is_paused`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L1056)
- [`audio\cs_sound_set_pitch`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L1082)
- [`audio\cs_sound_set_time`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L1095)
- [`audio\cs_sound_set_volume`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L1108)
- [`audio\cs_sound_stop`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L1121)
- [`audio\cs_stop_all_playing_sounds`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L1133)
- [`audio\ma_sound_at_end`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18070)
- [`audio\ma_sound_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18082)
- [`audio\ma_sound_config_init_2`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18093)
- [`audio\ma_sound_get_current_fade_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18132)
- [`audio\ma_sound_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18144)
- [`audio\ma_sound_get_cursor_in_seconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18157)
- [`audio\ma_sound_get_data_format`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18170)
- [`audio\ma_sound_get_data_source`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18187)
- [`audio\ma_sound_get_engine`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18247)
- [`audio\ma_sound_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18259)
- [`audio\ma_sound_get_length_in_seconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18272)
- [`audio\ma_sound_get_max_distance`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18297)
- [`audio\ma_sound_get_max_gain`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18309)
- [`audio\ma_sound_get_min_distance`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18321)
- [`audio\ma_sound_get_min_gain`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18333)
- [`audio\ma_sound_get_pitch`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18381)
- [`audio\ma_sound_get_rolloff`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18417)
- [`audio\ma_sound_get_time_in_milliseconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18429)
- [`audio\ma_sound_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18441)
- [`audio\ma_sound_get_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18465)
- [`audio\ma_sound_group_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18477)
- [`audio\ma_sound_group_config_init_2`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18488)
- [`audio\ma_sound_group_get_current_fade_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18527)
- [`audio\ma_sound_group_get_engine`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18587)
- [`audio\ma_sound_group_get_max_distance`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18611)
- [`audio\ma_sound_group_get_max_gain`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18623)
- [`audio\ma_sound_group_get_min_distance`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18635)
- [`audio\ma_sound_group_get_min_gain`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18647)
- [`audio\ma_sound_group_get_pitch`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18695)
- [`audio\ma_sound_group_get_rolloff`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18731)
- [`audio\ma_sound_group_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18743)
- [`audio\ma_sound_group_get_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18767)
- [`audio\ma_sound_group_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18779)
- [`audio\ma_sound_group_init_ex`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18794)
- [`audio\ma_sound_group_is_playing`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18808)
- [`audio\ma_sound_group_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18901)
- [`audio\ma_sound_group_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18916)
- [`audio\ma_sound_group_set_max_distance`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18931)
- [`audio\ma_sound_group_set_max_gain`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18944)
- [`audio\ma_sound_group_set_min_distance`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18957)
- [`audio\ma_sound_group_set_min_gain`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L18970)
- [`audio\ma_sound_group_set_pitch`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19022)
- [`audio\ma_sound_group_set_rolloff`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19063)
- [`audio\ma_sound_group_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19089)
- [`audio\ma_sound_group_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19102)
- [`audio\ma_sound_group_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19115)
- [`audio\ma_sound_group_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19128)
- [`audio\ma_sound_group_set_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19156)
- [`audio\ma_sound_group_start`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19169)
- [`audio\ma_sound_group_stop`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19181)
- [`audio\ma_sound_group_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19193)
- [`audio\ma_sound_init_copy`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19205)
- [`audio\ma_sound_init_ex`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19221)
- [`audio\ma_sound_init_from_data_source`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19235)
- [`audio\ma_sound_init_from_file`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19251)
- [`audio\ma_sound_init_from_file_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19268)
- [`audio\ma_sound_is_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19285)
- [`audio\ma_sound_is_playing`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19297)
- [`audio\ma_sound_reset_fade`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19321)
- [`audio\ma_sound_reset_start_time`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19333)
- [`audio\ma_sound_reset_stop_time`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19345)
- [`audio\ma_sound_reset_stop_time_and_fade`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19357)
- [`audio\ma_sound_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19369)
- [`audio\ma_sound_seek_to_second`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19382)
- [`audio\ma_sound_set_end_callback`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19464)
- [`audio\ma_sound_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19478)
- [`audio\ma_sound_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19493)
- [`audio\ma_sound_set_fade_start_in_milliseconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19508)
- [`audio\ma_sound_set_fade_start_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19524)
- [`audio\ma_sound_set_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19540)
- [`audio\ma_sound_set_max_distance`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19553)
- [`audio\ma_sound_set_max_gain`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19566)
- [`audio\ma_sound_set_min_distance`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19579)
- [`audio\ma_sound_set_min_gain`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19592)
- [`audio\ma_sound_set_pitch`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19644)
- [`audio\ma_sound_set_rolloff`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19685)
- [`audio\ma_sound_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19711)
- [`audio\ma_sound_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19724)
- [`audio\ma_sound_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19737)
- [`audio\ma_sound_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19750)
- [`audio\ma_sound_set_stop_time_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19763)
- [`audio\ma_sound_set_stop_time_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19777)
- [`audio\ma_sound_set_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19806)
- [`audio\ma_sound_start`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19819)
- [`audio\ma_sound_stop`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19831)
- [`audio\ma_sound_stop_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19843)
- [`audio\ma_sound_stop_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19856)
- [`audio\ma_sound_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L19869)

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
