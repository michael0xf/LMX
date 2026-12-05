# Форматы сэмплов и каналы

Форматы сэмплов и каналы — библиотеки miniaudio и SDL 3.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Преобразование формата меняет представление отсчёта; преобразование каналов меняет их число или порядок. Общий преобразователь данных объединяет эти шаги с изменением частоты дискретизации и сообщает, сколько входных и выходных кадров обработано.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Создание аудиоустройств и обработка PCM с явным владением. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-conversion"></a>
## Форматы сэмплов и каналы


<a id="family-audio-convert"></a>
### Формат отсчётов

| Аргументы | Назначение и использование |
| --- | --- |
| `pFramesIn`, `pFramesOut`, `pIn`, `pOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `format`, `formatIn`, `formatOut`, `channels`, `channelsIn`, `channelsOut`, `sampleRateIn`, `sampleRateOut` | Формат одного отсчёта, число каналов и частота дискретизации в Hz; варианты In/Out задают стороны преобразования. |
| `count`, `frameCount`, `frameCountIn`, `frameCountOut`, `offsetInFrames` | `count` в преобразованиях формата считает отдельные отсчёты; параметры с `Frames` и `frameCount` — PCM-кадры. |
| `ditherMode` | Режим dithering при уменьшении разрядности. |
| `pConverter`, `pConfig` | Состояние преобразователя и настройки входного/выходного форматов. |

- [`audio\SDL_ConvertAudioSamples`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44344) — Преобразовать аудиоданные из одного формата в другой.
- [`audio\SDL_GetAudioFormatName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46513) — Получить читаемое имя аудиоформата.
- [`audio\SDL_GetSilenceValueForFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49799) — Получить байт заполнения `memset`, соответствующий тишине в аудиоформате.
- [`audio\ma_convert_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10034)
- [`audio\ma_convert_frames_ex`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10055)
- [`audio\ma_convert_pcm_frames_format`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10071)
- [`audio\ma_data_converter_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10385)
- [`audio\ma_data_converter_config_init_default`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10402)
- [`audio\ma_data_converter_get_expected_output_frame_count`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10413)
- [`audio\ma_data_converter_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10427)
- [`audio\ma_data_converter_get_input_channel_map`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10440)
- [`audio\ma_data_converter_get_input_latency`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10454)
- [`audio\ma_data_converter_get_output_channel_map`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10466)
- [`audio\ma_data_converter_get_output_latency`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10480)
- [`audio\ma_data_converter_get_required_input_frame_count`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10492)
- [`audio\ma_data_converter_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10506)
- [`audio\ma_data_converter_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10520)
- [`audio\ma_data_converter_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10534)
- [`audio\ma_data_converter_reset`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10550)
- [`audio\ma_data_converter_set_rate`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10562)
- [`audio\ma_data_converter_set_rate_ratio`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10576)
- [`audio\ma_data_converter_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10589)
- [`audio\ma_deinterleave_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11280)
- [`audio\ma_get_bytes_per_frame`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12970)
- [`audio\ma_get_bytes_per_sample`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12983)
- [`audio\ma_get_format_name`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13009)
- [`audio\ma_interleave_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13574)
- [`audio\ma_offset_pcm_frames_const_ptr`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15399)
- [`audio\ma_offset_pcm_frames_const_ptr_f32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15414)
- [`audio\ma_offset_pcm_frames_ptr`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15428)
- [`audio\ma_offset_pcm_frames_ptr_f32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15443)
- [`audio\ma_pcm_convert`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15761)
- [`audio\ma_pcm_f32_to_s16`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15778)
- [`audio\ma_pcm_f32_to_s24`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15793)
- [`audio\ma_pcm_f32_to_s32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15808)
- [`audio\ma_pcm_f32_to_u8`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15823)
- [`audio\ma_pcm_s16_to_f32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16114)
- [`audio\ma_pcm_s16_to_s24`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16129)
- [`audio\ma_pcm_s16_to_s32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16144)
- [`audio\ma_pcm_s16_to_u8`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16159)
- [`audio\ma_pcm_s24_to_f32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16174)
- [`audio\ma_pcm_s24_to_s16`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16189)
- [`audio\ma_pcm_s24_to_s32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16204)
- [`audio\ma_pcm_s24_to_u8`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16219)
- [`audio\ma_pcm_s32_to_f32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16234)
- [`audio\ma_pcm_s32_to_s16`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16249)
- [`audio\ma_pcm_s32_to_s24`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16264)
- [`audio\ma_pcm_s32_to_u8`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16279)
- [`audio\ma_pcm_u8_to_f32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16294)
- [`audio\ma_pcm_u8_to_s16`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16309)
- [`audio\ma_pcm_u8_to_s24`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16324)
- [`audio\ma_pcm_u8_to_s32`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16339)
- [`audio\ma_silence_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17963)


