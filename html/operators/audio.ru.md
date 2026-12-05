# Звук

Звук — библиотеки cute_sound, dr_flac, dr_mp3, dr_wav, jo_mp1, miniaudio, minimp3, SDL 3 и TinySoundFont.

[Все группы операторов](../operators.ru.md)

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

- `audio\drwav_init_file_write`
- `audio\drwav_init_file_write_sequential`
- `audio\drwav_init_file_write_sequential_pcm_frames`
- `audio\drwav_init_file_write_sequential_pcm_frames_w`
- `audio\drwav_init_file_write_sequential_w`
- `audio\drwav_init_file_write_w`
- `audio\drwav_init_memory_write`
- `audio\drwav_init_memory_write_sequential`
- `audio\drwav_init_memory_write_sequential_pcm_frames`
- `audio\drwav_init_write`
- `audio\drwav_init_write_sequential`
- `audio\drwav_init_write_sequential_pcm_frames`
- `audio\drwav_init_write_with_metadata`
- `audio\drwav_target_write_size_bytes`
- `audio\drwav_write_pcm_frames`
- `audio\drwav_write_pcm_frames_be`
- `audio\drwav_write_pcm_frames_le`
- `audio\drwav_write_raw`
- `audio\jo_read_mp1`
- `audio\ma_encoder_config_init`
- `audio\ma_encoder_init`
- `audio\ma_encoder_init_file`
- `audio\ma_encoder_init_file_w`
- `audio\ma_encoder_init_vfs`
- `audio\ma_encoder_init_vfs_w`
- `audio\ma_encoder_uninit`
- `audio\ma_encoder_write_pcm_frames`
- `audio\ma_resource_manager_register_encoded_data`
- `audio\ma_resource_manager_register_encoded_data_w`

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

- `audio\ma_linear_resampler_config_init`
- `audio\ma_linear_resampler_get_expected_output_frame_count`
- `audio\ma_linear_resampler_get_heap_size`
- `audio\ma_linear_resampler_get_input_latency`
- `audio\ma_linear_resampler_get_output_latency`
- `audio\ma_linear_resampler_get_required_input_frame_count`
- `audio\ma_linear_resampler_init`
- `audio\ma_linear_resampler_init_preallocated`
- `audio\ma_linear_resampler_process_pcm_frames`
- `audio\ma_linear_resampler_reset`
- `audio\ma_linear_resampler_set_rate`
- `audio\ma_linear_resampler_set_rate_ratio`
- `audio\ma_linear_resampler_uninit`
- `audio\ma_resampler_config_init`
- `audio\ma_resampler_get_expected_output_frame_count`
- `audio\ma_resampler_get_heap_size`
- `audio\ma_resampler_get_input_latency`
- `audio\ma_resampler_get_output_latency`
- `audio\ma_resampler_get_required_input_frame_count`
- `audio\ma_resampler_init`
- `audio\ma_resampler_init_preallocated`
- `audio\ma_resampler_process_pcm_frames`
- `audio\ma_resampler_reset`
- `audio\ma_resampler_set_rate`
- `audio\ma_resampler_set_rate_ratio`
- `audio\ma_resampler_uninit`

<a id="purpose-mixing"></a>
## Смешивание и обработка сэмплов

- `audio\SDL_MixAudio`
- `audio\SDL_SetAudioPostmixCallback` — Задать callback перед передачей данных аудиоустройству.
- `audio\ma_apply_volume_factor_f32`
- `audio\ma_apply_volume_factor_pcm_frames`
- `audio\ma_apply_volume_factor_pcm_frames_f32`
- `audio\ma_apply_volume_factor_pcm_frames_s16`
- `audio\ma_apply_volume_factor_pcm_frames_s24`
- `audio\ma_apply_volume_factor_pcm_frames_s32`
- `audio\ma_apply_volume_factor_pcm_frames_u8`
- `audio\ma_apply_volume_factor_s16`
- `audio\ma_apply_volume_factor_s24`
- `audio\ma_apply_volume_factor_s32`
- `audio\ma_apply_volume_factor_u8`
- `audio\ma_blend_f32`
- `audio\ma_clip_pcm_frames`
- `audio\ma_clip_samples_f32`
- `audio\ma_clip_samples_s16`
- `audio\ma_clip_samples_s24`
- `audio\ma_clip_samples_s32`
- `audio\ma_clip_samples_u8`
- `audio\ma_copy_and_apply_volume_and_clip_pcm_frames`
- `audio\ma_copy_and_apply_volume_and_clip_samples_f32`
- `audio\ma_copy_and_apply_volume_and_clip_samples_s16`
- `audio\ma_copy_and_apply_volume_and_clip_samples_s24`
- `audio\ma_copy_and_apply_volume_and_clip_samples_s32`
- `audio\ma_copy_and_apply_volume_and_clip_samples_u8`
- `audio\ma_copy_and_apply_volume_factor_f32`
- `audio\ma_copy_and_apply_volume_factor_pcm_frames`
- `audio\ma_copy_and_apply_volume_factor_pcm_frames_f32`
- `audio\ma_copy_and_apply_volume_factor_pcm_frames_s16`
- `audio\ma_copy_and_apply_volume_factor_pcm_frames_s24`
- `audio\ma_copy_and_apply_volume_factor_pcm_frames_s32`
- `audio\ma_copy_and_apply_volume_factor_pcm_frames_u8`
- `audio\ma_copy_and_apply_volume_factor_per_channel_f32`
- `audio\ma_copy_and_apply_volume_factor_s16`
- `audio\ma_copy_and_apply_volume_factor_s24`
- `audio\ma_copy_and_apply_volume_factor_s32`
- `audio\ma_copy_and_apply_volume_factor_u8`
- `audio\ma_copy_pcm_frames`
- `audio\ma_mix_pcm_frames_f32`
- `audio\ma_volume_db_to_linear`
- `audio\ma_volume_linear_to_db`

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
