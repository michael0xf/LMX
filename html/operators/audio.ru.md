# Звук

Звук — библиотеки cute_sound, dr_flac, dr_mp3, dr_wav, jo_mp1, miniaudio, minimp3, SDL 3 и TinySoundFont.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

PCM-кадр содержит по одному отсчёту каждого канала. Формат отсчёта, число каналов и частота дискретизации задают представление звука; преобразование формата, resampling и смешивание выполняют разные задачи.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| dr_wav | [Справка](../../docs/core_catalog/bindings/media_dr_wav.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L3026) | Чтение и запись WAV и преобразование упакованных отсчётов независимо от порядка байтов платформы. |
| jo_mp1 | [Справка](../../docs/core_catalog/bindings/media_jo_mp1.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L43140) | Декодирование звука MPEG Layer I. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L43170) | Создание аудиоустройств и обработка PCM с явным владением. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L61224) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`audio\drwav_init_file_write`](../../docs/core_catalog/bindings/audio.lm2#L3782)
- [`audio\drwav_init_file_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L3368)
- [`audio\drwav_init_file_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3349)
- [`audio\drwav_init_file_write_sequential_pcm_frames_w`](../../docs/core_catalog/bindings/audio.lm2#L3354)
- [`audio\drwav_init_file_write_sequential_w`](../../docs/core_catalog/bindings/audio.lm2#L3373)
- [`audio\drwav_init_file_write_w`](../../docs/core_catalog/bindings/audio.lm2#L3787)
- [`audio\drwav_init_memory_write`](../../docs/core_catalog/bindings/audio.lm2#L3823)
- [`audio\drwav_init_memory_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L3313)
- [`audio\drwav_init_memory_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3298)
- [`audio\drwav_init_write`](../../docs/core_catalog/bindings/audio.lm2#L3282)
- [`audio\drwav_init_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L3266)
- [`audio\drwav_init_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3251)
- [`audio\drwav_init_write_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3235)
- [`audio\drwav_target_write_size_bytes`](../../docs/core_catalog/bindings/audio.lm2#L3127)
- [`audio\drwav_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3207)
- [`audio\drwav_write_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L3212)
- [`audio\drwav_write_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L3217)
- [`audio\drwav_write_raw`](../../docs/core_catalog/bindings/audio.lm2#L3576)
- [`audio\jo_read_mp1`](../../docs/core_catalog/bindings/audio.lm2#L43151)
- [`audio\ma_encoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47508)
- [`audio\ma_encoder_init`](../../docs/core_catalog/bindings/audio.lm2#L43227)
- [`audio\ma_encoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L49596)
- [`audio\ma_encoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L49601)
- [`audio\ma_encoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L51248)
- [`audio\ma_encoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L51253)
- [`audio\ma_encoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49347)
- [`audio\ma_encoder_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46968)
- [`audio\ma_resource_manager_register_encoded_data`](../../docs/core_catalog/bindings/audio.lm2#L46151)
- [`audio\ma_resource_manager_register_encoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L46156)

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

- [`audio\ma_linear_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47590)
- [`audio\ma_linear_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L46005)
- [`audio\ma_linear_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48333)
- [`audio\ma_linear_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L50609)
- [`audio\ma_linear_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L50614)
- [`audio\ma_linear_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L46022)
- [`audio\ma_linear_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L48122)
- [`audio\ma_linear_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48589)
- [`audio\ma_linear_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50664)
- [`audio\ma_linear_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L50619)
- [`audio\ma_linear_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L45874)
- [`audio\ma_linear_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L44069)
- [`audio\ma_linear_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50645)
- [`audio\ma_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47604)
- [`audio\ma_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L46010)
- [`audio\ma_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48373)
- [`audio\ma_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L50624)
- [`audio\ma_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L50629)
- [`audio\ma_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L46027)
- [`audio\ma_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L48127)
- [`audio\ma_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48594)
- [`audio\ma_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50669)
- [`audio\ma_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L50634)
- [`audio\ma_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L45879)
- [`audio\ma_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L44058)
- [`audio\ma_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50650)

<a id="purpose-mixing"></a>
## Смешивание и обработка сэмплов

| Аргументы | Назначение и использование |
| --- | --- |
| `pDst`, `pSrc`, `dst`, `src`, `pFramesIn`, `pFramesOut`, `pSamplesIn`, `pSamplesOut` | Исходные и результирующие буферы; операции смешивания добавляют вклад к уже имеющимся данным назначения. |
| `pFrames`, `pSamples` | Данные, которые операции масштабирования меняют на месте. |
| `frameCount`, `channels`, `sampleCount`, `count` | `frameCount × channels` даёт число отсчётов; `sampleCount`/`count` в операциях над отсчётами уже считают отдельные значения. |
| `factor`, `volume` | Множитель амплитуды; `volume` задаёт линейное усиление. |
| `format`, `len` | Формат отсчёта; в `SDL_MixAudio` длина `len` задаётся в байтах. |

- [`audio\MixAudio`](../../docs/core_catalog/bindings/audio.lm2#L61492)
- [`audio\SetAudioPostmixCallback`](../../docs/core_catalog/bindings/audio.lm2#L61255) — Задать callback перед передачей данных аудиоустройству.
- [`audio\ma_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L45346)
- [`audio\ma_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45739)
- [`audio\ma_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L45492)
- [`audio\ma_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L45497)
- [`audio\ma_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L45502)
- [`audio\ma_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L45507)
- [`audio\ma_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L45512)
- [`audio\ma_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L45351)
- [`audio\ma_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L45356)
- [`audio\ma_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L45361)
- [`audio\ma_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L45366)
- [`audio\ma_blend_f32`](../../docs/core_catalog/bindings/audio.lm2#L46663)
- [`audio\ma_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46811)
- [`audio\ma_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L46088)
- [`audio\ma_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L46093)
- [`audio\ma_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L46098)
- [`audio\ma_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L46103)
- [`audio\ma_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L46108)
- [`audio\ma_copy_and_apply_volume_and_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46700)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L46729)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L46734)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L46739)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L46744)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L46749)
- [`audio\ma_copy_and_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L46762)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46715)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L46628)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L46633)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L46638)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L46643)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L46648)
- [`audio\ma_copy_and_apply_volume_factor_per_channel_f32`](../../docs/core_catalog/bindings/audio.lm2#L46518)
- [`audio\ma_copy_and_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L46767)
- [`audio\ma_copy_and_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L46772)
- [`audio\ma_copy_and_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L46777)
- [`audio\ma_copy_and_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L46782)
- [`audio\ma_copy_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46797)
- [`audio\ma_mix_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L46614)
- [`audio\ma_volume_db_to_linear`](../../docs/core_catalog/bindings/audio.lm2#L43186)
- [`audio\ma_volume_linear_to_db`](../../docs/core_catalog/bindings/audio.lm2#L43176)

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
