# Чтение и декодирование

Чтение и декодирование — библиотеки cute_sound, dr_flac, dr_mp3, dr_wav, miniaudio, minimp3 и SDL 3.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Группа: `audio`.

Декодер получает сжатые байты из памяти, файла или методов чтения и записывает PCM в выходной буфер. Число возвращённых кадров показывает фактически полученный объём; следующее чтение продолжает работу с состоянием того же декодера.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| dr_flac | [Справка](../../docs/core_catalog/bindings/media_dr_flac.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_dr_flac.lm3) | Декодирование FLAC из явных потоков или памяти. |
| dr_mp3 | [Справка](../../docs/core_catalog/bindings/media_dr_mp3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_dr_mp3.lm3) | Декодирование MPEG-аудиокадров с явным состоянием декодера и PCM-буфером вызывающего. |
| dr_wav | [Справка](../../docs/core_catalog/bindings/media_dr_wav.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_dr_wav.lm3) | Чтение и запись WAV и преобразование упакованных отсчётов независимо от порядка байтов платформы. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Создание аудиоустройств и обработка PCM с явным владением. |
| minimp3 | [Справка](../../docs/core_catalog/bindings/media_minimp3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_minimp3.lm3) | Обнаружение и декодирование MPEG-аудио из явных буферов памяти или потоков. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-decoding"></a>
## Чтение и декодирование


<a id="family-audio-decoder"></a>
### Общий интерфейс декодирования

- `audio\ma_decoding_backend_config_init`
- `audio\ma_decode_file`
- `audio\ma_decode_from_vfs`
- `audio\ma_decode_memory`
- `audio\ma_decoder_config_init`
- `audio\ma_decoder_config_init_default`
- `audio\ma_decoder_get_available_frames`
- `audio\ma_decoder_get_cursor_in_pcm_frames`
- `audio\ma_decoder_get_data_format`
- `audio\ma_decoder_get_length_in_pcm_frames`
- `audio\ma_decoder_init`
- `audio\ma_decoder_init_file`
- `audio\ma_decoder_init_file_w`
- `audio\ma_decoder_init_memory`
- `audio\ma_decoder_init_vfs`
- `audio\ma_decoder_init_vfs_w`
- `audio\ma_decoder_read_pcm_frames`
- `audio\ma_decoder_seek_to_pcm_frame`
- `audio\ma_decoder_uninit`


<a id="family-audio-wav"></a>
### Данные WAV

- `audio\SDL_LoadWAV` — Загрузить WAV-файл по пути.
- `audio\SDL_LoadWAV_IO` — Загрузить аудиоданные WAVE-файла в память.
- `audio\cs_load_wav` — Загрузить WAV-файл с диска или из памяти.
- `audio\cs_load_wav_rw`
- `audio\cs_read_mem_wav`
- `audio\drwav_open_and_read_pcm_frames_f32`
- `audio\drwav_open_and_read_pcm_frames_s16`
- `audio\drwav_open_and_read_pcm_frames_s32`
- `audio\drwav_open_file_and_read_pcm_frames_f32`
- `audio\drwav_open_file_and_read_pcm_frames_f32_w`
- `audio\drwav_open_file_and_read_pcm_frames_s16`
- `audio\drwav_open_file_and_read_pcm_frames_s16_w`
- `audio\drwav_open_file_and_read_pcm_frames_s32`
- `audio\drwav_open_file_and_read_pcm_frames_s32_w`
- `audio\drwav_open_memory_and_read_pcm_frames_f32`
- `audio\drwav_open_memory_and_read_pcm_frames_s16`
- `audio\drwav_open_memory_and_read_pcm_frames_s32`
- `audio\drwav_read_pcm_frames`
- `audio\drwav_read_pcm_frames_be`
- `audio\drwav_read_pcm_frames_f32`
- `audio\drwav_read_pcm_frames_f32be`
- `audio\drwav_read_pcm_frames_f32le`
- `audio\drwav_read_pcm_frames_le`
- `audio\drwav_read_pcm_frames_s16`
- `audio\drwav_read_pcm_frames_s16be`
- `audio\drwav_read_pcm_frames_s16le`
- `audio\drwav_read_pcm_frames_s32`
- `audio\drwav_read_pcm_frames_s32be`
- `audio\drwav_read_pcm_frames_s32le`
- `audio\drwav_read_raw`


