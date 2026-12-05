# Звук

Звук — библиотеки cute_sound, dr_flac, dr_mp3, dr_wav, jo_mp1, miniaudio, minimp3, SDL 3 и TinySoundFont.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

PCM-кадр содержит по одному отсчёту каждого канала. Формат отсчёта, число каналов и частота дискретизации задают представление звука; преобразование формата, resampling и смешивание выполняют разные задачи.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| dr_wav | [Справка](../../docs/core_catalog/bindings/media_dr_wav.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_dr_wav.lm3) | Чтение и запись WAV и преобразование упакованных отсчётов независимо от порядка байтов платформы. |
| jo_mp1 | [Справка](../../docs/core_catalog/bindings/media_jo_mp1.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_jo_mp1.lm3) | Декодирование звука MPEG Layer I. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Создание аудиоустройств и обработка PCM с явным владением. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Связанные группы

- [Обработка сигналов](audio-dsp.ru.md) — `audio\dsp`.
- [Передача данных через звук](audio-modem.ru.md) — `audio\modem`.

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Устройства и потоки](audio--devices.ru.md) | 89 |
| [Звуковой движок и граф обработки](audio--engine.ru.md) | 83 |
| [Файлы, контейнеры и позиционирование](audio--files.ru.md) | 61 |
| [Чтение и декодирование](audio--decoding.ru.md) | 143 |
| [Буферы и источники данных](audio--buffers.ru.md) | 146 |
| [Форматы сэмплов и каналы](audio--conversion.ru.md) | 91 |
| [Фильтры и эффекты](audio--filters.ru.md) | 159 |
| [Синтез и музыкальные инструменты](audio--synthesis.ru.md) | 78 |
| [Пространственный звук](audio--spatial.ru.md) | 136 |
| [Воспроизведение и управление звуком](audio--sound.ru.md) | 126 |
| [Память, синхронизация и диагностика](audio--utilities.ru.md) | 66 |

## Содержание

