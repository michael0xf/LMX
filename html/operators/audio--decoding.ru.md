# Чтение и декодирование

Чтение и декодирование — библиотеки cute_sound, dr_flac, dr_mp3, dr_wav, miniaudio, minimp3 и SDL 3.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Декодер получает сжатые байты из памяти, файла или методов чтения и записывает PCM в выходной буфер. Число возвращённых кадров показывает фактически полученный объём; следующее чтение продолжает работу с состоянием того же декодера.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L1028) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| dr_flac | [Справка](../../docs/core_catalog/bindings/media_dr_flac.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L2061) | Декодирование FLAC из явных потоков или памяти. |
| dr_mp3 | [Справка](../../docs/core_catalog/bindings/media_dr_mp3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L2728) | Декодирование MPEG-аудиокадров с явным состоянием декодера и PCM-буфером вызывающего. |
| dr_wav | [Справка](../../docs/core_catalog/bindings/media_dr_wav.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L3359) | Чтение и запись WAV и преобразование упакованных отсчётов независимо от порядка байтов платформы. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L48473) | Создание аудиоустройств и обработка PCM с явным владением. |
| minimp3 | [Справка](../../docs/core_catalog/bindings/media_minimp3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L66458) | Обнаружение и декодирование MPEG-аудио из явных буферов памяти или потоков. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L68605) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`audio\ma_decoding_backend_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70186)
- [`audio\ma_decode_file`](../../docs/core_catalog/bindings/audio.lm2#L70168)
- [`audio\ma_decode_from_vfs`](../../docs/core_catalog/bindings/audio.lm2#L70169)
- [`audio\ma_decode_memory`](../../docs/core_catalog/bindings/audio.lm2#L70170)
- [`audio\ma_decoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70171)
- [`audio\ma_decoder_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L70172)
- [`audio\ma_decoder_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L70173)
- [`audio\ma_decoder_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70174)
- [`audio\ma_decoder_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L70175)
- [`audio\ma_decoder_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70176)
- [`audio\ma_decoder_init`](../../docs/core_catalog/bindings/audio.lm2#L70177)
- [`audio\ma_decoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L70178)
- [`audio\ma_decoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L70179)
- [`audio\ma_decoder_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L70180)
- [`audio\ma_decoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L70181)
- [`audio\ma_decoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L70182)
- [`audio\ma_decoder_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70183)
- [`audio\ma_decoder_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L70184)
- [`audio\ma_decoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70185)


<a id="family-audio-wav"></a>
### Данные WAV

| Аргументы | Назначение и использование |
| --- | --- |
| `pWav`, `framesToRead`, `pBufferOut` | Открытый WAV, запрошенное число PCM-кадров и выходной буфер, достаточный для всех каналов. |
| `filename`, `path`, `data`, `dataSize`, `src` | Файл, закодированный WAV в памяти или поток SDL; `dataSize` — размер в байтах. |
| `channelsOut`, `sampleRateOut`, `totalFrameCountOut` | Выходные свойства: число каналов, частота в Hz и общее число PCM-кадров. |
| `spec`, `audio_buf`, `audio_len` | SDL возвращает формат, выделенный PCM-буфер и его размер в байтах. |
| `onRead`, `onSeek`, `onTell`, `pUserData`, `pAllocationCallbacks` | Callback ввода и управления памятью; пользовательские данные передаются callback. |

- [`audio\LoadWAV`](../../docs/core_catalog/bindings/audio.lm2#L69748) — Загрузить WAV-файл по пути.
- [`audio\LoadWAV_IO`](../../docs/core_catalog/bindings/audio.lm2#L69749) — Загрузить аудиоданные WAVE-файла в память.
- [`audio\cs_load_wav`](../../docs/core_catalog/bindings/audio.lm2#L69784) — Загрузить WAV-файл с диска или из памяти.
- [`audio\cs_load_wav_rw`](../../docs/core_catalog/bindings/audio.lm2#L69785)
- [`audio\cs_read_mem_wav`](../../docs/core_catalog/bindings/audio.lm2#L69801)
- [`audio\drwav_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69936)
- [`audio\drwav_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69937)
- [`audio\drwav_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L69938)
- [`audio\drwav_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69939)
- [`audio\drwav_open_file_and_read_pcm_frames_f32_w`](../../docs/core_catalog/bindings/audio.lm2#L69940)
- [`audio\drwav_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69941)
- [`audio\drwav_open_file_and_read_pcm_frames_s16_w`](../../docs/core_catalog/bindings/audio.lm2#L69942)
- [`audio\drwav_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L69943)
- [`audio\drwav_open_file_and_read_pcm_frames_s32_w`](../../docs/core_catalog/bindings/audio.lm2#L69944)
- [`audio\drwav_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69945)
- [`audio\drwav_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69946)
- [`audio\drwav_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L69947)
- [`audio\drwav_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L69948)
- [`audio\drwav_read_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L69949)
- [`audio\drwav_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69950)
- [`audio\drwav_read_pcm_frames_f32be`](../../docs/core_catalog/bindings/audio.lm2#L69951)
- [`audio\drwav_read_pcm_frames_f32le`](../../docs/core_catalog/bindings/audio.lm2#L69952)
- [`audio\drwav_read_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L69953)
- [`audio\drwav_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69954)
- [`audio\drwav_read_pcm_frames_s16be`](../../docs/core_catalog/bindings/audio.lm2#L69955)
- [`audio\drwav_read_pcm_frames_s16le`](../../docs/core_catalog/bindings/audio.lm2#L69956)
- [`audio\drwav_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L69957)
- [`audio\drwav_read_pcm_frames_s32be`](../../docs/core_catalog/bindings/audio.lm2#L69958)
- [`audio\drwav_read_pcm_frames_s32le`](../../docs/core_catalog/bindings/audio.lm2#L69959)
- [`audio\drwav_read_raw`](../../docs/core_catalog/bindings/audio.lm2#L69960)


<a id="family-audio-ogg"></a>
### Данные Ogg

| Аргументы | Назначение и использование |
| --- | --- |
| `path`, `rw`, `memory`, `size` | Источник Ogg: файл, поток SDL либо буфер `memory` размером `size` байтов. |
| `err` | Место для сообщения об ошибке; успешный вызов возвращает загруженные аудиоданные. |

- [`audio\cs_load_ogg`](../../docs/core_catalog/bindings/audio.lm2#L69782)
- [`audio\cs_load_ogg_rw`](../../docs/core_catalog/bindings/audio.lm2#L69783)
- [`audio\cs_read_mem_ogg`](../../docs/core_catalog/bindings/audio.lm2#L69800)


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

- [`audio\drflac_close`](../../docs/core_catalog/bindings/audio.lm2#L69827)
- [`audio\drflac_free`](../../docs/core_catalog/bindings/audio.lm2#L69828)
- [`audio\drflac_init_cuesheet_track_iterator`](../../docs/core_catalog/bindings/audio.lm2#L69829)
- [`audio\drflac_init_vorbis_comment_iterator`](../../docs/core_catalog/bindings/audio.lm2#L69830)
- [`audio\drflac_next_cuesheet_track`](../../docs/core_catalog/bindings/audio.lm2#L69831)
- [`audio\drflac_next_vorbis_comment`](../../docs/core_catalog/bindings/audio.lm2#L69832)
- [`audio\drflac_open`](../../docs/core_catalog/bindings/audio.lm2#L69833)
- [`audio\drflac_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69834)
- [`audio\drflac_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69835)
- [`audio\drflac_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L69836)
- [`audio\drflac_open_file`](../../docs/core_catalog/bindings/audio.lm2#L69837)
- [`audio\drflac_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69838)
- [`audio\drflac_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69839)
- [`audio\drflac_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L69840)
- [`audio\drflac_open_file_w`](../../docs/core_catalog/bindings/audio.lm2#L69841)
- [`audio\drflac_open_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L69842)
- [`audio\drflac_open_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L69843)
- [`audio\drflac_open_memory`](../../docs/core_catalog/bindings/audio.lm2#L69844)
- [`audio\drflac_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69845)
- [`audio\drflac_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69846)
- [`audio\drflac_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L69847)
- [`audio\drflac_open_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L69848)
- [`audio\drflac_open_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L69849)
- [`audio\drflac_open_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L69850)
- [`audio\drflac_open_with_metadata_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L69851)
- [`audio\drflac_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69852)
- [`audio\drflac_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69853)
- [`audio\drflac_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L69854)
- [`audio\drflac_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L69855)
- [`audio\drflac_version`](../../docs/core_catalog/bindings/audio.lm2#L69856)
- [`audio\drflac_version_string`](../../docs/core_catalog/bindings/audio.lm2#L69857)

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

- [`audio\drmp3_bind_seek_table`](../../docs/core_catalog/bindings/audio.lm2#L69858)
- [`audio\drmp3_calculate_seek_points`](../../docs/core_catalog/bindings/audio.lm2#L69859)
- [`audio\drmp3_free`](../../docs/core_catalog/bindings/audio.lm2#L69860)
- [`audio\drmp3_get_mp3_and_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L69861)
- [`audio\drmp3_get_mp3_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L69862)
- [`audio\drmp3_get_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L69863)
- [`audio\drmp3_init`](../../docs/core_catalog/bindings/audio.lm2#L69864)
- [`audio\drmp3_init_file`](../../docs/core_catalog/bindings/audio.lm2#L69865)
- [`audio\drmp3_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L69866)
- [`audio\drmp3_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L69867)
- [`audio\drmp3_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L69868)
- [`audio\drmp3_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L69869)
- [`audio\drmp3_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L69870)
- [`audio\drmp3_malloc`](../../docs/core_catalog/bindings/audio.lm2#L69871)
- [`audio\drmp3_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69872)
- [`audio\drmp3_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69873)
- [`audio\drmp3_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69874)
- [`audio\drmp3_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69875)
- [`audio\drmp3_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69876)
- [`audio\drmp3_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69877)
- [`audio\drmp3_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69878)
- [`audio\drmp3_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69879)
- [`audio\drmp3_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L69880)
- [`audio\drmp3_uninit`](../../docs/core_catalog/bindings/audio.lm2#L69881)
- [`audio\drmp3_version`](../../docs/core_catalog/bindings/audio.lm2#L69882)
- [`audio\drmp3_version_string`](../../docs/core_catalog/bindings/audio.lm2#L69883)
- [`audio\drmp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L69884)
- [`audio\drmp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L69885)
- [`audio\drmp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L69886)
- [`audio\mp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L70916)
- [`audio\mp3dec_detect`](../../docs/core_catalog/bindings/audio.lm2#L70917)
- [`audio\mp3dec_detect_buf`](../../docs/core_catalog/bindings/audio.lm2#L70918)
- [`audio\mp3dec_detect_cb`](../../docs/core_catalog/bindings/audio.lm2#L70919)
- [`audio\mp3dec_detect_w`](../../docs/core_catalog/bindings/audio.lm2#L70920)
- [`audio\mp3dec_ex_close`](../../docs/core_catalog/bindings/audio.lm2#L70921)
- [`audio\mp3dec_ex_open`](../../docs/core_catalog/bindings/audio.lm2#L70922)
- [`audio\mp3dec_ex_open_buf`](../../docs/core_catalog/bindings/audio.lm2#L70923)
- [`audio\mp3dec_ex_open_cb`](../../docs/core_catalog/bindings/audio.lm2#L70924)
- [`audio\mp3dec_ex_open_w`](../../docs/core_catalog/bindings/audio.lm2#L70925)
- [`audio\mp3dec_ex_read`](../../docs/core_catalog/bindings/audio.lm2#L70926)
- [`audio\mp3dec_ex_read_frame`](../../docs/core_catalog/bindings/audio.lm2#L70927)
- [`audio\mp3dec_ex_seek`](../../docs/core_catalog/bindings/audio.lm2#L70928)
- [`audio\mp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L70929)
- [`audio\mp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L70930)
- [`audio\mp3dec_iterate`](../../docs/core_catalog/bindings/audio.lm2#L70931)
- [`audio\mp3dec_iterate_buf`](../../docs/core_catalog/bindings/audio.lm2#L70932)
- [`audio\mp3dec_iterate_cb`](../../docs/core_catalog/bindings/audio.lm2#L70933)
- [`audio\mp3dec_iterate_w`](../../docs/core_catalog/bindings/audio.lm2#L70934)
- [`audio\mp3dec_load`](../../docs/core_catalog/bindings/audio.lm2#L70935)
- [`audio\mp3dec_load_buf`](../../docs/core_catalog/bindings/audio.lm2#L70936)
- [`audio\mp3dec_load_cb`](../../docs/core_catalog/bindings/audio.lm2#L70937)
- [`audio\mp3dec_load_w`](../../docs/core_catalog/bindings/audio.lm2#L70938)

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

- [`audio\ma_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70011)
- [`audio\ma_audio_buffer_ref_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70018)


<a id="family-audio-source"></a>
### Общий интерфейс источника

| Аргументы | Назначение и использование |
| --- | --- |
| `pDataSource` | Источник PCM и его текущая позиция чтения. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Выходной буфер, запрошенные PCM-кадры и фактически прочитанное число кадров. |

- [`audio\ma_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70156)


<a id="family-audio-resource"></a>
### Управление ресурсами

| Аргументы | Назначение и использование |
| --- | --- |
| `pDataBuffer`, `pDataSource`, `pDataStream` | Источник PCM и его текущая позиция чтения. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Выходной буфер, запрошенные PCM-кадры и фактически прочитанное число кадров. |
| `pResourceManager`, `pName`, `pData`, `format`, `channels`, `sampleRate` | При регистрации PCM задаются менеджер, имя, данные, формат, каналы и частота в Hz. |

- [`audio\ma_resource_manager_data_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70626)
- [`audio\ma_resource_manager_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70641)
- [`audio\ma_resource_manager_data_stream_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70654)
- [`audio\ma_resource_manager_register_decoded_data`](../../docs/core_catalog/bindings/audio.lm2#L70667)
- [`audio\ma_resource_manager_register_decoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L70668)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