<a id="family-audio-ogg"></a>
### Данные Ogg

- `audio\cs_load_ogg`
- `audio\cs_load_ogg_rw`
- `audio\cs_read_mem_ogg`


<a id="family-audio-flac"></a>
### Данные FLAC

- `audio\drflac_close`
- `audio\drflac_free`
- `audio\drflac_init_cuesheet_track_iterator`
- `audio\drflac_init_vorbis_comment_iterator`
- `audio\drflac_next_cuesheet_track`
- `audio\drflac_next_vorbis_comment`
- `audio\drflac_open`
- `audio\drflac_open_and_read_pcm_frames_f32`
- `audio\drflac_open_and_read_pcm_frames_s16`
- `audio\drflac_open_and_read_pcm_frames_s32`
- `audio\drflac_open_file`
- `audio\drflac_open_file_and_read_pcm_frames_f32`
- `audio\drflac_open_file_and_read_pcm_frames_s16`
- `audio\drflac_open_file_and_read_pcm_frames_s32`
- `audio\drflac_open_file_w`
- `audio\drflac_open_file_with_metadata`
- `audio\drflac_open_file_with_metadata_w`
- `audio\drflac_open_memory`
- `audio\drflac_open_memory_and_read_pcm_frames_f32`
- `audio\drflac_open_memory_and_read_pcm_frames_s16`
- `audio\drflac_open_memory_and_read_pcm_frames_s32`
- `audio\drflac_open_memory_with_metadata`
- `audio\drflac_open_relaxed`
- `audio\drflac_open_with_metadata`
- `audio\drflac_open_with_metadata_relaxed`
- `audio\drflac_read_pcm_frames_f32`
- `audio\drflac_read_pcm_frames_s16`
- `audio\drflac_read_pcm_frames_s32`
- `audio\drflac_seek_to_pcm_frame`
- `audio\drflac_version`
- `audio\drflac_version_string`

<a id="example-capi_f08afdc52770e901"></a>
#### Пример: `audio\drflac_seek_to_pcm_frame`

