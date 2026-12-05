# Звук

Звук — библиотеки cute_sound, dr_flac, dr_mp3, dr_wav, jo_mp1, miniaudio, minimp3, SDL 3 и TinySoundFont.

[Все группы операторов](../operators.ru.md)

Группа: `audio`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| dr_wav | [Справка](../../docs/core_catalog/bindings/media_dr_wav.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_dr_wav.lm3) | [Каталог](../../docs/core_catalog/catalog/media_dr_wav.lmx) |
| jo_mp1 | [Справка](../../docs/core_catalog/bindings/media_jo_mp1.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_jo_mp1.lm3) | [Каталог](../../docs/core_catalog/catalog/media_jo_mp1.lmx) |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_miniaudio.lm3) | [Каталог](../../docs/core_catalog/catalog/media_miniaudio.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

## Связанные группы

- [Обработка сигналов](audio-dsp.ru.md) — `audio\dsp`.
- [Передача данных через звук](audio-modem.ru.md) — `audio\modem`.

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Устройства и потоки](audio--devices.ru.md) | 90 |
| [Звуковой движок и граф обработки](audio--engine.ru.md) | 83 |
| [Файлы, контейнеры и позиционирование](audio--files.ru.md) | 61 |
| [Чтение и декодирование](audio--decoding.ru.md) | 143 |
| [Буферы и источники данных](audio--buffers.ru.md) | 145 |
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

- [`audio\drwav_init_file_write`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L222)
- [`audio\drwav_init_file_write_sequential`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L225)
- [`audio\drwav_init_file_write_sequential_pcm_frames`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L226)
- [`audio\drwav_init_file_write_sequential_pcm_frames_w`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L227)
- [`audio\drwav_init_file_write_sequential_w`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L228)
- [`audio\drwav_init_file_write_w`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L229)
- [`audio\drwav_init_memory_write`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L234)
- [`audio\drwav_init_memory_write_sequential`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L236)
- [`audio\drwav_init_memory_write_sequential_pcm_frames`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L237)
- [`audio\drwav_init_write`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L239)
- [`audio\drwav_init_write_sequential`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L241)
- [`audio\drwav_init_write_sequential_pcm_frames`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L242)
- [`audio\drwav_init_write_with_metadata`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L243)
- [`audio\drwav_target_write_size_bytes`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L308)
- [`audio\drwav_write_pcm_frames`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L319)
- [`audio\drwav_write_pcm_frames_be`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L320)
- [`audio\drwav_write_pcm_frames_le`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L321)
- [`audio\drwav_write_raw`](../../docs/core_catalog/catalog/media_dr_wav.lmx#L323)
- [`audio\jo_read_mp1`](../../docs/core_catalog/catalog/media_jo_mp1.lmx#L43)
- [`audio\ma_encoder_config_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2540)
- [`audio\ma_encoder_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2541)
- [`audio\ma_encoder_init_file`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2543)
- [`audio\ma_encoder_init_file_w`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2544)
- [`audio\ma_encoder_init_vfs`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2546)
- [`audio\ma_encoder_init_vfs_w`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2547)
- [`audio\ma_encoder_uninit`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2550)
- [`audio\ma_encoder_write_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2552)
- [`audio\ma_resource_manager_register_encoded_data`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3615)
- [`audio\ma_resource_manager_register_encoded_data_w`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3617)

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

[Пример и проверка результата](../../docs/core_catalog/bindings/media_jo_mp1.help.lmx)

<a id="purpose-resampling"></a>
## Изменение частоты дискретизации

- [`audio\ma_linear_resampler_config_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2867)
- [`audio\ma_linear_resampler_get_expected_output_frame_count`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2868)
- [`audio\ma_linear_resampler_get_heap_size`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2870)
- [`audio\ma_linear_resampler_get_input_latency`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2871)
- [`audio\ma_linear_resampler_get_output_latency`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2872)
- [`audio\ma_linear_resampler_get_required_input_frame_count`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2873)
- [`audio\ma_linear_resampler_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2874)
- [`audio\ma_linear_resampler_init_preallocated`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2875)
- [`audio\ma_linear_resampler_process_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2879)
- [`audio\ma_linear_resampler_reset`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2886)
- [`audio\ma_linear_resampler_set_rate`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2887)
- [`audio\ma_linear_resampler_set_rate_ratio`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2889)
- [`audio\ma_linear_resampler_uninit`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2890)
- [`audio\ma_resampler_config_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3457)
- [`audio\ma_resampler_get_expected_output_frame_count`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3459)
- [`audio\ma_resampler_get_heap_size`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3460)
- [`audio\ma_resampler_get_input_latency`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3461)
- [`audio\ma_resampler_get_output_latency`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3462)
- [`audio\ma_resampler_get_required_input_frame_count`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3463)
- [`audio\ma_resampler_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3465)
- [`audio\ma_resampler_init_preallocated`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3466)
- [`audio\ma_resampler_process_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3467)
- [`audio\ma_resampler_reset`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3468)
- [`audio\ma_resampler_set_rate`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3469)
- [`audio\ma_resampler_set_rate_ratio`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3470)
- [`audio\ma_resampler_uninit`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L3471)

<a id="purpose-mixing"></a>
## Смешивание и обработка сэмплов

- [`audio\SDL_MixAudio`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5622)
- [`audio\SDL_SetAudioPostmixCallback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5888) — Задать callback перед передачей данных аудиоустройству.
- [`audio\ma_apply_volume_factor_f32`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L871)
- [`audio\ma_apply_volume_factor_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L872)
- [`audio\ma_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L873)
- [`audio\ma_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L874)
- [`audio\ma_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L875)
- [`audio\ma_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L876)
- [`audio\ma_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L877)
- [`audio\ma_apply_volume_factor_s16`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L878)
- [`audio\ma_apply_volume_factor_s24`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L879)
- [`audio\ma_apply_volume_factor_s32`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L880)
- [`audio\ma_apply_volume_factor_u8`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L881)
- [`audio\ma_blend_f32`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1229)
- [`audio\ma_clip_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1334)
- [`audio\ma_clip_samples_f32`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1338)
- [`audio\ma_clip_samples_s16`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1339)
- [`audio\ma_clip_samples_s24`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1340)
- [`audio\ma_clip_samples_s32`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1341)
- [`audio\ma_clip_samples_u8`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1342)
- [`audio\ma_copy_and_apply_volume_and_clip_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1479)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_f32`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1480)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_s16`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1481)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_s24`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1482)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_s32`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1483)
- [`audio\ma_copy_and_apply_volume_and_clip_samples_u8`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1484)
- [`audio\ma_copy_and_apply_volume_factor_f32`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1485)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1486)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1487)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1488)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1489)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1490)
- [`audio\ma_copy_and_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1491)
- [`audio\ma_copy_and_apply_volume_factor_per_channel_f32`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1492)
- [`audio\ma_copy_and_apply_volume_factor_s16`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1493)
- [`audio\ma_copy_and_apply_volume_factor_s24`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1494)
- [`audio\ma_copy_and_apply_volume_factor_s32`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1495)
- [`audio\ma_copy_and_apply_volume_factor_u8`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1496)
- [`audio\ma_copy_pcm_frames`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1498)
- [`audio\ma_mix_pcm_frames_f32`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2977)
- [`audio\ma_volume_db_to_linear`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L4056)
- [`audio\ma_volume_linear_to_db`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L4057)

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

[Пример и проверка результата](../../docs/core_catalog/bindings/media_miniaudio.help.lmx)

[Все группы операторов](../operators.ru.md)
