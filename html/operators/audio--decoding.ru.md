# Чтение и декодирование

Чтение и декодирование — библиотеки cute_sound, dr_flac, dr_mp3, dr_wav, miniaudio, minimp3 и SDL 3.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `pDecoder`, `pConfig` | Состояние декодера и выбранные настройки выходного PCM. |
| `pFilePath`, `pVFS`, `pData`, `dataSize` | Файл либо закодированные байты в памяти; `dataSize` — размер в байтах. |
| `preferredFormat`, `outputFormat`, `outputChannels`, `outputSampleRate` | Желаемый формат, число каналов и частота выхода в Hz. |
| `ppPCMFramesOut`, `pFrameCountOut` | Выделенный буфер всего декодированного PCM и число PCM-кадров в нём. |
| `pAvailableFrames`, `pCursor`, `pFormat`, `pChannels`, `pSampleRate`, `pChannelMap`, `channelMapCap` | Места для текущих свойств декодера; позиция и остаток — в PCM-кадрах, `channelMapCap` — вместимость карты каналов. |

- [`audio\ma_decoding_backend_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11254)
- [`audio\ma_decode_file`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10997)
- [`audio\ma_decode_from_vfs`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11012)
- [`audio\ma_decode_memory`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11028)
- [`audio\ma_decoder_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11044)
- [`audio\ma_decoder_config_init_default`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11058)
- [`audio\ma_decoder_get_available_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11069)
- [`audio\ma_decoder_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11082)
- [`audio\ma_decoder_get_data_format`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11095)
- [`audio\ma_decoder_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11112)
- [`audio\ma_decoder_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11125)
- [`audio\ma_decoder_init_file`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11141)
- [`audio\ma_decoder_init_file_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11155)
- [`audio\ma_decoder_init_memory`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11169)
- [`audio\ma_decoder_init_vfs`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11184)
- [`audio\ma_decoder_init_vfs_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11199)
- [`audio\ma_decoder_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11214)
- [`audio\ma_decoder_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11229)
- [`audio\ma_decoder_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11242)


<a id="family-audio-wav"></a>
### Данные WAV

| Аргументы | Назначение и использование |
| --- | --- |
| `pWav`, `framesToRead`, `pBufferOut` | Открытый WAV, запрошенное число PCM-кадров и выходной буфер, достаточный для всех каналов. |
| `filename`, `path`, `data`, `dataSize`, `src` | Файл, закодированный WAV в памяти или поток SDL; `dataSize` — размер в байтах. |
| `channelsOut`, `sampleRateOut`, `totalFrameCountOut` | Выходные свойства: число каналов, частота в Hz и общее число PCM-кадров. |
| `spec`, `audio_buf`, `audio_len` | SDL возвращает формат, выделенный PCM-буфер и его размер в байтах. |
| `onRead`, `onSeek`, `onTell`, `pUserData`, `pAllocationCallbacks` | Callback ввода и управления памятью; пользовательские данные передаются callback. |

- [`audio\SDL_LoadWAV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51600) — Загрузить WAV-файл по пути.
- [`audio\SDL_LoadWAV_IO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51615) — Загрузить аудиоданные WAVE-файла в память.
- [`audio\cs_load_wav`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L627) — Загрузить WAV-файл с диска или из памяти.
- [`audio\cs_load_wav_rw`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L640)
- [`audio\cs_read_mem_wav`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L839)
- [`audio\drwav_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1580)
- [`audio\drwav_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1599)
- [`audio\drwav_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1618)
- [`audio\drwav_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1637)
- [`audio\drwav_open_file_and_read_pcm_frames_f32_w`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1653)
- [`audio\drwav_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1669)
- [`audio\drwav_open_file_and_read_pcm_frames_s16_w`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1685)
- [`audio\drwav_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1701)
- [`audio\drwav_open_file_and_read_pcm_frames_s32_w`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1717)
- [`audio\drwav_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1733)
- [`audio\drwav_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1750)
- [`audio\drwav_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1767)
- [`audio\drwav_read_pcm_frames`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1784)
- [`audio\drwav_read_pcm_frames_be`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1798)
- [`audio\drwav_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1812)
- [`audio\drwav_read_pcm_frames_f32be`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1826)
- [`audio\drwav_read_pcm_frames_f32le`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1840)
- [`audio\drwav_read_pcm_frames_le`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1854)
- [`audio\drwav_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1868)
- [`audio\drwav_read_pcm_frames_s16be`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1882)
- [`audio\drwav_read_pcm_frames_s16le`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1896)
- [`audio\drwav_read_pcm_frames_s32`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1910)
- [`audio\drwav_read_pcm_frames_s32be`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1924)
- [`audio\drwav_read_pcm_frames_s32le`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1938)
- [`audio\drwav_read_raw`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1952)


<a id="family-audio-ogg"></a>
### Данные Ogg