Возврат к PCM-кадру 0 после чтения одного кадра из корректного FLAC в памяти.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_dr_flac\capi_f08afdc52770e901(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `pFlac` | Живой `drflac`, открытый на полном буфере с возможностью перемещения и не менее чем двумя PCM-кадрами, после успешного чтения ровно одного PCM-кадра. |
| `pcmFrameIndex` | `0` — Перейти к первому PCM-кадру. |

Условия примера:

- Сохраняйте буфер закодированных данных, обеспечьте декодеру возможность перемещения и закройте его через `drflac_close`.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/media_dr_flac.help.lmx#L53) · [Тест на LMX](../../docs/core_catalog/bindings/media_dr_flac.help.lmx#L75)


<a id="family-audio-mp3"></a>
### Данные MPEG Audio

- `audio\drmp3_bind_seek_table`
- `audio\drmp3_calculate_seek_points`
- `audio\drmp3_free`
- `audio\drmp3_get_mp3_and_pcm_frame_count`
- `audio\drmp3_get_mp3_frame_count`
- `audio\drmp3_get_pcm_frame_count`
- `audio\drmp3_init`
- `audio\drmp3_init_file`
- `audio\drmp3_init_file_w`
- `audio\drmp3_init_file_with_metadata`
- `audio\drmp3_init_file_with_metadata_w`
- `audio\drmp3_init_memory`
- `audio\drmp3_init_memory_with_metadata`
- `audio\drmp3_malloc`
- `audio\drmp3_open_and_read_pcm_frames_f32`
- `audio\drmp3_open_and_read_pcm_frames_s16`
- `audio\drmp3_open_file_and_read_pcm_frames_f32`
- `audio\drmp3_open_file_and_read_pcm_frames_s16`
- `audio\drmp3_open_memory_and_read_pcm_frames_f32`
- `audio\drmp3_open_memory_and_read_pcm_frames_s16`
- `audio\drmp3_read_pcm_frames_f32`
- `audio\drmp3_read_pcm_frames_s16`
- `audio\drmp3_seek_to_pcm_frame`
- `audio\drmp3_uninit`
- `audio\drmp3_version`
- `audio\drmp3_version_string`
- `audio\drmp3dec_decode_frame`
- `audio\drmp3dec_f32_to_s16`
- `audio\drmp3dec_init`
- `audio\mp3dec_decode_frame`
- `audio\mp3dec_detect`
- `audio\mp3dec_detect_buf`
- `audio\mp3dec_detect_cb`
- `audio\mp3dec_detect_w`
- `audio\mp3dec_ex_close`
- `audio\mp3dec_ex_open`
- `audio\mp3dec_ex_open_buf`
- `audio\mp3dec_ex_open_cb`
- `audio\mp3dec_ex_open_w`
- `audio\mp3dec_ex_read`
- `audio\mp3dec_ex_read_frame`
- `audio\mp3dec_ex_seek`
- `audio\mp3dec_f32_to_s16`
- `audio\mp3dec_init`
- `audio\mp3dec_iterate`
- `audio\mp3dec_iterate_buf`
- `audio\mp3dec_iterate_cb`
- `audio\mp3dec_iterate_w`
- `audio\mp3dec_load`
- `audio\mp3dec_load_buf`
- `audio\mp3dec_load_cb`
- `audio\mp3dec_load_w`

<a id="example-capi_decf731eafcbadf0"></a>
#### Пример: `audio\drmp3dec_decode_frame`

Буфер из 16 нулевых байтов не содержит MPEG-аудиокадра и даёт ноль PCM-кадров.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_dr_mp3\capi_decf731eafcbadf0(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `dec` | Доступный для записи `drmp3dec`, инициализированный через `drmp3dec_init` до вызова. |
| `mp3` | Ровно 16 доступных для чтения нулевых байтов. |
| `mp3_bytes` | `16` — Фактическая длина входа. |
| `pcm` | Доступный для записи PCM-буфер, достаточный для `DRMP3_MAX_SAMPLES_PER_FRAME` в настроенном представлении отсчётов. |
| `info` | Доступный для записи `drmp3dec_frame_info`, установленный в контрольное состояние. |

В проверке примера ожидается: `0`.

[Пример на LMX](../../docs/core_catalog/bindings/media_dr_mp3.help.lmx#L61) · [Тест на LMX](../../docs/core_catalog/bindings/media_dr_mp3.help.lmx#L83)

<a id="example-capi_7e39e65659d399ff"></a>
#### Пример: `audio\mp3dec_detect_buf`

Шестнадцать нулевых байтов не содержат ни ID3-тега, ни корректного MPEG-аудиокадра.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_minimp3\capi_7e39e65659d399ff(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `buf` | Ровно 16 доступных для чтения нулевых байтов. |
| `buf_size` | `16` — Фактическое число байтов. |

В проверке примера ожидается: `-4`.

[Пример на LMX](../../docs/core_catalog/bindings/media_minimp3.help.lmx#L47) · [Тест на LMX](../../docs/core_catalog/bindings/media_minimp3.help.lmx#L64)


<a id="family-audio-buffer"></a>
### Буферы PCM

- `audio\ma_audio_buffer_read_pcm_frames`
- `audio\ma_audio_buffer_ref_read_pcm_frames`


<a id="family-audio-source"></a>
### Общий интерфейс источника

- `audio\ma_data_source_read_pcm_frames`


<a id="family-audio-resource"></a>
### Управление ресурсами

- `audio\ma_resource_manager_data_buffer_read_pcm_frames`
- `audio\ma_resource_manager_data_source_read_pcm_frames`
- `audio\ma_resource_manager_data_stream_read_pcm_frames`
- `audio\ma_resource_manager_register_decoded_data`
- `audio\ma_resource_manager_register_decoded_data_w`


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
