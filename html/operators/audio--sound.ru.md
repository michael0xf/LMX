# Воспроизведение и управление звуком

Воспроизведение и управление звуком — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Объект звука связывает источник с воспроизведением. После загрузки можно задать громкость, повторение и позицию, запустить звук и менять параметры во время проигрывания. Затухание и отложенный запуск используют время движка или PCM-кадры выбранного интерфейса.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L1028) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L48473) | Создание аудиоустройств и обработка PCM с явным владением. |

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

- [`audio\cs_get_channel_count`](../../docs/core_catalog/bindings/audio.lm2#L69775)
- [`audio\cs_get_context_ptr`](../../docs/core_catalog/bindings/audio.lm2#L69776)
- [`audio\cs_get_global_context`](../../docs/core_catalog/bindings/audio.lm2#L69777)
- [`audio\cs_get_global_user_allocator_context`](../../docs/core_catalog/bindings/audio.lm2#L69778)
- [`audio\cs_get_sample_count`](../../docs/core_catalog/bindings/audio.lm2#L69779)
- [`audio\cs_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L69780)
- [`audio\cs_music_crossfade`](../../docs/core_catalog/bindings/audio.lm2#L69786)
- [`audio\cs_music_get_time`](../../docs/core_catalog/bindings/audio.lm2#L69787)
- [`audio\cs_music_pause`](../../docs/core_catalog/bindings/audio.lm2#L69788)
- [`audio\cs_music_play`](../../docs/core_catalog/bindings/audio.lm2#L69789)
- [`audio\cs_music_resume`](../../docs/core_catalog/bindings/audio.lm2#L69790)
- [`audio\cs_music_set_loop`](../../docs/core_catalog/bindings/audio.lm2#L69791)
- [`audio\cs_music_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L69792)
- [`audio\cs_music_set_time`](../../docs/core_catalog/bindings/audio.lm2#L69793)
- [`audio\cs_music_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L69794)
- [`audio\cs_music_stop`](../../docs/core_catalog/bindings/audio.lm2#L69795)
- [`audio\cs_music_switch_to`](../../docs/core_catalog/bindings/audio.lm2#L69796)
- [`audio\cs_play_sound`](../../docs/core_catalog/bindings/audio.lm2#L69799)
- [`audio\cs_set_context_ptr`](../../docs/core_catalog/bindings/audio.lm2#L69802)
- [`audio\cs_set_global_context`](../../docs/core_catalog/bindings/audio.lm2#L69803)
- [`audio\cs_set_global_pause`](../../docs/core_catalog/bindings/audio.lm2#L69805)
- [`audio\cs_set_global_user_allocator_context`](../../docs/core_catalog/bindings/audio.lm2#L69806)
- [`audio\cs_set_global_volume`](../../docs/core_catalog/bindings/audio.lm2#L69807)
- [`audio\cs_set_playing_sounds_volume`](../../docs/core_catalog/bindings/audio.lm2#L69808)
- [`audio\cs_sound_get_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L69810)
- [`audio\cs_sound_get_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L69811)
- [`audio\cs_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L69813)
- [`audio\cs_sound_get_time`](../../docs/core_catalog/bindings/audio.lm2#L69814)
- [`audio\cs_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L69815)
- [`audio\cs_sound_is_active`](../../docs/core_catalog/bindings/audio.lm2#L69816)
- [`audio\cs_sound_params_default`](../../docs/core_catalog/bindings/audio.lm2#L69817)
- [`audio\cs_sound_set_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L69818)
- [`audio\cs_sound_set_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L69819)
- [`audio\cs_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L69821)
- [`audio\cs_sound_set_time`](../../docs/core_catalog/bindings/audio.lm2#L69822)
- [`audio\cs_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L69823)
- [`audio\cs_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L69824)
- [`audio\cs_stop_all_playing_sounds`](../../docs/core_catalog/bindings/audio.lm2#L69825)
- [`audio\ma_sound_at_end`](../../docs/core_catalog/bindings/audio.lm2#L70691)
- [`audio\ma_sound_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70692)
- [`audio\ma_sound_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L70693)
- [`audio\ma_sound_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L70696)
- [`audio\ma_sound_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70697)
- [`audio\ma_sound_get_cursor_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L70698)
- [`audio\ma_sound_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L70699)
- [`audio\ma_sound_get_data_source`](../../docs/core_catalog/bindings/audio.lm2#L70700)
- [`audio\ma_sound_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L70705)
- [`audio\ma_sound_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70706)
- [`audio\ma_sound_get_length_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L70707)
- [`audio\ma_sound_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L70709)
- [`audio\ma_sound_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L70710)
- [`audio\ma_sound_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L70711)
- [`audio\ma_sound_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L70712)
- [`audio\ma_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L70716)
- [`audio\ma_sound_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L70719)
- [`audio\ma_sound_get_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70720)
- [`audio\ma_sound_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70721)
- [`audio\ma_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L70723)
- [`audio\ma_sound_group_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70724)
- [`audio\ma_sound_group_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L70725)
- [`audio\ma_sound_group_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L70728)
- [`audio\ma_sound_group_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L70733)
- [`audio\ma_sound_group_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L70735)
- [`audio\ma_sound_group_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L70736)
- [`audio\ma_sound_group_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L70737)
- [`audio\ma_sound_group_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L70738)
- [`audio\ma_sound_group_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L70742)
- [`audio\ma_sound_group_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L70745)
- [`audio\ma_sound_group_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70746)
- [`audio\ma_sound_group_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L70748)
- [`audio\ma_sound_group_init`](../../docs/core_catalog/bindings/audio.lm2#L70749)
- [`audio\ma_sound_group_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L70750)
- [`audio\ma_sound_group_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L70751)
- [`audio\ma_sound_group_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70758)
- [`audio\ma_sound_group_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70759)
- [`audio\ma_sound_group_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L70760)
- [`audio\ma_sound_group_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L70761)
- [`audio\ma_sound_group_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L70762)
- [`audio\ma_sound_group_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L70763)
- [`audio\ma_sound_group_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L70767)
- [`audio\ma_sound_group_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L70770)
- [`audio\ma_sound_group_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70772)
- [`audio\ma_sound_group_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70773)
- [`audio\ma_sound_group_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70774)
- [`audio\ma_sound_group_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70775)
- [`audio\ma_sound_group_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L70777)
- [`audio\ma_sound_group_start`](../../docs/core_catalog/bindings/audio.lm2#L70778)
- [`audio\ma_sound_group_stop`](../../docs/core_catalog/bindings/audio.lm2#L70779)
- [`audio\ma_sound_group_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70780)
- [`audio\ma_sound_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L70781)
- [`audio\ma_sound_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L70782)
- [`audio\ma_sound_init_from_data_source`](../../docs/core_catalog/bindings/audio.lm2#L70783)
- [`audio\ma_sound_init_from_file`](../../docs/core_catalog/bindings/audio.lm2#L70784)
- [`audio\ma_sound_init_from_file_w`](../../docs/core_catalog/bindings/audio.lm2#L70785)
- [`audio\ma_sound_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L70786)
- [`audio\ma_sound_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L70787)
- [`audio\ma_sound_reset_fade`](../../docs/core_catalog/bindings/audio.lm2#L70789)
- [`audio\ma_sound_reset_start_time`](../../docs/core_catalog/bindings/audio.lm2#L70790)
- [`audio\ma_sound_reset_stop_time`](../../docs/core_catalog/bindings/audio.lm2#L70791)
- [`audio\ma_sound_reset_stop_time_and_fade`](../../docs/core_catalog/bindings/audio.lm2#L70792)
- [`audio\ma_sound_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L70793)
- [`audio\ma_sound_seek_to_second`](../../docs/core_catalog/bindings/audio.lm2#L70794)
- [`audio\ma_sound_set_end_callback`](../../docs/core_catalog/bindings/audio.lm2#L70800)
- [`audio\ma_sound_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70801)
- [`audio\ma_sound_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70802)
- [`audio\ma_sound_set_fade_start_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70803)
- [`audio\ma_sound_set_fade_start_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70804)
- [`audio\ma_sound_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L70805)
- [`audio\ma_sound_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L70806)
- [`audio\ma_sound_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L70807)
- [`audio\ma_sound_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L70808)
- [`audio\ma_sound_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L70809)
- [`audio\ma_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L70813)
- [`audio\ma_sound_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L70816)
- [`audio\ma_sound_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70818)
- [`audio\ma_sound_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70819)
- [`audio\ma_sound_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70820)
- [`audio\ma_sound_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70821)
- [`audio\ma_sound_set_stop_time_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70822)
- [`audio\ma_sound_set_stop_time_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70823)
- [`audio\ma_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L70825)
- [`audio\ma_sound_start`](../../docs/core_catalog/bindings/audio.lm2#L70826)
- [`audio\ma_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L70827)
- [`audio\ma_sound_stop_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70828)
- [`audio\ma_sound_stop_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70829)
- [`audio\ma_sound_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70830)

<a id="example-capi_148441c4effa8003"></a>
### Пример: `audio\cs_get_channel_count`

Чтение числа каналов подготовленного монофонического PCM-источника.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: audio\cute_sound\prepared\cs_get_channel_count(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `audio` | Живой `cs_audio_source_t`, загруженный из корректного монофонического PCM WAV; источник содержит один канал. |

Условия примера:

- Подготовьте монофонический источник поддерживаемым загрузчиком, сохраняйте его до завершения запроса и освободите соответствующей функцией. Воспроизведение на устройстве не требуется.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx#L62)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