| Аргументы | Назначение и использование |
| --- | --- |
| `path`, `rw`, `memory`, `size` | Источник Ogg: файл, поток SDL либо буфер `memory` размером `size` байтов. |
| `err` | Место для сообщения об ошибке; успешный вызов возвращает загруженные аудиоданные. |

- [`audio\cs_load_ogg`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L601)
- [`audio\cs_load_ogg_rw`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L614)
- [`audio\cs_read_mem_ogg`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L825)


<a id="family-audio-flac"></a>
### Данные FLAC

| Аргументы | Назначение и использование |
| --- | --- |
| `pFlac` | Открытый декодер FLAC с текущей позицией. |
| `pFileName`, `filename`, `data`, `pData`, `dataSize` | Имя файла либо закодированный буфер и его размер в байтах. |
| `framesToRead`, `pBufferOut` | Число запрошенных PCM-кадров и выходной буфер для всех каналов. |
| `channels`, `sampleRate`, `totalPCMFrameCount` | При полном декодировании — выходные число каналов, частота в Hz и число PCM-кадров. |
| `onRead`, `onSeek`, `onTell`, `onMeta`, `pUserData` | Callback чтения, позиционирования и метаданных; `pUserData` передаётся им. |
| `pAllocationCallbacks` | Функции выделения/освобождения памяти декодера и результатов. |