<a id="family-audio-channels"></a>
### Каналы и их расположение

| Аргументы | Назначение и использование |
| --- | --- |
| `pConverter`, `pConfig` | Состояние и настройки преобразования каналов. |
| `channels`, `channelsIn`, `channelsOut` | Число каналов исходного и результирующего PCM. |
| `pChannelMap`, `pChannelMapIn`, `pChannelMapOut`, `channelMapCap`, `channelMapCapOut` | Массивы назначений каналов и их вместимость в элементах. |
| `pIn`, `pOut`, `pFramesIn`, `pFramesOut`, `frameCount` | Буферы и число PCM-кадров; каждый входной/выходной кадр имеет своё число каналов. |
| `mixingMode` | Правило смешивания при несовпадении состава каналов. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_channel_converter_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9549)
- [`audio\ma_channel_converter_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9566)
- [`audio\ma_channel_converter_get_input_channel_map`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9579)
- [`audio\ma_channel_converter_get_output_channel_map`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9593)
- [`audio\ma_channel_converter_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9607)
- [`audio\ma_channel_converter_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9621)
- [`audio\ma_channel_converter_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9635)
- [`audio\ma_channel_converter_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9650)
- [`audio\ma_channel_map_copy`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9677)
- [`audio\ma_channel_map_copy_or_default`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9691)
- [`audio\ma_channel_map_get_channel`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9721)
- [`audio\ma_channel_map_init_blank`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9735)
- [`audio\ma_channel_map_init_standard`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9748)
- [`audio\ma_channel_map_is_blank`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9763)
- [`audio\ma_channel_map_is_equal`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9776)
- [`audio\ma_channel_map_is_valid`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9790)
- [`audio\ma_channel_map_to_string`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9803)


<a id="family-audio-ring"></a>
### Кольцевые буферы

| Аргументы | Назначение и использование |
| --- | --- |
| `pRB` | Состояние кольцевого буфера с отдельными позициями чтения и записи. |
| `bufferSizeInFrames`, `sizeInFrames`, `subbufferSizeInFrames`, `subbufferStrideInFrames`, `offsetInFrames` | Размеры, смещения и шаг между подбуферами выражены в PCM-кадрах. |
| `ppBufferOut`, `pSizeInFrames` | `acquire` получает запрошенный размер, возвращает доступный непрерывный участок и его фактический размер. |
| `pBuffer` | В `commit` передаётся участок, полученный от `acquire`; указанное количество сдвигает позицию чтения или записи. |
| `subbufferCount`, `subbufferIndex` | Количество подбуферов и индекс нужного подбуфера. |
| `pOptionalPreallocatedBuffer`, `pAllocationCallbacks` | Готовая память буфера либо функции для её выделения. |
| `format`, `channels`, `sampleRate` | Формат одного отсчёта, число каналов и частота дискретизации в Hz; варианты In/Out задают стороны преобразования. |

- [`audio\ma_pcm_rb_acquire_read`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15838)
- [`audio\ma_pcm_rb_acquire_write`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15852)
- [`audio\ma_pcm_rb_available_read`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15866)
- [`audio\ma_pcm_rb_available_write`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15878)
- [`audio\ma_pcm_rb_commit_read`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15890)
- [`audio\ma_pcm_rb_commit_write`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15903)
- [`audio\ma_pcm_rb_get_channels`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15916)
- [`audio\ma_pcm_rb_get_format`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15928)
- [`audio\ma_pcm_rb_get_sample_rate`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15940)
- [`audio\ma_pcm_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15952)
- [`audio\ma_pcm_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15965)
- [`audio\ma_pcm_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15979)
- [`audio\ma_pcm_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15991)
- [`audio\ma_pcm_rb_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16003)
- [`audio\ma_pcm_rb_init_ex`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16020)
- [`audio\ma_pcm_rb_pointer_distance`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16039)
- [`audio\ma_pcm_rb_reset`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16051)
- [`audio\ma_pcm_rb_seek_read`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16063)
- [`audio\ma_pcm_rb_seek_write`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16076)
- [`audio\ma_pcm_rb_set_sample_rate`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16089)
- [`audio\ma_pcm_rb_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16102)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
