# Буферы и источники данных

Буферы и источники данных — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Источник данных предоставляет PCM через общий интерфейс чтения и позиционирования. Обычный буфер хранит готовые кадры, кольцевой буфер связывает производителя и потребителя, а менеджер ресурсов управляет загруженными и потоковыми источниками.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Создание аудиоустройств и обработка PCM с явным владением. |

<a id="purpose-buffers"></a>
## Буферы и источники данных


<a id="family-audio-buffer"></a>
### Буферы PCM

| Аргументы | Назначение и использование |
| --- | --- |
| `pAudioBuffer`, `pAudioBufferRef`, `pPagedAudioBuffer` | Состояние PCM-буфера, ссылки на внешний буфер либо последовательности страниц. |
| `pData`, `pInitialData`, `format`, `channels` | Исходные PCM-данные, формат отсчёта и число каналов. |
| `frameCount`, `sizeInFrames`, `pageSizeInFrames`, `frameIndex` | Количество и позиции задаются в PCM-кадрах, включая все каналы. |
| `ppFramesOut`, `pFrameCount`, `pFramesOut`, `pCursor`, `pLength`, `pAvailableFrames` | `map` возвращает участок буфера и его доступную длину; свойства позиции/длины тоже выражены в PCM-кадрах. |
| `pConfig`, `pAllocationCallbacks` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_paged_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15630)
- [`audio\ma_audio_buffer_alloc_and_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8687)
- [`audio\ma_audio_buffer_at_end`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8700)
- [`audio\ma_audio_buffer_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8712)
- [`audio\ma_audio_buffer_get_available_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8728)
- [`audio\ma_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8741)
- [`audio\ma_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8754)
- [`audio\ma_audio_buffer_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8767)
- [`audio\ma_audio_buffer_init_copy`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8780)
- [`audio\ma_audio_buffer_map`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8793)
- [`audio\ma_audio_buffer_ref_at_end`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8822)
- [`audio\ma_audio_buffer_ref_get_available_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8834)
- [`audio\ma_audio_buffer_ref_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8847)
- [`audio\ma_audio_buffer_ref_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8860)
- [`audio\ma_audio_buffer_ref_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8873)
- [`audio\ma_audio_buffer_ref_map`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8889)
- [`audio\ma_audio_buffer_ref_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8918)
- [`audio\ma_audio_buffer_ref_set_data`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8931)
- [`audio\ma_audio_buffer_ref_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8945)
- [`audio\ma_audio_buffer_ref_unmap`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8957)
- [`audio\ma_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8970)
- [`audio\ma_audio_buffer_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8983)
- [`audio\ma_audio_buffer_uninit_and_free`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L8995)
- [`audio\ma_audio_buffer_unmap`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9007)
- [`audio\ma_paged_audio_buffer_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15457)
- [`audio\ma_paged_audio_buffer_data_allocate_and_append_page`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15469)
- [`audio\ma_paged_audio_buffer_data_allocate_page`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15484)
- [`audio\ma_paged_audio_buffer_data_append_page`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15500)
- [`audio\ma_paged_audio_buffer_data_free_page`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15513)
- [`audio\ma_paged_audio_buffer_data_get_head`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15527)
- [`audio\ma_paged_audio_buffer_data_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15539)
- [`audio\ma_paged_audio_buffer_data_get_tail`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15552)
- [`audio\ma_paged_audio_buffer_data_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15564)
- [`audio\ma_paged_audio_buffer_data_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15578)
- [`audio\ma_paged_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15591)
- [`audio\ma_paged_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15604)
- [`audio\ma_paged_audio_buffer_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15617)
- [`audio\ma_paged_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15645)
- [`audio\ma_paged_audio_buffer_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15658)


<a id="family-audio-memory"></a>
### Память

**Аргументы:** `audio` — Загруженные аудиоданные cute_sound, память которых освобождается этим вызовом.

- [`audio\cs_free_audio_source`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L507)


<a id="family-audio-buffer-size"></a>
### Размеры и длительность буферов

| Аргументы | Назначение и использование |
| --- | --- |
| `sampleRate`, `nativeSampleRate` | Частоты дискретизации в Hz для перевода между длительностью и числом PCM-кадров. |
| `bufferSizeInMilliseconds`, `bufferSizeInFrames` | Размер буфера в миллисекундах либо PCM-кадрах. |
| `pDescriptor`, `performanceProfile` | Описание устройства и профиль задержки/производительности для выбора размера буфера. |

- [`audio\ma_calculate_buffer_size_in_frames_from_descriptor`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9496)
- [`audio\ma_calculate_buffer_size_in_frames_from_milliseconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9510)
- [`audio\ma_calculate_buffer_size_in_milliseconds_from_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9523)


<a id="family-audio-source"></a>
### Общий интерфейс источника

| Аргументы | Назначение и использование |
| --- | --- |
| `pDataSource`, `pDataSourceNode`, `pNodeGraph` | Источник PCM, представляющий его узел и граф узла. |
| `frameCount`, `secondCount`, `pFramesSeeked`, `pCursor`, `pLength` | Позиции/длины в PCM-кадрах; `secondCount` отдельно задаёт смещение в секундах. |
| `pLoopBegInFrames`, `pLoopEndInFrames`, `pRangeBegInFrames`, `pRangeEndInFrames`, `isLooping` | Границы доступного участка и повторяемого цикла; `isLooping` включает повторение. |
| `pFormat`, `pChannels`, `pSampleRate`, `pChannelMap`, `channelMapCap` | Выходные свойства PCM; частота — Hz, вместимость карты — число каналов. |
| `pConfig`, `pAllocationCallbacks` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_data_source_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10602)
- [`audio\ma_data_source_get_current`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10613)
- [`audio\ma_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10625)
- [`audio\ma_data_source_get_cursor_in_seconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10638)
- [`audio\ma_data_source_get_data_format`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10651)
- [`audio\ma_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10668)
- [`audio\ma_data_source_get_length_in_seconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10681)
- [`audio\ma_data_source_get_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10694)
- [`audio\ma_data_source_get_next`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10708)
- [`audio\ma_data_source_get_next_callback`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10720)
- [`audio\ma_data_source_get_range_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10732)
- [`audio\ma_data_source_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10746)
- [`audio\ma_data_source_is_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10759)
- [`audio\ma_data_source_node_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10771)
- [`audio\ma_data_source_node_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10783)
- [`audio\ma_data_source_node_is_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10798)
- [`audio\ma_data_source_node_set_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10810)
- [`audio\ma_data_source_node_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10823)
- [`audio\ma_data_source_seek_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10851)
- [`audio\ma_data_source_seek_seconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10865)
- [`audio\ma_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10879)
- [`audio\ma_data_source_seek_to_second`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10892)
- [`audio\ma_data_source_set_current`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10905)
- [`audio\ma_data_source_set_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10918)
- [`audio\ma_data_source_set_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10932)
- [`audio\ma_data_source_set_next`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10945)
- [`audio\ma_data_source_set_next_callback`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10958)
- [`audio\ma_data_source_set_range_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10971)
- [`audio\ma_data_source_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10985)


<a id="family-audio-ring"></a>
### Кольцевые буферы

| Аргументы | Назначение и использование |
| --- | --- |
| `pRB` | Состояние кольцевого буфера с отдельными позициями чтения и записи. |
| `bufferSizeInBytes`, `sizeInBytes`, `subbufferSizeInBytes`, `subbufferStrideInBytes`, `offsetInBytes` | Размеры, смещения и шаг между подбуферами выражены в байтах. |
| `ppBufferOut`, `pSizeInBytes` | `acquire` получает запрошенный размер, возвращает доступный непрерывный участок и его фактический размер. |
| `pBuffer` | В `commit` передаётся участок, полученный от `acquire`; указанное количество сдвигает позицию чтения или записи. |
| `subbufferCount`, `subbufferIndex` | Количество подбуферов и индекс нужного подбуфера. |
| `pOptionalPreallocatedBuffer`, `pAllocationCallbacks` | Готовая память буфера либо функции для её выделения. |
| `sampleRate` | Формат одного отсчёта, число каналов и частота дискретизации в Hz; варианты In/Out задают стороны преобразования. |

- [`audio\ma_duplex_rb_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11861)
- [`audio\ma_duplex_rb_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11879)
- [`audio\ma_rb_acquire_read`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16644)
- [`audio\ma_rb_acquire_write`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16658)
- [`audio\ma_rb_available_read`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16672)
- [`audio\ma_rb_available_write`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16684)
- [`audio\ma_rb_commit_read`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16696)
- [`audio\ma_rb_commit_write`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16709)
- [`audio\ma_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16722)
- [`audio\ma_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16735)
- [`audio\ma_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16749)
- [`audio\ma_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16761)
- [`audio\ma_rb_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16773)
- [`audio\ma_rb_init_ex`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16788)
- [`audio\ma_rb_pointer_distance`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16805)
- [`audio\ma_rb_reset`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16817)
- [`audio\ma_rb_seek_read`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16829)
- [`audio\ma_rb_seek_write`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16842)
- [`audio\ma_rb_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16855)


<a id="family-audio-resource"></a>
### Управление ресурсами

| Аргументы | Назначение и использование |
| --- | --- |
| `pResourceManager`, `pDataBuffer`, `pDataSource`, `pDataStream` | Менеджер ресурсов и связанный с ним буфер, источник либо поток. |
| `pFilePath`, `pName`, `flags`, `pConfig` | Файл или имя ресурса, режим загрузки и настройки объекта. |
| `pNotifications`, `pJob` | Уведомления о завершении этапов загрузки и задание очереди менеджера. |
| `frameIndex`, `pAvailableFrames`, `pCursor`, `pLength` | Позиция и размеры доступного PCM в кадрах. |
| `pFormat`, `pChannels`, `pSampleRate`, `pChannelMap`, `channelMapCap` | Места для формата, каналов и частоты в Hz; карта каналов имеет вместимость `channelMapCap`. |
| `isLooping` | Включает повторение источника при достижении конца. |

- [`audio\ma_resource_manager_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17058)
- [`audio\ma_resource_manager_data_buffer_get_available_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17069)
- [`audio\ma_resource_manager_data_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17082)
- [`audio\ma_resource_manager_data_buffer_get_data_format`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17095)
- [`audio\ma_resource_manager_data_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17112)
- [`audio\ma_resource_manager_data_buffer_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17125)
- [`audio\ma_resource_manager_data_buffer_init_copy`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17141)
- [`audio\ma_resource_manager_data_buffer_init_ex`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17155)
- [`audio\ma_resource_manager_data_buffer_init_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17169)
- [`audio\ma_resource_manager_data_buffer_is_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17185)
- [`audio\ma_resource_manager_data_buffer_result`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17212)
- [`audio\ma_resource_manager_data_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17224)
- [`audio\ma_resource_manager_data_buffer_set_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17237)
- [`audio\ma_resource_manager_data_buffer_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17250)
- [`audio\ma_resource_manager_data_source_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17262)
- [`audio\ma_resource_manager_data_source_get_available_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17273)
- [`audio\ma_resource_manager_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17286)
- [`audio\ma_resource_manager_data_source_get_data_format`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17299)
- [`audio\ma_resource_manager_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17316)
- [`audio\ma_resource_manager_data_source_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17329)
- [`audio\ma_resource_manager_data_source_init_copy`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17345)
- [`audio\ma_resource_manager_data_source_init_ex`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17359)
- [`audio\ma_resource_manager_data_source_init_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17373)
- [`audio\ma_resource_manager_data_source_is_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17389)
- [`audio\ma_resource_manager_data_source_result`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17416)
- [`audio\ma_resource_manager_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17428)
- [`audio\ma_resource_manager_data_source_set_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17441)
- [`audio\ma_resource_manager_data_source_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17454)
- [`audio\ma_resource_manager_data_stream_get_available_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17466)
- [`audio\ma_resource_manager_data_stream_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17479)
- [`audio\ma_resource_manager_data_stream_get_data_format`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17492)
- [`audio\ma_resource_manager_data_stream_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17509)
- [`audio\ma_resource_manager_data_stream_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17522)
- [`audio\ma_resource_manager_data_stream_init_ex`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17538)
- [`audio\ma_resource_manager_data_stream_init_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17552)
- [`audio\ma_resource_manager_data_stream_is_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17568)
- [`audio\ma_resource_manager_data_stream_result`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17595)
- [`audio\ma_resource_manager_data_stream_seek_to_pcm_frame`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17607)
- [`audio\ma_resource_manager_data_stream_set_looping`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17620)
- [`audio\ma_resource_manager_data_stream_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17633)
- [`audio\ma_resource_manager_get_log`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17645)
- [`audio\ma_resource_manager_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17657)
- [`audio\ma_resource_manager_next_job`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17670)
- [`audio\ma_resource_manager_pipeline_notifications_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17683)
- [`audio\ma_resource_manager_post_job`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17694)
- [`audio\ma_resource_manager_post_job_quit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17707)
- [`audio\ma_resource_manager_process_job`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17719)
- [`audio\ma_resource_manager_process_next_job`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17732)
- [`audio\ma_resource_manager_register_file`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17810)
- [`audio\ma_resource_manager_register_file_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17824)
- [`audio\ma_resource_manager_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17838)
- [`audio\ma_resource_manager_unregister_data`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17850)
- [`audio\ma_resource_manager_unregister_data_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17863)
- [`audio\ma_resource_manager_unregister_file`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17876)
- [`audio\ma_resource_manager_unregister_file_w`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L17889)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
