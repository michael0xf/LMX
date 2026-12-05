# Форматы сэмплов и каналы

Форматы сэмплов и каналы — библиотеки miniaudio и SDL 3.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Преобразование формата меняет представление отсчёта; преобразование каналов меняет их число или порядок. Общий преобразователь данных объединяет эти шаги с изменением частоты дискретизации и сообщает, сколько входных и выходных кадров обработано.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L43170) | Создание аудиоустройств и обработка PCM с явным владением. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L61224) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`audio\ConvertAudioSamples`](../../docs/core_catalog/bindings/audio.lm2#L61462) — Преобразовать аудиоданные из одного формата в другой.
- [`audio\GetAudioFormatName`](../../docs/core_catalog/bindings/audio.lm2#L61558) — Получить читаемое имя аудиоформата.
- [`audio\GetSilenceValueForFormat`](../../docs/core_catalog/bindings/audio.lm2#L61563) — Получить байт заполнения `memset`, соответствующий тишине в аудиоформате.
- [`audio\ma_convert_frames`](../../docs/core_catalog/bindings/audio.lm2#L45617)
- [`audio\ma_convert_frames_ex`](../../docs/core_catalog/bindings/audio.lm2#L45425)
- [`audio\ma_convert_pcm_frames_format`](../../docs/core_catalog/bindings/audio.lm2#L45634)
- [`audio\ma_data_converter_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47549)
- [`audio\ma_data_converter_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L47310)
- [`audio\ma_data_converter_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L45933)
- [`audio\ma_data_converter_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48293)
- [`audio\ma_data_converter_get_input_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L47101)
- [`audio\ma_data_converter_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L48789)
- [`audio\ma_data_converter_get_output_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L47106)
- [`audio\ma_data_converter_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L48794)
- [`audio\ma_data_converter_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L45945)
- [`audio\ma_data_converter_init`](../../docs/core_catalog/bindings/audio.lm2#L47943)
- [`audio\ma_data_converter_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48446)
- [`audio\ma_data_converter_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48829)
- [`audio\ma_data_converter_reset`](../../docs/core_catalog/bindings/audio.lm2#L48799)
- [`audio\ma_data_converter_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L45778)
- [`audio\ma_data_converter_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L43796)
- [`audio\ma_data_converter_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48815)
- [`audio\ma_deinterleave_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43464)
- [`audio\ma_get_bytes_per_frame`](../../docs/core_catalog/bindings/audio.lm2#L47560)
- [`audio\ma_get_bytes_per_sample`](../../docs/core_catalog/bindings/audio.lm2#L47529)
- [`audio\ma_get_format_name`](../../docs/core_catalog/bindings/audio.lm2#L47534)
- [`audio\ma_interleave_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43478)
- [`audio\ma_offset_pcm_frames_const_ptr`](../../docs/core_catalog/bindings/audio.lm2#L45690)
- [`audio\ma_offset_pcm_frames_const_ptr_f32`](../../docs/core_catalog/bindings/audio.lm2#L45915)
- [`audio\ma_offset_pcm_frames_ptr`](../../docs/core_catalog/bindings/audio.lm2#L45695)
- [`audio\ma_offset_pcm_frames_ptr_f32`](../../docs/core_catalog/bindings/audio.lm2#L45920)
- [`audio\ma_pcm_convert`](../../docs/core_catalog/bindings/audio.lm2#L45650)
- [`audio\ma_pcm_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L46408)
- [`audio\ma_pcm_f32_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L46413)
- [`audio\ma_pcm_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L46418)
- [`audio\ma_pcm_f32_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L46423)
- [`audio\ma_pcm_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L46428)
- [`audio\ma_pcm_s16_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L46433)
- [`audio\ma_pcm_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L46438)
- [`audio\ma_pcm_s16_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L46443)
- [`audio\ma_pcm_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L46448)
- [`audio\ma_pcm_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L46453)
- [`audio\ma_pcm_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L46458)
- [`audio\ma_pcm_s24_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L46463)
- [`audio\ma_pcm_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L46468)
- [`audio\ma_pcm_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L46473)
- [`audio\ma_pcm_s32_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L46478)
- [`audio\ma_pcm_s32_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L46483)
- [`audio\ma_pcm_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L46488)
- [`audio\ma_pcm_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L46493)
- [`audio\ma_pcm_u8_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L46498)
- [`audio\ma_pcm_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L46503)
- [`audio\ma_silence_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45677)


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

- [`audio\ma_channel_converter_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43542)
- [`audio\ma_channel_converter_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48288)
- [`audio\ma_channel_converter_get_input_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L47091)
- [`audio\ma_channel_converter_get_output_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L47096)
- [`audio\ma_channel_converter_init`](../../docs/core_catalog/bindings/audio.lm2#L47938)
- [`audio\ma_channel_converter_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48441)
- [`audio\ma_channel_converter_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46201)
- [`audio\ma_channel_converter_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48810)
- [`audio\ma_channel_map_copy`](../../docs/core_catalog/bindings/audio.lm2#L46120)
- [`audio\ma_channel_map_copy_or_default`](../../docs/core_catalog/bindings/audio.lm2#L47230)
- [`audio\ma_channel_map_get_channel`](../../docs/core_catalog/bindings/audio.lm2#L45766)
- [`audio\ma_channel_map_init_blank`](../../docs/core_catalog/bindings/audio.lm2#L44667)
- [`audio\ma_channel_map_init_standard`](../../docs/core_catalog/bindings/audio.lm2#L43729)
- [`audio\ma_channel_map_is_blank`](../../docs/core_catalog/bindings/audio.lm2#L44672)
- [`audio\ma_channel_map_is_equal`](../../docs/core_catalog/bindings/audio.lm2#L46076)
- [`audio\ma_channel_map_is_valid`](../../docs/core_catalog/bindings/audio.lm2#L44677)
- [`audio\ma_channel_map_to_string`](../../docs/core_catalog/bindings/audio.lm2#L45540)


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

- [`audio\ma_pcm_rb_acquire_read`](../../docs/core_catalog/bindings/audio.lm2#L50594)
- [`audio\ma_pcm_rb_acquire_write`](../../docs/core_catalog/bindings/audio.lm2#L50599)
- [`audio\ma_pcm_rb_available_read`](../../docs/core_catalog/bindings/audio.lm2#L50485)
- [`audio\ma_pcm_rb_available_write`](../../docs/core_catalog/bindings/audio.lm2#L50490)
- [`audio\ma_pcm_rb_commit_read`](../../docs/core_catalog/bindings/audio.lm2#L45104)
- [`audio\ma_pcm_rb_commit_write`](../../docs/core_catalog/bindings/audio.lm2#L45109)
- [`audio\ma_pcm_rb_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L50495)
- [`audio\ma_pcm_rb_get_format`](../../docs/core_catalog/bindings/audio.lm2#L50500)
- [`audio\ma_pcm_rb_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L50505)
- [`audio\ma_pcm_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/audio.lm2#L45120)
- [`audio\ma_pcm_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/audio.lm2#L45993)
- [`audio\ma_pcm_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/audio.lm2#L50510)
- [`audio\ma_pcm_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/audio.lm2#L50515)
- [`audio\ma_pcm_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L43650)
- [`audio\ma_pcm_rb_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L43526)
- [`audio\ma_pcm_rb_pointer_distance`](../../docs/core_catalog/bindings/audio.lm2#L50520)
- [`audio\ma_pcm_rb_reset`](../../docs/core_catalog/bindings/audio.lm2#L50525)
- [`audio\ma_pcm_rb_seek_read`](../../docs/core_catalog/bindings/audio.lm2#L45077)
- [`audio\ma_pcm_rb_seek_write`](../../docs/core_catalog/bindings/audio.lm2#L45082)
- [`audio\ma_pcm_rb_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L45093)
- [`audio\ma_pcm_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50530)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
