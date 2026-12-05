# Чтение и декодирование

Чтение и декодирование — библиотеки cute_sound, dr_flac, dr_mp3, dr_wav, miniaudio, minimp3 и SDL 3.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Группа: `audio`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx) |
| dr_flac | [Справка](../../docs/core_catalog/bindings/media_dr_flac.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_dr_flac.lm3) | [Каталог](../../docs/core_catalog/catalog/media_dr_flac.lmx) |
| dr_mp3 | [Справка](../../docs/core_catalog/bindings/media_dr_mp3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_dr_mp3.lm3) | [Каталог](../../docs/core_catalog/catalog/media_dr_mp3.lmx) |
| dr_wav | [Справка](../../docs/core_catalog/bindings/media_dr_wav.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_dr_wav.lm3) | [Каталог](../../docs/core_catalog/catalog/media_dr_wav.lmx) |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_miniaudio.lm3) | [Каталог](../../docs/core_catalog/catalog/media_miniaudio.lmx) |
| minimp3 | [Справка](../../docs/core_catalog/bindings/media_minimp3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_minimp3.lm3) | [Каталог](../../docs/core_catalog/catalog/media_minimp3.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

<a id="purpose-decoding"></a>
## Чтение и декодирование

- [`audio\SDL_LoadWAV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5572) — Загрузить WAV-файл по пути.
- [`audio\SDL_LoadWAV_IO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5573) — Загрузить аудиоданные WAVE-файла в память.
- [`audio\cs_load_ogg`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L79)
- [`audio\cs_load_ogg_rw`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L80)
- [`audio\cs_load_wav`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L81) — Загрузить WAV-файл с диска или из памяти.
- [`audio\cs_load_wav_rw`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L82)
- [`audio\cs_read_mem_ogg`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L150)
- [`audio\cs_read_mem_wav`](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx#L151)
- [`audio\drflac_close`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L230)
- [`audio\drflac_free`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L244)
- [`audio\drflac_init_cuesheet_track_iterator`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L247)
- [`audio\drflac_init_vorbis_comment_iterator`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L248)
- [`audio\drflac_next_cuesheet_track`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L250)
- [`audio\drflac_next_vorbis_comment`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L251)
- [`audio\drflac_open`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L264)
- [`audio\drflac_open_and_read_pcm_frames_f32`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L265)
- [`audio\drflac_open_and_read_pcm_frames_s16`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L266)
- [`audio\drflac_open_and_read_pcm_frames_s32`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L267)
- [`audio\drflac_open_file`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L268)
- [`audio\drflac_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L269)
- [`audio\drflac_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L270)
- [`audio\drflac_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L271)
- [`audio\drflac_open_file_w`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L272)
- [`audio\drflac_open_file_with_metadata`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L273)
- [`audio\drflac_open_file_with_metadata_w`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L274)
- [`audio\drflac_open_memory`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L275)
- [`audio\drflac_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L276)
- [`audio\drflac_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L277)
- [`audio\drflac_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L278)
- [`audio\drflac_open_memory_with_metadata`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L279)
- [`audio\drflac_open_relaxed`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L280)
- [`audio\drflac_open_with_metadata`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L281)
- [`audio\drflac_open_with_metadata_relaxed`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L283)
- [`audio\drflac_read_pcm_frames_f32`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L284)
- [`audio\drflac_read_pcm_frames_s16`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L308)
- [`audio\drflac_read_pcm_frames_s32`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L332)
- [`audio\drflac_seek_to_pcm_frame`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L359)
- [`audio\drflac_version`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L361)
- [`audio\drflac_version_string`](../../docs/core_catalog/catalog/media_dr_flac.lmx#L362)
- [`audio\drmp3_bind_seek_table`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L161)
- [`audio\drmp3_calculate_seek_points`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L164)
- [`audio\drmp3_free`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L175)
- [`audio\drmp3_get_mp3_and_pcm_frame_count`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L178)
- [`audio\drmp3_get_mp3_frame_count`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L179)
- [`audio\drmp3_get_pcm_frame_count`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L180)
- [`audio\drmp3_init`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L192)
- [`audio\drmp3_init_file`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L193)
- [`audio\drmp3_init_file_w`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L194)
- [`audio\drmp3_init_file_with_metadata`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L195)
- [`audio\drmp3_init_file_with_metadata_w`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L196)
- [`audio\drmp3_init_memory`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L198)
- [`audio\drmp3_init_memory_with_metadata`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L199)
- [`audio\drmp3_malloc`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L200)
- [`audio\drmp3_open_and_read_pcm_frames_f32`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L204)
- [`audio\drmp3_open_and_read_pcm_frames_s16`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L205)
- [`audio\drmp3_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L206)
- [`audio\drmp3_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L207)
- [`audio\drmp3_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L208)
- [`audio\drmp3_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L209)
- [`audio\drmp3_read_pcm_frames_f32`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L210)
- [`audio\drmp3_read_pcm_frames_s16`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L212)
- [`audio\drmp3_seek_to_pcm_frame`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L220)
- [`audio\drmp3_uninit`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L225)
- [`audio\drmp3_version`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L226)
- [`audio\drmp3_version_string`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L227)
- [`audio\drmp3dec_decode_frame`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L236)
- [`audio\drmp3dec_f32_to_s16`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L237)
- [`audio\drmp3dec_init`](../../docs/core_catalog/catalog/media_dr_mp3.lmx#L238)
- [`audio\drwav_open_and_read_pcm_frames_f32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L251)
- [`audio\drwav_open_and_read_pcm_frames_s16`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L252)
- [`audio\drwav_open_and_read_pcm_frames_s32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L253)
- [`audio\drwav_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L254)
- [`audio\drwav_open_file_and_read_pcm_frames_f32_w`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L255)
- [`audio\drwav_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L256)
- [`audio\drwav_open_file_and_read_pcm_frames_s16_w`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L257)
- [`audio\drwav_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L258)
- [`audio\drwav_open_file_and_read_pcm_frames_s32_w`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L259)
- [`audio\drwav_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L260)
- [`audio\drwav_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L261)
- [`audio\drwav_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L262)
- [`audio\drwav_read_pcm_frames`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L265)
- [`audio\drwav_read_pcm_frames_be`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L266)
- [`audio\drwav_read_pcm_frames_f32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L267)
- [`audio\drwav_read_pcm_frames_f32be`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L273)
- [`audio\drwav_read_pcm_frames_f32le`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L274)
- [`audio\drwav_read_pcm_frames_le`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L275)
- [`audio\drwav_read_pcm_frames_s16`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L276)
- [`audio\drwav_read_pcm_frames_s16be`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L283)
- [`audio\drwav_read_pcm_frames_s16le`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L284)
- [`audio\drwav_read_pcm_frames_s32`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L285)
- [`audio\drwav_read_pcm_frames_s32be`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L291)
- [`audio\drwav_read_pcm_frames_s32le`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L292)
- [`audio\drwav_read_raw`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L294)
- [`audio\ma_audio_buffer_read_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1183)
- [`audio\ma_audio_buffer_ref_read_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1195)
- [`audio\ma_data_source_read_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1553)
- [`audio\ma_decode_file`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1569)
- [`audio\ma_decode_from_vfs`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1570)
- [`audio\ma_decode_memory`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1571)
- [`audio\ma_decoder_config_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1593)
- [`audio\ma_decoder_config_init_default`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1595)
- [`audio\ma_decoder_get_available_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1596)
- [`audio\ma_decoder_get_cursor_in_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1597)
- [`audio\ma_decoder_get_data_format`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1598)
- [`audio\ma_decoder_get_length_in_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1599)
- [`audio\ma_decoder_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1600)
- [`audio\ma_decoder_init_file`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1606)
- [`audio\ma_decoder_init_file_w`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1607)
- [`audio\ma_decoder_init_memory`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1616)
- [`audio\ma_decoder_init_vfs`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1621)
- [`audio\ma_decoder_init_vfs_w`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1622)
- [`audio\ma_decoder_read_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1635)
- [`audio\ma_decoder_seek_to_pcm_frame`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1639)
- [`audio\ma_decoder_uninit`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1642)
- [`audio\ma_paged_audio_buffer_read_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3214)
- [`audio\ma_resource_manager_data_buffer_read_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3531)
- [`audio\ma_resource_manager_data_source_read_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3550)
- [`audio\ma_resource_manager_data_stream_read_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3577)
- [`audio\ma_resource_manager_register_decoded_data`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3612)
- [`audio\ma_resource_manager_register_decoded_data_w`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3614)
- [`audio\mp3dec_decode_frame`](../../docs/core_catalog/catalog/media_minimp3.lmx#L156)
- [`audio\mp3dec_detect`](../../docs/core_catalog/catalog/media_minimp3.lmx#L157)
- [`audio\mp3dec_detect_buf`](../../docs/core_catalog/catalog/media_minimp3.lmx#L158)
- [`audio\mp3dec_detect_cb`](../../docs/core_catalog/catalog/media_minimp3.lmx#L159)
- [`audio\mp3dec_detect_w`](../../docs/core_catalog/catalog/media_minimp3.lmx#L161)
- [`audio\mp3dec_ex_close`](../../docs/core_catalog/catalog/media_minimp3.lmx#L162)
- [`audio\mp3dec_ex_open`](../../docs/core_catalog/catalog/media_minimp3.lmx#L163)
- [`audio\mp3dec_ex_open_buf`](../../docs/core_catalog/catalog/media_minimp3.lmx#L164)
- [`audio\mp3dec_ex_open_cb`](../../docs/core_catalog/catalog/media_minimp3.lmx#L165)
- [`audio\mp3dec_ex_open_w`](../../docs/core_catalog/catalog/media_minimp3.lmx#L167)
- [`audio\mp3dec_ex_read`](../../docs/core_catalog/catalog/media_minimp3.lmx#L168)
- [`audio\mp3dec_ex_read_frame`](../../docs/core_catalog/catalog/media_minimp3.lmx#L169)
- [`audio\mp3dec_ex_seek`](../../docs/core_catalog/catalog/media_minimp3.lmx#L170)
- [`audio\mp3dec_f32_to_s16`](../../docs/core_catalog/catalog/media_minimp3.lmx#L171)
- [`audio\mp3dec_init`](../../docs/core_catalog/catalog/media_minimp3.lmx#L173)
- [`audio\mp3dec_iterate`](../../docs/core_catalog/catalog/media_minimp3.lmx#L174)
- [`audio\mp3dec_iterate_buf`](../../docs/core_catalog/catalog/media_minimp3.lmx#L175)
- [`audio\mp3dec_iterate_cb`](../../docs/core_catalog/catalog/media_minimp3.lmx#L176)
- [`audio\mp3dec_iterate_w`](../../docs/core_catalog/catalog/media_minimp3.lmx#L178)
- [`audio\mp3dec_load`](../../docs/core_catalog/catalog/media_minimp3.lmx#L179)
- [`audio\mp3dec_load_buf`](../../docs/core_catalog/catalog/media_minimp3.lmx#L180)
- [`audio\mp3dec_load_cb`](../../docs/core_catalog/catalog/media_minimp3.lmx#L181)
- [`audio\mp3dec_load_w`](../../docs/core_catalog/catalog/media_minimp3.lmx#L184)

<a id="example-capi_f08afdc52770e901"></a>
### Пример: `audio\drflac_seek_to_pcm_frame`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/media_dr_flac.help.lmx)

<a id="example-capi_decf731eafcbadf0"></a>
### Пример: `audio\drmp3dec_decode_frame`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/media_dr_mp3.help.lmx)

<a id="example-capi_7e39e65659d399ff"></a>
### Пример: `audio\mp3dec_detect_buf`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/media_minimp3.help.lmx)

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
