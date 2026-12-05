# Звук

Звук — библиотеки cute_sound, dr_flac, dr_mp3, dr_wav, jo_mp1, miniaudio, minimp3, SDL 3 и TinySoundFont.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

PCM-кадр содержит по одному отсчёту каждого канала. Формат отсчёта, число каналов и частота дискретизации задают представление звука; преобразование формата, resampling и смешивание выполняют разные задачи.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| dr_wav | [Справка](../../docs/core_catalog/bindings/media_dr_wav.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L3359) | Чтение и запись WAV и преобразование упакованных отсчётов независимо от порядка байтов платформы. |
| jo_mp1 | [Справка](../../docs/core_catalog/bindings/media_jo_mp1.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L48441) | Декодирование звука MPEG Layer I. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L48473) | Создание аудиоустройств и обработка PCM с явным владением. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L68605) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`audio\drwav_init_file_write`](../../docs/core_catalog/bindings/audio.lm2#L69916)
- [`audio\drwav_init_file_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L69917)
- [`audio\drwav_init_file_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L69918)
- [`audio\drwav_init_file_write_sequential_pcm_frames_w`](../../docs/core_catalog/bindings/audio.lm2#L69919)
- [`audio\drwav_init_file_write_sequential_w`](../../docs/core_catalog/bindings/audio.lm2#L69920)
- [`audio\drwav_init_file_write_w`](../../docs/core_catalog/bindings/audio.lm2#L69921)
- [`audio\drwav_init_memory_write`](../../docs/core_catalog/bindings/audio.lm2#L69925)
- [`audio\drwav_init_memory_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L69926)
- [`audio\drwav_init_memory_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L69927)
- [`audio\drwav_init_write`](../../docs/core_catalog/bindings/audio.lm2#L69929)
- [`audio\drwav_init_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L69930)
- [`audio\drwav_init_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L69931)
- [`audio\drwav_init_write_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L69932)
- [`audio\drwav_target_write_size_bytes`](../../docs/core_catalog/bindings/audio.lm2#L69970)
- [`audio\drwav_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L69977)
- [`audio\drwav_write_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L69978)
- [`audio\drwav_write_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L69979)
- [`audio\drwav_write_raw`](../../docs/core_catalog/bindings/audio.lm2#L69980)
- [`audio\jo_read_mp1`](../../docs/core_catalog/bindings/audio.lm2#L69981)
- [`audio\ma_encoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70234)
- [`audio\ma_encoder_init`](../../docs/core_catalog/bindings/audio.lm2#L70235)
- [`audio\ma_encoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L70236)
- [`audio\ma_encoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L70237)
- [`audio\ma_encoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L70238)
- [`audio\ma_encoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L70239)
- [`audio\ma_encoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70240)
- [`audio\ma_encoder_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70241)
- [`audio\ma_resource_manager_register_encoded_data`](../../docs/core_catalog/bindings/audio.lm2#L70669)
- [`audio\ma_resource_manager_register_encoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L70670)

<a id="example-capi_dd7db9a5c2d6654c"></a>
### Пример: `audio\jo_read_mp1`

Отклонение заголовка FF F0 00 00 с четырьмя нулевыми байтами: это неподдерживаемый заголовок Layer I.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: audio\jo_mp1\prepared\jo_read_mp1(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/media_jo_mp1.help.lmx#L66) · [Тест на LMX](../../docs/core_catalog/bindings/media_jo_mp1.help.lmx#L87)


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

- [`audio\ma_linear_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70371)
- [`audio\ma_linear_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L70372)
- [`audio\ma_linear_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70373)
- [`audio\ma_linear_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L70374)
- [`audio\ma_linear_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L70375)
- [`audio\ma_linear_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L70376)
- [`audio\ma_linear_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L70377)
- [`audio\ma_linear_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70378)
- [`audio\ma_linear_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70379)
- [`audio\ma_linear_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L70380)
- [`audio\ma_linear_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L70381)
- [`audio\ma_linear_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L70382)
- [`audio\ma_linear_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70383)
- [`audio\ma_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70603)
- [`audio\ma_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L70604)
- [`audio\ma_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70605)
- [`audio\ma_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L70606)
- [`audio\ma_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L70607)
- [`audio\ma_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L70608)
- [`audio\ma_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L70609)
- [`audio\ma_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70610)
- [`audio\ma_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70611)
- [`audio\ma_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L70612)
- [`audio\ma_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L70613)
- [`audio\ma_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L70614)
- [`audio\ma_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70615)

<a id="purpose-mixing"></a>
## Смешивание и обработка сэмплов

| Аргументы | Назначение и использование |
| --- | --- |
| `pDst`, `pSrc`, `dst`, `src`, `pFramesIn`, `pFramesOut`, `pSamplesIn`, `pSamplesOut` | Исходные и результирующие буферы; операции смешивания добавляют вклад к уже имеющимся данным назначения. |
| `pFrames`, `pSamples` | Данные, которые операции масштабирования меняют на месте. |
| `frameCount`, `channels`, `sampleCount`, `count` | `frameCount × channels` даёт число отсчётов; `sampleCount`/`count` в операциях над отсчётами уже считают отдельные значения. |
| `factor`, `volume` | Множитель амплитуды; `volume` задаёт линейное усиление. |
| `format`, `len` | Формат отсчёта; в `SDL_MixAudio` длина `len` задаётся в байтах. |

- [`audio\MixAudio`](../../docs/core_catalog/bindings/audio.lm2#L69751)
- [`audio\SetAudioPostmixCallback`](../../docs/core_catalog/bindings/audio.lm2#L69762) — Задать callback перед передачей данных аудиоустройству.
- [`audio\ma_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L69984)
- [`audio\ma_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L69985)
- [`audio\ma_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L69986)
- [`audio\ma_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L69987)
- [`audio\ma_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L69988)
- [`audio\ma_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L69989)
- [`audio\ma_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L69990)
- [`audio\ma_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L69991)
- [`audio\ma_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L69992)
- [`audio\ma_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L69993)
- [`audio\ma_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L69994)
- [`audio\ma_blend_f32`](../../docs/core_catalog/bindings/audio.lm2#L70040)
- [`audio\ma_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70085)
- [`audio\ma_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L70086)
- [`audio\ma_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L70087)
- [`audio\ma_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L70088)
- [`audio\ma_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L70089)
- [`audio\ma_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L70090)
- [`audio\ma_copy_and_apply_volume_and_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70103)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L70104)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L70105)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L70106)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L70107)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L70108)
- [`audio\ma_copy_and_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L70109)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70110)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L70111)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L70112)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L70113)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L70114)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L70115)
- [`audio\ma_copy_and_apply_volume_factor_per_channel_f32`](../../docs/core_catalog/bindings/audio.lm2#L70116)
- [`audio\ma_copy_and_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L70117)
- [`audio\ma_copy_and_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L70118)
- [`audio\ma_copy_and_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L70119)
- [`audio\ma_copy_and_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L70120)
- [`audio\ma_copy_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70121)
- [`audio\ma_mix_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L70437)
- [`audio\ma_volume_db_to_linear`](../../docs/core_catalog/bindings/audio.lm2#L70905)
- [`audio\ma_volume_linear_to_db`](../../docs/core_catalog/bindings/audio.lm2#L70906)

<a id="example-capi_9a2f8cee60c4d8f0"></a>
### Пример: `audio\ma_volume_db_to_linear`

Нулю децибел соответствует линейное усиление амплитуды 1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: audio\miniaudio\prepared\ma_volume_db_to_linear(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `gain` | `0.0` — Усиление в децибелах. |

В проверке примера ожидается: `1.0`.

[Пример на LMX](../../docs/core_catalog/bindings/media_miniaudio.help.lmx#L50) · [Тест на LMX](../../docs/core_catalog/bindings/media_miniaudio.help.lmx#L66)


[Все группы операторов](../operators.ru.md)