- [`audio\drflac_close`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L288)
- [`audio\drflac_free`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L300)
- [`audio\drflac_init_cuesheet_track_iterator`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L313)
- [`audio\drflac_init_vorbis_comment_iterator`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L327)
- [`audio\drflac_next_cuesheet_track`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L341)
- [`audio\drflac_next_vorbis_comment`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L354)
- [`audio\drflac_open`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L367)
- [`audio\drflac_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L383)
- [`audio\drflac_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L402)
- [`audio\drflac_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L421)
- [`audio\drflac_open_file`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L440)
- [`audio\drflac_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L453)
- [`audio\drflac_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L469)
- [`audio\drflac_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L485)
- [`audio\drflac_open_file_w`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L501)
- [`audio\drflac_open_file_with_metadata`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L514)
- [`audio\drflac_open_file_with_metadata_w`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L529)
- [`audio\drflac_open_memory`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L544)
- [`audio\drflac_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L558)
- [`audio\drflac_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L575)
- [`audio\drflac_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L592)
- [`audio\drflac_open_memory_with_metadata`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L609)
- [`audio\drflac_open_relaxed`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L625)
- [`audio\drflac_open_with_metadata`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L642)
- [`audio\drflac_open_with_metadata_relaxed`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L659)
- [`audio\drflac_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L677)
- [`audio\drflac_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L691)
- [`audio\drflac_read_pcm_frames_s32`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L705)
- [`audio\drflac_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L719)
- [`audio\drflac_version`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L732)
- [`audio\drflac_version_string`](../../docs/core_catalog/bindings/media_dr_flac.lm3#L746)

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

| Аргументы | Назначение и использование |
| --- | --- |
| `pMP3`, `dec` | Состояние декодера dr_mp3 либо minimp3. |
| `pFilePath`, `file_name`, `pData`, `dataSize`, `buf`, `buf_size` | Файл или буфер закодированных MPEG-данных; размеры буферов задаются в байтах. |
| `pConfig`, `info`, `pTotalFrameCount` | Выходной формат dr_mp3, сведения о кадре minimp3 и число PCM-кадров полного результата. |
| `pBufferOut`, `framesToRead`, `pcm`, `samples` | Выходные PCM-данные; `framesToRead` считает кадры всех каналов, а `samples` в `mp3dec_ex_read` — отдельные отсчёты. |
| `onRead`, `onSeek`, `onTell`, `onMeta`, `io`, `callback`, `progress_cb`, `pUserData`, `user_data` | Callback ввода, метаданных или прогресса с пользовательскими данными. |
| `flags`, `pAllocationCallbacks` | Режим декодирования и функции управления памятью. |

- [`audio\drmp3_bind_seek_table`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L270)
- [`audio\drmp3_calculate_seek_points`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L284)
- [`audio\drmp3_free`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L298)
- [`audio\drmp3_get_mp3_and_pcm_frame_count`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L311)
- [`audio\drmp3_get_mp3_frame_count`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L325)
- [`audio\drmp3_get_pcm_frame_count`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L337)
- [`audio\drmp3_init`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L349)
- [`audio\drmp3_init_file`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L367)
- [`audio\drmp3_init_file_w`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L381)
- [`audio\drmp3_init_file_with_metadata`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L395)
- [`audio\drmp3_init_file_with_metadata_w`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L411)
- [`audio\drmp3_init_memory`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L427)
- [`audio\drmp3_init_memory_with_metadata`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L442)
- [`audio\drmp3_malloc`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L459)
- [`audio\drmp3_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L472)
- [`audio\drmp3_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L490)
- [`audio\drmp3_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L508)
- [`audio\drmp3_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L523)
- [`audio\drmp3_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L538)
- [`audio\drmp3_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L554)
- [`audio\drmp3_read_pcm_frames_f32`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L570)
- [`audio\drmp3_read_pcm_frames_s16`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L584)
- [`audio\drmp3_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L598)
- [`audio\drmp3_uninit`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L611)
- [`audio\drmp3_version`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L623)
- [`audio\drmp3_version_string`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L637)
- [`audio\drmp3dec_decode_frame`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L648)
- [`audio\drmp3dec_f32_to_s16`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L664)
- [`audio\drmp3dec_init`](../../docs/core_catalog/bindings/media_dr_mp3.lm3#L678)
- [`audio\mp3dec_decode_frame`](../../docs/core_catalog/bindings/media_minimp3.lm3#L216)
- [`audio\mp3dec_detect`](../../docs/core_catalog/bindings/media_minimp3.lm3#L232)
- [`audio\mp3dec_detect_buf`](../../docs/core_catalog/bindings/media_minimp3.lm3#L244)
- [`audio\mp3dec_detect_cb`](../../docs/core_catalog/bindings/media_minimp3.lm3#L257)
- [`audio\mp3dec_detect_w`](../../docs/core_catalog/bindings/media_minimp3.lm3#L271)
- [`audio\mp3dec_ex_close`](../../docs/core_catalog/bindings/media_minimp3.lm3#L283)
- [`audio\mp3dec_ex_open`](../../docs/core_catalog/bindings/media_minimp3.lm3#L295)
- [`audio\mp3dec_ex_open_buf`](../../docs/core_catalog/bindings/media_minimp3.lm3#L309)
- [`audio\mp3dec_ex_open_cb`](../../docs/core_catalog/bindings/media_minimp3.lm3#L324)
- [`audio\mp3dec_ex_open_w`](../../docs/core_catalog/bindings/media_minimp3.lm3#L338)
- [`audio\mp3dec_ex_read`](../../docs/core_catalog/bindings/media_minimp3.lm3#L352)
- [`audio\mp3dec_ex_read_frame`](../../docs/core_catalog/bindings/media_minimp3.lm3#L366)
- [`audio\mp3dec_ex_seek`](../../docs/core_catalog/bindings/media_minimp3.lm3#L381)
- [`audio\mp3dec_f32_to_s16`](../../docs/core_catalog/bindings/media_minimp3.lm3#L394)
- [`audio\mp3dec_init`](../../docs/core_catalog/bindings/media_minimp3.lm3#L408)
- [`audio\mp3dec_iterate`](../../docs/core_catalog/bindings/media_minimp3.lm3#L420)
- [`audio\mp3dec_iterate_buf`](../../docs/core_catalog/bindings/media_minimp3.lm3#L434)
- [`audio\mp3dec_iterate_cb`](../../docs/core_catalog/bindings/media_minimp3.lm3#L449)
- [`audio\mp3dec_iterate_w`](../../docs/core_catalog/bindings/media_minimp3.lm3#L465)
- [`audio\mp3dec_load`](../../docs/core_catalog/bindings/media_minimp3.lm3#L479)
- [`audio\mp3dec_load_buf`](../../docs/core_catalog/bindings/media_minimp3.lm3#L495)
- [`audio\mp3dec_load_cb`](../../docs/core_catalog/bindings/media_minimp3.lm3#L512)
- [`audio\mp3dec_load_w`](../../docs/core_catalog/bindings/media_minimp3.lm3#L530)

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

| Аргументы | Назначение и использование |
| --- | --- |
| `pAudioBuffer`, `pAudioBufferRef` | Источник PCM и его текущая позиция чтения. |
| `pFramesOut`, `frameCount` | Выходной буфер, запрошенные PCM-кадры и фактически прочитанное число кадров. |
| `loop` | Разрешает продолжить чтение с начала буфера при достижении конца. |

- [`audio\ma_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8807)
- [`audio\ma_audio_buffer_ref_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8903)


<a id="family-audio-source"></a>
### Общий интерфейс источника

| Аргументы | Назначение и использование |
| --- | --- |
| `pDataSource` | Источник PCM и его текущая позиция чтения. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Выходной буфер, запрошенные PCM-кадры и фактически прочитанное число кадров. |

- [`audio\ma_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10836)


<a id="family-audio-resource"></a>
### Управление ресурсами

| Аргументы | Назначение и использование |
| --- | --- |
| `pDataBuffer`, `pDataSource`, `pDataStream` | Источник PCM и его текущая позиция чтения. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Выходной буфер, запрошенные PCM-кадры и фактически прочитанное число кадров. |
| `pResourceManager`, `pName`, `pData`, `format`, `channels`, `sampleRate` | При регистрации PCM задаются менеджер, имя, данные, формат, каналы и частота в Hz. |

- [`audio\ma_resource_manager_data_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17197)
- [`audio\ma_resource_manager_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17401)
- [`audio\ma_resource_manager_data_stream_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17580)
- [`audio\ma_resource_manager_register_decoded_data`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17744)
- [`audio\ma_resource_manager_register_decoded_data_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17762)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