- [Запись и кодирование](#purpose-encoding)
- [Изменение частоты дискретизации](#purpose-resampling)
- [Смешивание и обработка сэмплов](#purpose-mixing)

<a id="purpose-encoding"></a>
## Запись и кодирование

Кодировщик получает PCM в согласованном формате и записывает поток или контейнер. При завершении записи закрытие объекта позволяет дописать служебные данные контейнера.

| Аргументы | Назначение и использование |
| --- | --- |
| `pWav`, `pEncoder` | Состояние открытого кодировщика или WAV-файла; оно сохраняется между записями. |
| `pFormat`, `pConfig` | Формат записываемого потока: кодирование, каналы, частота и разрядность. |
| `filename`, `pFilePath`, `pVFS`, `onWrite`, `onSeek`, `pUserData` | Файл, виртуальный ввод-вывод либо callback записи/позиционирования с пользовательскими данными. |
| `pData`, `framesToWrite`, `totalSampleCount`, `totalPCMFrameCount` | `pData` — записываемые данные; `framesToWrite` и `totalPCMFrameCount` считают кадры, `totalSampleCount` — отдельные отсчёты всех каналов. |
| `ppData`, `pDataSize` | При записи в память получают адрес и размер сформированного буфера. |
| `pMetadata`, `metadataCount` | Массив метаданных WAV и число его элементов. |

- [`audio\drwav_init_file_write`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1257)
- [`audio\drwav_init_file_write_sequential`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1272)
- [`audio\drwav_init_file_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1288)
- [`audio\drwav_init_file_write_sequential_pcm_frames_w`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1304)
- [`audio\drwav_init_file_write_sequential_w`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1320)
- [`audio\drwav_init_file_write_w`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1336)
- [`audio\drwav_init_memory_write`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1400)
- [`audio\drwav_init_memory_write_sequential`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1416)
- [`audio\drwav_init_memory_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1433)
- [`audio\drwav_init_write`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1468)
- [`audio\drwav_init_write_sequential`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1485)
- [`audio\drwav_init_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1502)
- [`audio\drwav_init_write_with_metadata`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L1519)
- [`audio\drwav_target_write_size_bytes`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L2089)
- [`audio\drwav_write_pcm_frames`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L2183)
- [`audio\drwav_write_pcm_frames_be`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L2197)
- [`audio\drwav_write_pcm_frames_le`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L2211)
- [`audio\drwav_write_raw`](../../docs/core_catalog/bindings/media_dr_wav.lm3#L2225)
- [`audio\jo_read_mp1`](../../docs/core_catalog/bindings/media_jo_mp1.lm3#L18)
- [`audio\ma_encoder_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11891)
- [`audio\ma_encoder_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11906)
- [`audio\ma_encoder_init_file`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11922)
- [`audio\ma_encoder_init_file_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11936)
- [`audio\ma_encoder_init_vfs`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11950)
- [`audio\ma_encoder_init_vfs_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11965)
- [`audio\ma_encoder_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11980)
- [`audio\ma_encoder_write_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11992)
- [`audio\ma_resource_manager_register_encoded_data`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17780)
- [`audio\ma_resource_manager_register_encoded_data_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17795)

<a id="example-capi_dd7db9a5c2d6654c"></a>
### Пример: `audio\jo_read_mp1`

Отклонение заголовка FF F0 00 00 с четырьмя нулевыми байтами: это неподдерживаемый заголовок Layer I.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_jo_mp1\capi_dd7db9a5c2d6654c(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `input` | Восемь доступных для чтения байтов `[255,240,0,0,0,0,0,0]`. |
| `inputSize` | `8` — Фактический размер входа. |
| `output` | Доступная для записи ячейка нативного указателя `short`, первоначально равная `null`; она не должна терять ссылку на ранее выделенную память. |
| `outputSize` | Доступный для записи нативный `int`, первоначально равный 99. |
| `hz` | Доступный для записи нативный `int`, первоначально равный 99. |
| `channels` | Доступный для записи нативный `int`, первоначально равный 99. |

В проверке примера ожидается: `0`.

[Пример на LMX](../../docs/core_catalog/bindings/media_jo_mp1.help.lmx#L64) · [Тест на LMX](../../docs/core_catalog/bindings/media_jo_mp1.help.lmx#L86)


<a id="purpose-resampling"></a>
## Изменение частоты дискретизации

Число выходных кадров зависит от отношения частот и состояния преобразователя. Передавайте следующий блок тому же объекту и учитывайте сообщённые им объёмы входа и выхода.

| Аргументы | Назначение и использование |
| --- | --- |
| `pResampler` | Состояние преобразователя; содержит историю обработки между блоками. |
| `format`, `channels`, `sampleRateIn`, `sampleRateOut` | Формат одного отсчёта, число каналов и частота дискретизации в Hz; варианты In/Out задают стороны преобразования. |
| `pFramesIn`, `pFramesOut` | Входной и выходной буферы PCM. |
| `pFrameCountIn`, `pFrameCountOut` | На входе — доступные/запрошенные кадры; на выходе — сколько входных кадров использовано и выходных записано. |
| `sampleRateIn`, `sampleRateOut`, `ratioInOut`, `ratio` | Отношение частот задаётся в направлении input/output; частоты измеряются в Hz. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_linear_resampler_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13731)
- [`audio\ma_linear_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13746)
- [`audio\ma_linear_resampler_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13760)
- [`audio\ma_linear_resampler_get_input_latency`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13773)
- [`audio\ma_linear_resampler_get_output_latency`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13785)
- [`audio\ma_linear_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13797)
- [`audio\ma_linear_resampler_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13811)
- [`audio\ma_linear_resampler_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13825)
- [`audio\ma_linear_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13839)
- [`audio\ma_linear_resampler_reset`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13855)
- [`audio\ma_linear_resampler_set_rate`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13867)
- [`audio\ma_linear_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13881)
- [`audio\ma_linear_resampler_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13894)
- [`audio\ma_resampler_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16881)
- [`audio\ma_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16897)
- [`audio\ma_resampler_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16911)
- [`audio\ma_resampler_get_input_latency`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16924)
- [`audio\ma_resampler_get_output_latency`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16936)
- [`audio\ma_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16948)
- [`audio\ma_resampler_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16962)
- [`audio\ma_resampler_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16976)
- [`audio\ma_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16990)
- [`audio\ma_resampler_reset`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17006)
- [`audio\ma_resampler_set_rate`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17018)
- [`audio\ma_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17032)
- [`audio\ma_resampler_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17045)

<a id="purpose-mixing"></a>
## Смешивание и обработка сэмплов

| Аргументы | Назначение и использование |
| --- | --- |
| `pDst`, `pSrc`, `dst`, `src`, `pFramesIn`, `pFramesOut`, `pSamplesIn`, `pSamplesOut` | Исходные и результирующие буферы; операции смешивания добавляют вклад к уже имеющимся данным назначения. |
| `pFrames`, `pSamples` | Данные, которые операции масштабирования меняют на месте. |
| `frameCount`, `channels`, `sampleCount`, `count` | `frameCount × channels` даёт число отсчётов; `sampleCount`/`count` в операциях над отсчётами уже считают отдельные значения. |
| `factor`, `volume` | Множитель амплитуды; `volume` задаёт линейное усиление. |
| `format`, `len` | Формат отсчёта; в `SDL_MixAudio` длина `len` задаётся в байтах. |

- [`audio\SDL_MixAudio`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52023)
- [`audio\SDL_SetAudioPostmixCallback`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54061) — Задать callback перед передачей данных аудиоустройству.
- [`audio\ma_apply_volume_factor_f32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8442)
- [`audio\ma_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8456)
- [`audio\ma_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8472)
- [`audio\ma_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8487)
- [`audio\ma_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8502)
- [`audio\ma_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8517)
- [`audio\ma_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8532)
- [`audio\ma_apply_volume_factor_s16`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8547)
- [`audio\ma_apply_volume_factor_s24`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8561)
- [`audio\ma_apply_volume_factor_s32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8575)
- [`audio\ma_apply_volume_factor_u8`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8589)
- [`audio\ma_blend_f32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9204)
- [`audio\ma_clip_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9830)
- [`audio\ma_clip_samples_f32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9846)
- [`audio\ma_clip_samples_s16`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9860)
- [`audio\ma_clip_samples_s24`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9874)
- [`audio\ma_clip_samples_s32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9888)
- [`audio\ma_clip_samples_u8`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9902)
- [`audio\ma_copy_and_apply_volume_and_clip_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10089)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_f32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10106)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_s16`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10121)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_s24`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10136)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_s32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10151)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_u8`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10166)
- [`audio\ma_copy_and_apply_volume_factor_f32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10181)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10196)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10213)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10229)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10245)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10261)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10277)
- [`audio\ma_copy_and_apply_volume_factor_per_channel_f32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10293)
- [`audio\ma_copy_and_apply_volume_factor_s16`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10309)
- [`audio\ma_copy_and_apply_volume_factor_s24`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10324)
- [`audio\ma_copy_and_apply_volume_factor_s32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10339)
- [`audio\ma_copy_and_apply_volume_factor_u8`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10354)
- [`audio\ma_copy_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10369)
- [`audio\ma_mix_pcm_frames_f32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14629)
- [`audio\ma_volume_db_to_linear`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20866)
- [`audio\ma_volume_linear_to_db`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20878)

<a id="example-capi_9a2f8cee60c4d8f0"></a>
### Пример: `audio\ma_volume_db_to_linear`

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
| `gain` | `0.0` — Усиление в децибелах. |

В проверке примера ожидается: `1.0`.

[Пример на LMX](../../docs/core_catalog/bindings/media_miniaudio.help.lmx#L48) · [Тест на LMX](../../docs/core_catalog/bindings/media_miniaudio.help.lmx#L65)


[Все группы операторов](../operators.ru.md)
