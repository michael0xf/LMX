# miniaudio — miniaudio/miniaudio.h: ma_sound_group_get_doppler_factor … ma_waveform_uninit

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Группа: `audio`.

<a id="library-media-miniaudio"></a>
## miniaudio

Создание аудиоустройств и обработка PCM с явным владением. Скалярное преобразование усиления не требует аудиоустройства.

[Справка библиотеки](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/media_miniaudio.lm3) · [Каталог операций](../../docs/core_catalog/catalog/media_miniaudio.lmx)

### Пример

Нулю децибел соответствует линейное усиление амплитуды 1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_miniaudio\capi_9a2f8cee60c4d8f0(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `gain` | `0.0` — Gain in decibels. |

В проверке примера ожидается: `1.0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/media_miniaudio.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`audio\ma_sound_group_get_doppler_factor`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11533) | `MA_API float ma_sound_group_get_doppler_factor ( const ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_get_engine`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11493) | `MA_API ma_engine * ma_sound_group_get_engine ( const ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_get_listener_index`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11508) | `MA_API ma_uint32 ma_sound_group_get_listener_index ( const ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_get_max_distance`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11529) | `MA_API float ma_sound_group_get_max_distance ( const ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_get_max_gain`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11525) | `MA_API float ma_sound_group_get_max_gain ( const ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_get_min_distance`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11527) | `MA_API float ma_sound_group_get_min_distance ( const ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_get_min_gain`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11523) | `MA_API float ma_sound_group_get_min_gain ( const ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_get_pan`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11499) | `MA_API float ma_sound_group_get_pan ( const ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_get_pan_mode`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11501) | `MA_API ma_pan_mode ma_sound_group_get_pan_mode ( const ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_get_pinned_listener_index`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11507) | `MA_API ma_uint32 ma_sound_group_get_pinned_listener_index ( const ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_get_pitch`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11503) | `MA_API float ma_sound_group_get_pitch ( const ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_get_position`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11511) | `MA_API ma_vec3f ma_sound_group_get_position ( const ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_get_positioning`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11519) | `MA_API ma_positioning ma_sound_group_get_positioning ( const ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_get_rolloff`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11521) | `MA_API float ma_sound_group_get_rolloff ( const ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_get_time_in_pcm_frames`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11544) | `MA_API ma_uint64 ma_sound_group_get_time_in_pcm_frames ( const ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_get_velocity`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11515) | `MA_API ma_vec3f ma_sound_group_get_velocity ( const ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_get_volume`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11497) | `MA_API float ma_sound_group_get_volume ( const ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_init`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11490) | `MA_API ma_result ma_sound_group_init ( ma_engine * pEngine , ma_uint32 flags , ma_sound_group * pParentGroup , ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_init_ex`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11491) | `MA_API ma_result ma_sound_group_init_ex ( ma_engine * pEngine , const ma_sound_group_config * pConfig , ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_is_playing`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11543) | `MA_API ma_bool32 ma_sound_group_is_playing ( const ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_is_spatialization_enabled`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11505) | `MA_API ma_bool32 ma_sound_group_is_spatialization_enabled ( const ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_set_attenuation_model`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11516) | `MA_API void ma_sound_group_set_attenuation_model ( ma_sound_group * pGroup , ma_attenuation_model attenuationModel )` |
| [`audio\ma_sound_group_set_cone`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11530) | `MA_API void ma_sound_group_set_cone ( ma_sound_group * pGroup , float innerAngleInRadians , float outerAngleInRadians , float outerGain )` |
| [`audio\ma_sound_group_set_direction`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11512) | `MA_API void ma_sound_group_set_direction ( ma_sound_group * pGroup , float x , float y , float z )` |
| [`audio\ma_sound_group_set_directional_attenuation_factor`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11534) | `MA_API void ma_sound_group_set_directional_attenuation_factor ( ma_sound_group * pGroup , float directionalAttenuationFactor )` |
| [`audio\ma_sound_group_set_doppler_factor`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11532) | `MA_API void ma_sound_group_set_doppler_factor ( ma_sound_group * pGroup , float dopplerFactor )` |
| [`audio\ma_sound_group_set_fade_in_milliseconds`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11537) | `MA_API void ma_sound_group_set_fade_in_milliseconds ( ma_sound_group * pGroup , float volumeBeg , float volumeEnd , ma_uint64 fadeLengthInMilliseconds )` |
| [`audio\ma_sound_group_set_fade_in_pcm_frames`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11536) | `MA_API void ma_sound_group_set_fade_in_pcm_frames ( ma_sound_group * pGroup , float volumeBeg , float volumeEnd , ma_uint64 fadeLengthInFrames )` |
| [`audio\ma_sound_group_set_max_distance`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11528) | `MA_API void ma_sound_group_set_max_distance ( ma_sound_group * pGroup , float maxDistance )` |
| [`audio\ma_sound_group_set_max_gain`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11524) | `MA_API void ma_sound_group_set_max_gain ( ma_sound_group * pGroup , float maxGain )` |
| [`audio\ma_sound_group_set_min_distance`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11526) | `MA_API void ma_sound_group_set_min_distance ( ma_sound_group * pGroup , float minDistance )` |
| [`audio\ma_sound_group_set_min_gain`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11522) | `MA_API void ma_sound_group_set_min_gain ( ma_sound_group * pGroup , float minGain )` |
| [`audio\ma_sound_group_set_pan`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11498) | `MA_API void ma_sound_group_set_pan ( ma_sound_group * pGroup , float pan )` |
| [`audio\ma_sound_group_set_pan_mode`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11500) | `MA_API void ma_sound_group_set_pan_mode ( ma_sound_group * pGroup , ma_pan_mode panMode )` |
| [`audio\ma_sound_group_set_pinned_listener_index`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11506) | `MA_API void ma_sound_group_set_pinned_listener_index ( ma_sound_group * pGroup , ma_uint32 listenerIndex )` |
| [`audio\ma_sound_group_set_pitch`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11502) | `MA_API void ma_sound_group_set_pitch ( ma_sound_group * pGroup , float pitch )` |
| [`audio\ma_sound_group_set_position`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11510) | `MA_API void ma_sound_group_set_position ( ma_sound_group * pGroup , float x , float y , float z )` |
| [`audio\ma_sound_group_set_positioning`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11518) | `MA_API void ma_sound_group_set_positioning ( ma_sound_group * pGroup , ma_positioning positioning )` |
| [`audio\ma_sound_group_set_rolloff`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11520) | `MA_API void ma_sound_group_set_rolloff ( ma_sound_group * pGroup , float rolloff )` |
| [`audio\ma_sound_group_set_spatialization_enabled`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11504) | `MA_API void ma_sound_group_set_spatialization_enabled ( ma_sound_group * pGroup , ma_bool32 enabled )` |
| [`audio\ma_sound_group_set_start_time_in_milliseconds`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11540) | `MA_API void ma_sound_group_set_start_time_in_milliseconds ( ma_sound_group * pGroup , ma_uint64 absoluteGlobalTimeInMilliseconds )` |
| [`audio\ma_sound_group_set_start_time_in_pcm_frames`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11539) | `MA_API void ma_sound_group_set_start_time_in_pcm_frames ( ma_sound_group * pGroup , ma_uint64 absoluteGlobalTimeInFrames )` |
| [`audio\ma_sound_group_set_stop_time_in_milliseconds`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11542) | `MA_API void ma_sound_group_set_stop_time_in_milliseconds ( ma_sound_group * pGroup , ma_uint64 absoluteGlobalTimeInMilliseconds )` |
| [`audio\ma_sound_group_set_stop_time_in_pcm_frames`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11541) | `MA_API void ma_sound_group_set_stop_time_in_pcm_frames ( ma_sound_group * pGroup , ma_uint64 absoluteGlobalTimeInFrames )` |
| [`audio\ma_sound_group_set_velocity`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11514) | `MA_API void ma_sound_group_set_velocity ( ma_sound_group * pGroup , float x , float y , float z )` |
| [`audio\ma_sound_group_set_volume`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11496) | `MA_API void ma_sound_group_set_volume ( ma_sound_group * pGroup , float volume )` |
| [`audio\ma_sound_group_start`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11494) | `MA_API ma_result ma_sound_group_start ( ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_stop`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11495) | `MA_API ma_result ma_sound_group_stop ( ma_sound_group * pGroup )` |
| [`audio\ma_sound_group_uninit`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11492) | `MA_API void ma_sound_group_uninit ( ma_sound_group * pGroup )` |
| [`audio\ma_sound_init_copy`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11409) | `MA_API ma_result ma_sound_init_copy ( ma_engine * pEngine , const ma_sound * pExistingSound , ma_uint32 flags , ma_sound_group * pGroup , ma_sound * pSound )` |
| [`audio\ma_sound_init_ex`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11412) | `MA_API ma_result ma_sound_init_ex ( ma_engine * pEngine , const ma_sound_config * pConfig , ma_sound * pSound )` |
| [`audio\ma_sound_init_from_data_source`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11411) | `MA_API ma_result ma_sound_init_from_data_source ( ma_engine * pEngine , ma_data_source * pDataSource , ma_uint32 flags , ma_sound_group * pGroup , ma_sound * pSound )` |
| [`audio\ma_sound_init_from_file`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11407) | `MA_API ma_result ma_sound_init_from_file ( ma_engine * pEngine , const char * pFilePath , ma_uint32 flags , ma_sound_group * pGroup , ma_fence * pDoneFence , ma_sound * pSound )` |
| [`audio\ma_sound_init_from_file_w`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11408) | `MA_API ma_result ma_sound_init_from_file_w ( ma_engine * pEngine , const wchar_t * pFilePath , ma_uint32 flags , ma_sound_group * pGroup , ma_fence * pDoneFence , ma_sound * pSound )` |
| [`audio\ma_sound_is_looping`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11479) | `MA_API ma_bool32 ma_sound_is_looping ( const ma_sound * pSound )` |
| [`audio\ma_sound_is_playing`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11475) | `MA_API ma_bool32 ma_sound_is_playing ( const ma_sound * pSound )` |
| [`audio\ma_sound_is_spatialization_enabled`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11433) | `MA_API ma_bool32 ma_sound_is_spatialization_enabled ( const ma_sound * pSound )` |
| [`audio\ma_sound_reset_fade`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11422) | `MA_API void ma_sound_reset_fade ( ma_sound * pSound )` |
| [`audio\ma_sound_reset_start_time`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11420) | `MA_API void ma_sound_reset_start_time ( ma_sound * pSound )` |
| [`audio\ma_sound_reset_stop_time`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11421) | `MA_API void ma_sound_reset_stop_time ( ma_sound * pSound )` |
| [`audio\ma_sound_reset_stop_time_and_fade`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11423) | `MA_API void ma_sound_reset_stop_time_and_fade ( ma_sound * pSound )` |
| [`audio\ma_sound_seek_to_pcm_frame`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11481) | `MA_API ma_result ma_sound_seek_to_pcm_frame ( ma_sound * pSound , ma_uint64 frameIndex )` |
| [`audio\ma_sound_seek_to_second`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11482) | `MA_API ma_result ma_sound_seek_to_second ( ma_sound * pSound , float seekPointInSeconds )` |
| [`audio\ma_sound_set_attenuation_model`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11444) | `MA_API void ma_sound_set_attenuation_model ( ma_sound * pSound , ma_attenuation_model attenuationModel )` |
| [`audio\ma_sound_set_cone`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11458) | `MA_API void ma_sound_set_cone ( ma_sound * pSound , float innerAngleInRadians , float outerAngleInRadians , float outerGain )` |
| [`audio\ma_sound_set_direction`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11440) | `MA_API void ma_sound_set_direction ( ma_sound * pSound , float x , float y , float z )` |
| [`audio\ma_sound_set_directional_attenuation_factor`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11462) | `MA_API void ma_sound_set_directional_attenuation_factor ( ma_sound * pSound , float directionalAttenuationFactor )` |
| [`audio\ma_sound_set_doppler_factor`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11460) | `MA_API void ma_sound_set_doppler_factor ( ma_sound * pSound , float dopplerFactor )` |
| [`audio\ma_sound_set_end_callback`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11488) | `MA_API ma_result ma_sound_set_end_callback ( ma_sound * pSound , ma_sound_end_proc callback , void * pUserData )` |
| [`audio\ma_sound_set_fade_in_milliseconds`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11465) | `MA_API void ma_sound_set_fade_in_milliseconds ( ma_sound * pSound , float volumeBeg , float volumeEnd , ma_uint64 fadeLengthInMilliseconds )` |
| [`audio\ma_sound_set_fade_in_pcm_frames`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11464) | `MA_API void ma_sound_set_fade_in_pcm_frames ( ma_sound * pSound , float volumeBeg , float volumeEnd , ma_uint64 fadeLengthInFrames )` |
| [`audio\ma_sound_set_fade_start_in_milliseconds`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11467) | `MA_API void ma_sound_set_fade_start_in_milliseconds ( ma_sound * pSound , float volumeBeg , float volumeEnd , ma_uint64 fadeLengthInMilliseconds , ma_uint64 absoluteGlobalTimeInMilliseconds )` |
| [`audio\ma_sound_set_fade_start_in_pcm_frames`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11466) | `MA_API void ma_sound_set_fade_start_in_pcm_frames ( ma_sound * pSound , float volumeBeg , float volumeEnd , ma_uint64 fadeLengthInFrames , ma_uint64 absoluteGlobalTimeInFrames )` |
| [`audio\ma_sound_set_looping`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11478) | `MA_API void ma_sound_set_looping ( ma_sound * pSound , ma_bool32 isLooping )` |
| [`audio\ma_sound_set_max_distance`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11456) | `MA_API void ma_sound_set_max_distance ( ma_sound * pSound , float maxDistance )` |
| [`audio\ma_sound_set_max_gain`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11452) | `MA_API void ma_sound_set_max_gain ( ma_sound * pSound , float maxGain )` |
| [`audio\ma_sound_set_min_distance`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11454) | `MA_API void ma_sound_set_min_distance ( ma_sound * pSound , float minDistance )` |
| [`audio\ma_sound_set_min_gain`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11450) | `MA_API void ma_sound_set_min_gain ( ma_sound * pSound , float minGain )` |
| [`audio\ma_sound_set_pan`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11426) | `MA_API void ma_sound_set_pan ( ma_sound * pSound , float pan )` |
| [`audio\ma_sound_set_pan_mode`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11428) | `MA_API void ma_sound_set_pan_mode ( ma_sound * pSound , ma_pan_mode panMode )` |
| [`audio\ma_sound_set_pinned_listener_index`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11434) | `MA_API void ma_sound_set_pinned_listener_index ( ma_sound * pSound , ma_uint32 listenerIndex )` |
| [`audio\ma_sound_set_pitch`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11430) | `MA_API void ma_sound_set_pitch ( ma_sound * pSound , float pitch )` |
| [`audio\ma_sound_set_position`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11438) | `MA_API void ma_sound_set_position ( ma_sound * pSound , float x , float y , float z )` |
| [`audio\ma_sound_set_positioning`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11446) | `MA_API void ma_sound_set_positioning ( ma_sound * pSound , ma_positioning positioning )` |
| [`audio\ma_sound_set_rolloff`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11448) | `MA_API void ma_sound_set_rolloff ( ma_sound * pSound , float rolloff )` |
| [`audio\ma_sound_set_spatialization_enabled`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11432) | `MA_API void ma_sound_set_spatialization_enabled ( ma_sound * pSound , ma_bool32 enabled )` |
| [`audio\ma_sound_set_start_time_in_milliseconds`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11470) | `MA_API void ma_sound_set_start_time_in_milliseconds ( ma_sound * pSound , ma_uint64 absoluteGlobalTimeInMilliseconds )` |
| [`audio\ma_sound_set_start_time_in_pcm_frames`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11469) | `MA_API void ma_sound_set_start_time_in_pcm_frames ( ma_sound * pSound , ma_uint64 absoluteGlobalTimeInFrames )` |
| [`audio\ma_sound_set_stop_time_in_milliseconds`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11472) | `MA_API void ma_sound_set_stop_time_in_milliseconds ( ma_sound * pSound , ma_uint64 absoluteGlobalTimeInMilliseconds )` |
| [`audio\ma_sound_set_stop_time_in_pcm_frames`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11471) | `MA_API void ma_sound_set_stop_time_in_pcm_frames ( ma_sound * pSound , ma_uint64 absoluteGlobalTimeInFrames )` |
| [`audio\ma_sound_set_stop_time_with_fade_in_milliseconds`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11474) | `MA_API void ma_sound_set_stop_time_with_fade_in_milliseconds ( ma_sound * pSound , ma_uint64 stopAbsoluteGlobalTimeInMilliseconds , ma_uint64 fadeLengthInMilliseconds )` |
| [`audio\ma_sound_set_stop_time_with_fade_in_pcm_frames`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11473) | `MA_API void ma_sound_set_stop_time_with_fade_in_pcm_frames ( ma_sound * pSound , ma_uint64 stopAbsoluteGlobalTimeInFrames , ma_uint64 fadeLengthInFrames )` |
| [`audio\ma_sound_set_velocity`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11442) | `MA_API void ma_sound_set_velocity ( ma_sound * pSound , float x , float y , float z )` |
| [`audio\ma_sound_set_volume`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11424) | `MA_API void ma_sound_set_volume ( ma_sound * pSound , float volume )` |
| [`audio\ma_sound_start`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11416) | `MA_API ma_result ma_sound_start ( ma_sound * pSound )` |
| [`audio\ma_sound_stop`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11417) | `MA_API ma_result ma_sound_stop ( ma_sound * pSound )` |
| [`audio\ma_sound_stop_with_fade_in_milliseconds`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11419) | `MA_API ma_result ma_sound_stop_with_fade_in_milliseconds ( ma_sound * pSound , ma_uint64 fadeLengthInFrames )` |
| [`audio\ma_sound_stop_with_fade_in_pcm_frames`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11418) | `MA_API ma_result ma_sound_stop_with_fade_in_pcm_frames ( ma_sound * pSound , ma_uint64 fadeLengthInFrames )` |
| [`audio\ma_sound_uninit`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11413) | `MA_API void ma_sound_uninit ( ma_sound * pSound )` |
| [`audio\ma_spatializer_config_init`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5244) | `MA_API ma_spatializer_config ma_spatializer_config_init ( ma_uint32 channelsIn , ma_uint32 channelsOut )` |
| [`audio\ma_spatializer_get_attenuation_model`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5289) | `MA_API ma_attenuation_model ma_spatializer_get_attenuation_model ( const ma_spatializer * pSpatializer )` |
| [`audio\ma_spatializer_get_cone`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5303) | `MA_API void ma_spatializer_get_cone ( const ma_spatializer * pSpatializer , float * pInnerAngleInRadians , float * pOuterAngleInRadians , float * pOuterGain )` |
| [`audio\ma_spatializer_get_direction`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5311) | `MA_API ma_vec3f ma_spatializer_get_direction ( const ma_spatializer * pSpatializer )` |
| [`audio\ma_spatializer_get_directional_attenuation_factor`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5307) | `MA_API float ma_spatializer_get_directional_attenuation_factor ( const ma_spatializer * pSpatializer )` |
| [`audio\ma_spatializer_get_doppler_factor`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5305) | `MA_API float ma_spatializer_get_doppler_factor ( const ma_spatializer * pSpatializer )` |
| [`audio\ma_spatializer_get_heap_size`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5279) | `MA_API ma_result ma_spatializer_get_heap_size ( const ma_spatializer_config * pConfig , size_t * pHeapSizeInBytes )` |
| [`audio\ma_spatializer_get_input_channels`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5286) | `MA_API ma_uint32 ma_spatializer_get_input_channels ( const ma_spatializer * pSpatializer )` |
| [`audio\ma_spatializer_get_master_volume`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5285) | `MA_API ma_result ma_spatializer_get_master_volume ( const ma_spatializer * pSpatializer , float * pVolume )` |
| [`audio\ma_spatializer_get_max_distance`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5301) | `MA_API float ma_spatializer_get_max_distance ( const ma_spatializer * pSpatializer )` |
| [`audio\ma_spatializer_get_max_gain`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5297) | `MA_API float ma_spatializer_get_max_gain ( const ma_spatializer * pSpatializer )` |
| [`audio\ma_spatializer_get_min_distance`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5299) | `MA_API float ma_spatializer_get_min_distance ( const ma_spatializer * pSpatializer )` |
| [`audio\ma_spatializer_get_min_gain`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5295) | `MA_API float ma_spatializer_get_min_gain ( const ma_spatializer * pSpatializer )` |
| [`audio\ma_spatializer_get_output_channels`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5287) | `MA_API ma_uint32 ma_spatializer_get_output_channels ( const ma_spatializer * pSpatializer )` |
| [`audio\ma_spatializer_get_position`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5309) | `MA_API ma_vec3f ma_spatializer_get_position ( const ma_spatializer * pSpatializer )` |
| [`audio\ma_spatializer_get_positioning`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5291) | `MA_API ma_positioning ma_spatializer_get_positioning ( const ma_spatializer * pSpatializer )` |
| [`audio\ma_spatializer_get_relative_position_and_direction`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5314) | `MA_API void ma_spatializer_get_relative_position_and_direction ( const ma_spatializer * pSpatializer , const ma_spatializer_listener * pListener , ma_vec3f * pRelativePos , ma_vec3f * pRelativeDir )` |
| [`audio\ma_spatializer_get_rolloff`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5293) | `MA_API float ma_spatializer_get_rolloff ( const ma_spatializer * pSpatializer )` |
| [`audio\ma_spatializer_get_velocity`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5313) | `MA_API ma_vec3f ma_spatializer_get_velocity ( const ma_spatializer * pSpatializer )` |
| [`audio\ma_spatializer_init`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5281) | `MA_API ma_result ma_spatializer_init ( const ma_spatializer_config * pConfig , const ma_allocation_callbacks * pAllocationCallbacks , ma_spatializer * pSpatializer )` |
| [`audio\ma_spatializer_init_preallocated`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5280) | `MA_API ma_result ma_spatializer_init_preallocated ( const ma_spatializer_config * pConfig , void * pHeap , ma_spatializer * pSpatializer )` |
| [`audio\ma_spatializer_listener_config_init`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5185) | `MA_API ma_spatializer_listener_config ma_spatializer_listener_config_init ( ma_uint32 channelsOut )` |
| [`audio\ma_spatializer_listener_get_channel_map`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5205) | `MA_API ma_channel * ma_spatializer_listener_get_channel_map ( ma_spatializer_listener * pListener )` |
| [`audio\ma_spatializer_listener_get_cone`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5207) | `MA_API void ma_spatializer_listener_get_cone ( const ma_spatializer_listener * pListener , float * pInnerAngleInRadians , float * pOuterAngleInRadians , float * pOuterGain )` |
| [`audio\ma_spatializer_listener_get_direction`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5211) | `MA_API ma_vec3f ma_spatializer_listener_get_direction ( const ma_spatializer_listener * pListener )` |
| [`audio\ma_spatializer_listener_get_heap_size`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5201) | `MA_API ma_result ma_spatializer_listener_get_heap_size ( const ma_spatializer_listener_config * pConfig , size_t * pHeapSizeInBytes )` |
| [`audio\ma_spatializer_listener_get_position`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5209) | `MA_API ma_vec3f ma_spatializer_listener_get_position ( const ma_spatializer_listener * pListener )` |
| [`audio\ma_spatializer_listener_get_speed_of_sound`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5215) | `MA_API float ma_spatializer_listener_get_speed_of_sound ( const ma_spatializer_listener * pListener )` |
| [`audio\ma_spatializer_listener_get_velocity`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5213) | `MA_API ma_vec3f ma_spatializer_listener_get_velocity ( const ma_spatializer_listener * pListener )` |
| [`audio\ma_spatializer_listener_get_world_up`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5217) | `MA_API ma_vec3f ma_spatializer_listener_get_world_up ( const ma_spatializer_listener * pListener )` |
| [`audio\ma_spatializer_listener_init`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5203) | `MA_API ma_result ma_spatializer_listener_init ( const ma_spatializer_listener_config * pConfig , const ma_allocation_callbacks * pAllocationCallbacks , ma_spatializer_listener * pListener )` |
| [`audio\ma_spatializer_listener_init_preallocated`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5202) | `MA_API ma_result ma_spatializer_listener_init_preallocated ( const ma_spatializer_listener_config * pConfig , void * pHeap , ma_spatializer_listener * pListener )` |
| [`audio\ma_spatializer_listener_is_enabled`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5219) | `MA_API ma_bool32 ma_spatializer_listener_is_enabled ( const ma_spatializer_listener * pListener )` |
| [`audio\ma_spatializer_listener_set_cone`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5206) | `MA_API void ma_spatializer_listener_set_cone ( ma_spatializer_listener * pListener , float innerAngleInRadians , float outerAngleInRadians , float outerGain )` |
| [`audio\ma_spatializer_listener_set_direction`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5210) | `MA_API void ma_spatializer_listener_set_direction ( ma_spatializer_listener * pListener , float x , float y , float z )` |
| [`audio\ma_spatializer_listener_set_enabled`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5218) | `MA_API void ma_spatializer_listener_set_enabled ( ma_spatializer_listener * pListener , ma_bool32 isEnabled )` |
| [`audio\ma_spatializer_listener_set_position`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5208) | `MA_API void ma_spatializer_listener_set_position ( ma_spatializer_listener * pListener , float x , float y , float z )` |
| [`audio\ma_spatializer_listener_set_speed_of_sound`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5214) | `MA_API void ma_spatializer_listener_set_speed_of_sound ( ma_spatializer_listener * pListener , float speedOfSound )` |
| [`audio\ma_spatializer_listener_set_velocity`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5212) | `MA_API void ma_spatializer_listener_set_velocity ( ma_spatializer_listener * pListener , float x , float y , float z )` |
| [`audio\ma_spatializer_listener_set_world_up`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5216) | `MA_API void ma_spatializer_listener_set_world_up ( ma_spatializer_listener * pListener , float x , float y , float z )` |
| [`audio\ma_spatializer_listener_uninit`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5204) | `MA_API void ma_spatializer_listener_uninit ( ma_spatializer_listener * pListener , const ma_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\ma_spatializer_process_pcm_frames`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5283) | `MA_API ma_result ma_spatializer_process_pcm_frames ( ma_spatializer * pSpatializer , ma_spatializer_listener * pListener , void * pFramesOut , const void * pFramesIn , ma_uint64 frameCount )` |
| [`audio\ma_spatializer_set_attenuation_model`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5288) | `MA_API void ma_spatializer_set_attenuation_model ( ma_spatializer * pSpatializer , ma_attenuation_model attenuationModel )` |
| [`audio\ma_spatializer_set_cone`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5302) | `MA_API void ma_spatializer_set_cone ( ma_spatializer * pSpatializer , float innerAngleInRadians , float outerAngleInRadians , float outerGain )` |
| [`audio\ma_spatializer_set_direction`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5310) | `MA_API void ma_spatializer_set_direction ( ma_spatializer * pSpatializer , float x , float y , float z )` |
| [`audio\ma_spatializer_set_directional_attenuation_factor`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5306) | `MA_API void ma_spatializer_set_directional_attenuation_factor ( ma_spatializer * pSpatializer , float directionalAttenuationFactor )` |
| [`audio\ma_spatializer_set_doppler_factor`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5304) | `MA_API void ma_spatializer_set_doppler_factor ( ma_spatializer * pSpatializer , float dopplerFactor )` |
| [`audio\ma_spatializer_set_master_volume`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5284) | `MA_API ma_result ma_spatializer_set_master_volume ( ma_spatializer * pSpatializer , float volume )` |
| [`audio\ma_spatializer_set_max_distance`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5300) | `MA_API void ma_spatializer_set_max_distance ( ma_spatializer * pSpatializer , float maxDistance )` |
| [`audio\ma_spatializer_set_max_gain`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5296) | `MA_API void ma_spatializer_set_max_gain ( ma_spatializer * pSpatializer , float maxGain )` |
| [`audio\ma_spatializer_set_min_distance`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5298) | `MA_API void ma_spatializer_set_min_distance ( ma_spatializer * pSpatializer , float minDistance )` |
| [`audio\ma_spatializer_set_min_gain`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5294) | `MA_API void ma_spatializer_set_min_gain ( ma_spatializer * pSpatializer , float minGain )` |
| [`audio\ma_spatializer_set_position`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5308) | `MA_API void ma_spatializer_set_position ( ma_spatializer * pSpatializer , float x , float y , float z )` |
| [`audio\ma_spatializer_set_positioning`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5290) | `MA_API void ma_spatializer_set_positioning ( ma_spatializer * pSpatializer , ma_positioning positioning )` |
| [`audio\ma_spatializer_set_rolloff`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5292) | `MA_API void ma_spatializer_set_rolloff ( ma_spatializer * pSpatializer , float rolloff )` |
| [`audio\ma_spatializer_set_velocity`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5312) | `MA_API void ma_spatializer_set_velocity ( ma_spatializer * pSpatializer , float x , float y , float z )` |
| [`audio\ma_spatializer_uninit`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5282) | `MA_API void ma_spatializer_uninit ( ma_spatializer * pSpatializer , const ma_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\ma_spinlock_lock`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6189) | `MA_API ma_result ma_spinlock_lock ( volatile ma_spinlock * pSpinlock )` |
| [`audio\ma_spinlock_lock_noyield`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6194) | `MA_API ma_result ma_spinlock_lock_noyield ( volatile ma_spinlock * pSpinlock )` |
| [`audio\ma_spinlock_unlock`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6199) | `MA_API ma_result ma_spinlock_unlock ( volatile ma_spinlock * pSpinlock )` |
| [`audio\ma_splitter_node_config_init`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10900) | `MA_API ma_splitter_node_config ma_splitter_node_config_init ( ma_uint32 channels )` |
| [`audio\ma_splitter_node_init`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10908) | `MA_API ma_result ma_splitter_node_init ( ma_node_graph * pNodeGraph , const ma_splitter_node_config * pConfig , const ma_allocation_callbacks * pAllocationCallbacks , ma_splitter_node * pSplitterNode )` |
| [`audio\ma_splitter_node_uninit`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10909) | `MA_API void ma_splitter_node_uninit ( ma_splitter_node * pSplitterNode , const ma_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\ma_version`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4508) | `MA_API void ma_version ( ma_uint32 * pMajor , ma_uint32 * pMinor , ma_uint32 * pRevision )` |
| [`audio\ma_version_string`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4513) | `MA_API const char * ma_version_string ( void )` |
| [`audio\ma_vfs_close`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9913) | `MA_API ma_result ma_vfs_close ( ma_vfs * pVFS , ma_vfs_file file )` |
| [`audio\ma_vfs_info`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9918) | `MA_API ma_result ma_vfs_info ( ma_vfs * pVFS , ma_vfs_file file , ma_file_info * pInfo )` |
| [`audio\ma_vfs_open`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9911) | `MA_API ma_result ma_vfs_open ( ma_vfs * pVFS , const char * pFilePath , ma_uint32 openMode , ma_vfs_file * pFile )` |
| [`audio\ma_vfs_open_and_read_file`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9919) | `MA_API ma_result ma_vfs_open_and_read_file ( ma_vfs * pVFS , const char * pFilePath , void * * ppData , size_t * pSize , const ma_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\ma_vfs_open_w`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9912) | `MA_API ma_result ma_vfs_open_w ( ma_vfs * pVFS , const wchar_t * pFilePath , ma_uint32 openMode , ma_vfs_file * pFile )` |
| [`audio\ma_vfs_read`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9914) | `MA_API ma_result ma_vfs_read ( ma_vfs * pVFS , ma_vfs_file file , void * pDst , size_t sizeInBytes , size_t * pBytesRead )` |
| [`audio\ma_vfs_seek`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9916) | `MA_API ma_result ma_vfs_seek ( ma_vfs * pVFS , ma_vfs_file file , ma_int64 offset , ma_seek_origin origin )` |
| [`audio\ma_vfs_tell`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9917) | `MA_API ma_result ma_vfs_tell ( ma_vfs * pVFS , ma_vfs_file file , ma_int64 * pCursor )` |
| [`audio\ma_vfs_write`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9915) | `MA_API ma_result ma_vfs_write ( ma_vfs * pVFS , ma_vfs_file file , const void * pSrc , size_t sizeInBytes , size_t * pBytesWritten )` |
| [`audio\ma_volume_db_to_linear`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9856) | `MA_API float ma_volume_db_to_linear ( float gain )` |
| [`audio\ma_volume_linear_to_db`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9851) | `MA_API float ma_volume_linear_to_db ( float factor )` |
| [`audio\ma_waveform_config_init`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10209) | `MA_API ma_waveform_config ma_waveform_config_init ( ma_format format , ma_uint32 channels , ma_uint32 sampleRate , ma_waveform_type type , double amplitude , double frequency )` |
| [`audio\ma_waveform_init`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10219) | `MA_API ma_result ma_waveform_init ( const ma_waveform_config * pConfig , ma_waveform * pWaveform )` |
| [`audio\ma_waveform_read_pcm_frames`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10221) | `MA_API ma_result ma_waveform_read_pcm_frames ( ma_waveform * pWaveform , void * pFramesOut , ma_uint64 frameCount , ma_uint64 * pFramesRead )` |
| [`audio\ma_waveform_seek_to_pcm_frame`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10222) | `MA_API ma_result ma_waveform_seek_to_pcm_frame ( ma_waveform * pWaveform , ma_uint64 frameIndex )` |
| [`audio\ma_waveform_set_amplitude`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10223) | `MA_API ma_result ma_waveform_set_amplitude ( ma_waveform * pWaveform , double amplitude )` |
| [`audio\ma_waveform_set_frequency`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10224) | `MA_API ma_result ma_waveform_set_frequency ( ma_waveform * pWaveform , double frequency )` |
| [`audio\ma_waveform_set_sample_rate`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10226) | `MA_API ma_result ma_waveform_set_sample_rate ( ma_waveform * pWaveform , ma_uint32 sampleRate )` |
| [`audio\ma_waveform_set_type`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10225) | `MA_API ma_result ma_waveform_set_type ( ma_waveform * pWaveform , ma_waveform_type type )` |
| [`audio\ma_waveform_uninit`](../../third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10220) | `MA_API void ma_waveform_uninit ( ma_waveform * pWaveform )` |

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
