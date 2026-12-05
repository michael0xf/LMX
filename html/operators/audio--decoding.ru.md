# Чтение и декодирование

Чтение и декодирование — библиотеки cute_sound, dr_flac, dr_mp3, dr_wav, miniaudio, minimp3 и SDL 3.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Декодер получает сжатые байты из памяти, файла или методов чтения и записывает PCM в выходной буфер. Число возвращённых кадров показывает фактически полученный объём; следующее чтение продолжает работу с состоянием того же декодера.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L923) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| dr_flac | [Справка](../../docs/core_catalog/bindings/media_dr_flac.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L1848) | Декодирование FLAC из явных потоков или памяти. |
| dr_mp3 | [Справка](../../docs/core_catalog/bindings/media_dr_mp3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L2453) | Декодирование MPEG-аудиокадров с явным состоянием декодера и PCM-буфером вызывающего. |
| dr_wav | [Справка](../../docs/core_catalog/bindings/media_dr_wav.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L3026) | Чтение и запись WAV и преобразование упакованных отсчётов независимо от порядка байтов платформы. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L43170) | Создание аудиоустройств и обработка PCM с явным владением. |
| minimp3 | [Справка](../../docs/core_catalog/bindings/media_minimp3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L59287) | Обнаружение и декодирование MPEG-аудио из явных буферов памяти или потоков. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L61224) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`audio\ma_decoding_backend_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47637)
- [`audio\ma_decode_file`](../../docs/core_catalog/bindings/audio.lm2#L49614)
- [`audio\ma_decode_from_vfs`](../../docs/core_catalog/bindings/audio.lm2#L51267)
- [`audio\ma_decode_memory`](../../docs/core_catalog/bindings/audio.lm2#L47202)
- [`audio\ma_decoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47626)
- [`audio\ma_decoder_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L47320)
- [`audio\ma_decoder_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L49191)
- [`audio\ma_decoder_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49202)
- [`audio\ma_decoder_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L46584)
- [`audio\ma_decoder_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49213)
- [`audio\ma_decoder_init`](../../docs/core_catalog/bindings/audio.lm2#L43213)
- [`audio\ma_decoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L49579)
- [`audio\ma_decoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L49584)
- [`audio\ma_decoder_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L47216)
- [`audio\ma_decoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L51230)
- [`audio\ma_decoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L51235)
- [`audio\ma_decoder_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46955)
- [`audio\ma_decoder_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L44775)
- [`audio\ma_decoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49180)


<a id="family-audio-wav"></a>
### Данные WAV

| Аргументы | Назначение и использование |
| --- | --- |
| `pWav`, `framesToRead`, `pBufferOut` | Открытый WAV, запрошенное число PCM-кадров и выходной буфер, достаточный для всех каналов. |
| `filename`, `path`, `data`, `dataSize`, `src` | Файл, закодированный WAV в памяти или поток SDL; `dataSize` — размер в байтах. |
| `channelsOut`, `sampleRateOut`, `totalFrameCountOut` | Выходные свойства: число каналов, частота в Hz и общее число PCM-кадров. |
| `spec`, `audio_buf`, `audio_len` | SDL возвращает формат, выделенный PCM-буфер и его размер в байтах. |
| `onRead`, `onSeek`, `onTell`, `pUserData`, `pAllocationCallbacks` | Callback ввода и управления памятью; пользовательские данные передаются callback. |

- [`audio\LoadWAV`](../../docs/core_catalog/bindings/audio.lm2#L61592) — Загрузить WAV-файл по пути.
- [`audio\LoadWAV_IO`](../../docs/core_catalog/bindings/audio.lm2#L61344) — Загрузить аудиоданные WAVE-файла в память.
- [`audio\cs_load_wav`](../../docs/core_catalog/bindings/audio.lm2#L1354) — Загрузить WAV-файл с диска или из памяти.
- [`audio\cs_load_wav_rw`](../../docs/core_catalog/bindings/audio.lm2#L1328)
- [`audio\cs_read_mem_wav`](../../docs/core_catalog/bindings/audio.lm2#L1163)
- [`audio\drwav_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3039)
- [`audio\drwav_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3044)
- [`audio\drwav_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3049)
- [`audio\drwav_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3690)
- [`audio\drwav_open_file_and_read_pcm_frames_f32_w`](../../docs/core_catalog/bindings/audio.lm2#L3695)
- [`audio\drwav_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3700)
- [`audio\drwav_open_file_and_read_pcm_frames_s16_w`](../../docs/core_catalog/bindings/audio.lm2#L3705)
- [`audio\drwav_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3710)
- [`audio\drwav_open_file_and_read_pcm_frames_s32_w`](../../docs/core_catalog/bindings/audio.lm2#L3715)
- [`audio\drwav_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3592)
- [`audio\drwav_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3597)
- [`audio\drwav_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3602)
- [`audio\drwav_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3140)
- [`audio\drwav_read_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L3145)
- [`audio\drwav_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3150)
- [`audio\drwav_read_pcm_frames_f32be`](../../docs/core_catalog/bindings/audio.lm2#L3155)
- [`audio\drwav_read_pcm_frames_f32le`](../../docs/core_catalog/bindings/audio.lm2#L3160)
- [`audio\drwav_read_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L3165)
- [`audio\drwav_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3170)
- [`audio\drwav_read_pcm_frames_s16be`](../../docs/core_catalog/bindings/audio.lm2#L3175)
- [`audio\drwav_read_pcm_frames_s16le`](../../docs/core_catalog/bindings/audio.lm2#L3180)
- [`audio\drwav_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3185)
- [`audio\drwav_read_pcm_frames_s32be`](../../docs/core_catalog/bindings/audio.lm2#L3190)
- [`audio\drwav_read_pcm_frames_s32le`](../../docs/core_catalog/bindings/audio.lm2#L3195)
- [`audio\drwav_read_raw`](../../docs/core_catalog/bindings/audio.lm2#L3564)


<a id="family-audio-ogg"></a>
### Данные Ogg

| Аргументы | Назначение и использование |
| --- | --- |
| `path`, `rw`, `memory`, `size` | Источник Ogg: файл, поток SDL либо буфер `memory` размером `size` байтов. |
| `err` | Место для сообщения об ошибке; успешный вызов возвращает загруженные аудиоданные. |

- [`audio\cs_load_ogg`](../../docs/core_catalog/bindings/audio.lm2#L1349)
- [`audio\cs_load_ogg_rw`](../../docs/core_catalog/bindings/audio.lm2#L1365)
- [`audio\cs_read_mem_ogg`](../../docs/core_catalog/bindings/audio.lm2#L1158)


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

- [`audio\drflac_close`](../../docs/core_catalog/bindings/audio.lm2#L2129)
- [`audio\drflac_free`](../../docs/core_catalog/bindings/audio.lm2#L2174)
- [`audio\drflac_init_cuesheet_track_iterator`](../../docs/core_catalog/bindings/audio.lm2#L2068)
- [`audio\drflac_init_vorbis_comment_iterator`](../../docs/core_catalog/bindings/audio.lm2#L2056)
- [`audio\drflac_next_cuesheet_track`](../../docs/core_catalog/bindings/audio.lm2#L2151)
- [`audio\drflac_next_vorbis_comment`](../../docs/core_catalog/bindings/audio.lm2#L2140)
- [`audio\drflac_open`](../../docs/core_catalog/bindings/audio.lm2#L1858)
- [`audio\drflac_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1893)
- [`audio\drflac_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1898)
- [`audio\drflac_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1903)
- [`audio\drflac_open_file`](../../docs/core_catalog/bindings/audio.lm2#L2114)
- [`audio\drflac_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2093)
- [`audio\drflac_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2098)
- [`audio\drflac_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L2103)
- [`audio\drflac_open_file_w`](../../docs/core_catalog/bindings/audio.lm2#L2119)
- [`audio\drflac_open_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1949)
- [`audio\drflac_open_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L1954)
- [`audio\drflac_open_memory`](../../docs/core_catalog/bindings/audio.lm2#L2017)
- [`audio\drflac_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2033)
- [`audio\drflac_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2038)
- [`audio\drflac_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L2043)
- [`audio\drflac_open_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2004)
- [`audio\drflac_open_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1919)
- [`audio\drflac_open_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1935)
- [`audio\drflac_open_with_metadata_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1875)
- [`audio\drflac_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1979)
- [`audio\drflac_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1984)
- [`audio\drflac_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1989)
- [`audio\drflac_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L1966)
- [`audio\drflac_version`](../../docs/core_catalog/bindings/audio.lm2#L2163)
- [`audio\drflac_version_string`](../../docs/core_catalog/bindings/audio.lm2#L2078)

<a id="example-capi_f08afdc52770e901"></a>
#### Пример: `audio\drflac_seek_to_pcm_frame`

Возврат к PCM-кадру 0 после чтения одного кадра из корректного FLAC в памяти.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: audio\dr_flac\prepared\drflac_seek_to_pcm_frame(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `pFlac` | Живой `drflac`, открытый на полном буфере с возможностью перемещения и не менее чем двумя PCM-кадрами, после успешного чтения ровно одного PCM-кадра. |
| `pcmFrameIndex` | `0` — Перейти к первому PCM-кадру. |

Условия примера:

- Сохраняйте буфер закодированных данных, обеспечьте декодеру возможность перемещения и закройте его через `drflac_close`.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/media_dr_flac.help.lmx#L55) · [Тест на LMX](../../docs/core_catalog/bindings/media_dr_flac.help.lmx#L76)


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

- [`audio\drmp3_bind_seek_table`](../../docs/core_catalog/bindings/audio.lm2#L2628)
- [`audio\drmp3_calculate_seek_points`](../../docs/core_catalog/bindings/audio.lm2#L2740)
- [`audio\drmp3_free`](../../docs/core_catalog/bindings/audio.lm2#L2763)
- [`audio\drmp3_get_mp3_and_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2728)
- [`audio\drmp3_get_mp3_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2689)
- [`audio\drmp3_get_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2694)
- [`audio\drmp3_init`](../../docs/core_catalog/bindings/audio.lm2#L2487)
- [`audio\drmp3_init_file`](../../docs/core_catalog/bindings/audio.lm2#L2711)
- [`audio\drmp3_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L2716)
- [`audio\drmp3_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2547)
- [`audio\drmp3_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L2552)
- [`audio\drmp3_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L2595)
- [`audio\drmp3_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2581)
- [`audio\drmp3_malloc`](../../docs/core_catalog/bindings/audio.lm2#L2640)
- [`audio\drmp3_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2465)
- [`audio\drmp3_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2470)
- [`audio\drmp3_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2674)
- [`audio\drmp3_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2679)
- [`audio\drmp3_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2610)
- [`audio\drmp3_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2615)
- [`audio\drmp3_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2512)
- [`audio\drmp3_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2517)
- [`audio\drmp3_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L2499)
- [`audio\drmp3_uninit`](../../docs/core_catalog/bindings/audio.lm2#L2699)
- [`audio\drmp3_version`](../../docs/core_catalog/bindings/audio.lm2#L2752)
- [`audio\drmp3_version_string`](../../docs/core_catalog/bindings/audio.lm2#L2650)
- [`audio\drmp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L2532)
- [`audio\drmp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L2565)
- [`audio\drmp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L2661)
- [`audio\mp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L59357)
- [`audio\mp3dec_detect`](../../docs/core_catalog/bindings/audio.lm2#L59542)
- [`audio\mp3dec_detect_buf`](../../docs/core_catalog/bindings/audio.lm2#L59490)
- [`audio\mp3dec_detect_cb`](../../docs/core_catalog/bindings/audio.lm2#L59433)
- [`audio\mp3dec_detect_w`](../../docs/core_catalog/bindings/audio.lm2#L59547)
- [`audio\mp3dec_ex_close`](../../docs/core_catalog/bindings/audio.lm2#L59527)
- [`audio\mp3dec_ex_open`](../../docs/core_catalog/bindings/audio.lm2#L59313)
- [`audio\mp3dec_ex_open_buf`](../../docs/core_catalog/bindings/audio.lm2#L59447)
- [`audio\mp3dec_ex_open_cb`](../../docs/core_catalog/bindings/audio.lm2#L59330)
- [`audio\mp3dec_ex_open_w`](../../docs/core_catalog/bindings/audio.lm2#L59318)
- [`audio\mp3dec_ex_read`](../../docs/core_catalog/bindings/audio.lm2#L59421)
- [`audio\mp3dec_ex_read_frame`](../../docs/core_catalog/bindings/audio.lm2#L59371)
- [`audio\mp3dec_ex_seek`](../../docs/core_catalog/bindings/audio.lm2#L59516)
- [`audio\mp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L59342)
- [`audio\mp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L59532)
- [`audio\mp3dec_iterate`](../../docs/core_catalog/bindings/audio.lm2#L59295)
- [`audio\mp3dec_iterate_buf`](../../docs/core_catalog/bindings/audio.lm2#L59504)
- [`audio\mp3dec_iterate_cb`](../../docs/core_catalog/bindings/audio.lm2#L59478)
- [`audio\mp3dec_iterate_w`](../../docs/core_catalog/bindings/audio.lm2#L59300)
- [`audio\mp3dec_load`](../../docs/core_catalog/bindings/audio.lm2#L59403)
- [`audio\mp3dec_load_buf`](../../docs/core_catalog/bindings/audio.lm2#L59463)
- [`audio\mp3dec_load_cb`](../../docs/core_catalog/bindings/audio.lm2#L59388)
- [`audio\mp3dec_load_w`](../../docs/core_catalog/bindings/audio.lm2#L59408)

<a id="example-capi_decf731eafcbadf0"></a>
#### Пример: `audio\drmp3dec_decode_frame`

Буфер из 16 нулевых байтов не содержит MPEG-аудиокадра и даёт ноль PCM-кадров.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: audio\dr_mp3\prepared\drmp3dec_decode_frame(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/media_dr_mp3.help.lmx#L63) · [Тест на LMX](../../docs/core_catalog/bindings/media_dr_mp3.help.lmx#L84)

<a id="example-capi_7e39e65659d399ff"></a>
#### Пример: `audio\mp3dec_detect_buf`

Шестнадцать нулевых байтов не содержат ни ID3-тега, ни корректного MPEG-аудиокадра.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: audio\minimp3\prepared\mp3dec_detect_buf(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `buf` | Ровно 16 доступных для чтения нулевых байтов. |
| `buf_size` | `16` — Фактическое число байтов. |

В проверке примера ожидается: `-4`.

[Пример на LMX](../../docs/core_catalog/bindings/media_minimp3.help.lmx#L49) · [Тест на LMX](../../docs/core_catalog/bindings/media_minimp3.help.lmx#L65)


<a id="family-audio-buffer"></a>
### Буферы PCM

| Аргументы | Назначение и использование |
| --- | --- |
| `pAudioBuffer`, `pAudioBufferRef` | Источник PCM и его текущая позиция чтения. |
| `pFramesOut`, `frameCount` | Выходной буфер, запрошенные PCM-кадры и фактически прочитанное число кадров. |
| `loop` | Разрешает продолжить чтение с начала буфера при достижении конца. |

- [`audio\ma_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46395)
- [`audio\ma_audio_buffer_ref_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46382)


<a id="family-audio-source"></a>
### Общий интерфейс источника

| Аргументы | Назначение и использование |
| --- | --- |
| `pDataSource` | Источник PCM и его текущая позиция чтения. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Выходной буфер, запрошенные PCM-кадры и фактически прочитанное число кадров. |

- [`audio\ma_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46924)


<a id="family-audio-resource"></a>
### Управление ресурсами

| Аргументы | Назначение и использование |
| --- | --- |
| `pDataBuffer`, `pDataSource`, `pDataStream` | Источник PCM и его текущая позиция чтения. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Выходной буфер, запрошенные PCM-кадры и фактически прочитанное число кадров. |
| `pResourceManager`, `pName`, `pData`, `format`, `channels`, `sampleRate` | При регистрации PCM задаются менеджер, имя, данные, формат, каналы и частота в Hz. |

- [`audio\ma_resource_manager_data_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46911)
- [`audio\ma_resource_manager_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46929)
- [`audio\ma_resource_manager_data_stream_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46942)
- [`audio\ma_resource_manager_register_decoded_data`](../../docs/core_catalog/bindings/audio.lm2#L47073)
- [`audio\ma_resource_manager_register_decoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L47078)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
