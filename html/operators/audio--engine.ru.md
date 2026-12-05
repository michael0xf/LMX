# Звуковой движок и граф обработки

Звуковой движок и граф обработки — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Звуковой движок объединяет источники, граф обработки и выход. Узлы соединяются выходными и входными шинами; чтение выходного узла протягивает обработку через граф. Параметры движка и узлов задаются при подготовке их конфигураций.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L1028) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L48473) | Создание аудиоустройств и обработка PCM с явным владением. |

<a id="purpose-engine"></a>
## Звуковой движок и граф обработки


<a id="family-audio-engine"></a>
### Движок

| Аргументы | Назначение и использование |
| --- | --- |
| `pEngine`, `pEngineNode` | Состояние движка и узла, принадлежащего его графу обработки. |
| `dt`, `globalTime` | `cs_update` получает прошедшее время `dt` в секундах. `globalTime` задаётся в PCM-кадрах либо миллисекундах согласно имени метода. |
| `pFilePath`, `pGroup`, `pNode`, `nodeInputBusIndex` | Звуковой файл, группа или узел назначения; `nodeInputBusIndex` выбирает входную шину. |
| `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `pFramesRead` | Число PCM-кадров: один кадр содержит по отсчёту каждого канала. `pFramesRead` получает фактически прочитанное число кадров. |
| `gainDB`, `volume` | Усиление в dB либо линейная громкость. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\cs_update`](../../docs/core_catalog/bindings/audio.lm2#L69826) — Обновить состояние; вызывать один раз на игровой такт.
- [`audio\ma_engine_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70242)
- [`audio\ma_engine_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L70244)
- [`audio\ma_engine_get_device`](../../docs/core_catalog/bindings/audio.lm2#L70245)
- [`audio\ma_engine_get_endpoint`](../../docs/core_catalog/bindings/audio.lm2#L70246)
- [`audio\ma_engine_get_gain_db`](../../docs/core_catalog/bindings/audio.lm2#L70247)
- [`audio\ma_engine_get_log`](../../docs/core_catalog/bindings/audio.lm2#L70249)
- [`audio\ma_engine_get_node_graph`](../../docs/core_catalog/bindings/audio.lm2#L70250)
- [`audio\ma_engine_get_resource_manager`](../../docs/core_catalog/bindings/audio.lm2#L70251)
- [`audio\ma_engine_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L70252)
- [`audio\ma_engine_get_time`](../../docs/core_catalog/bindings/audio.lm2#L70253)
- [`audio\ma_engine_get_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70254)
- [`audio\ma_engine_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70255)
- [`audio\ma_engine_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L70256)
- [`audio\ma_engine_init`](../../docs/core_catalog/bindings/audio.lm2#L70257)
- [`audio\ma_engine_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70270)
- [`audio\ma_engine_node_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70271)
- [`audio\ma_engine_node_init`](../../docs/core_catalog/bindings/audio.lm2#L70272)
- [`audio\ma_engine_node_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70273)
- [`audio\ma_engine_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70274)
- [`audio\ma_engine_play_sound`](../../docs/core_catalog/bindings/audio.lm2#L70275)
- [`audio\ma_engine_play_sound_ex`](../../docs/core_catalog/bindings/audio.lm2#L70276)
- [`audio\ma_engine_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70277)
- [`audio\ma_engine_set_gain_db`](../../docs/core_catalog/bindings/audio.lm2#L70278)
- [`audio\ma_engine_set_time`](../../docs/core_catalog/bindings/audio.lm2#L70279)
- [`audio\ma_engine_set_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70280)
- [`audio\ma_engine_set_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70281)
- [`audio\ma_engine_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L70282)
- [`audio\ma_engine_start`](../../docs/core_catalog/bindings/audio.lm2#L70283)
- [`audio\ma_engine_stop`](../../docs/core_catalog/bindings/audio.lm2#L70284)
- [`audio\ma_engine_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70285)


<a id="family-audio-gain"></a>
### Громкость и панорама

| Аргументы | Назначение и использование |
| --- | --- |
| `pGainer`, `pFader` | Состояние усилителя или плавного изменения громкости. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `format`, `channels`, `sampleRate` | Формат одного отсчёта, число каналов и частота дискретизации в Hz; варианты In/Out задают стороны преобразования. |
| `frameCount`, `lengthInFrames`, `startOffsetInFrames`, `smoothTimeInFrames` | Размер блока, длительность перехода, начальное смещение и время сглаживания в PCM-кадрах. |
| `volumeBeg`, `volumeEnd`, `pVolume` | Начальная/конечная линейная громкость; `pVolume` получает текущее общее усиление `gainer`. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_fader_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70290)
- [`audio\ma_fader_get_current_volume`](../../docs/core_catalog/bindings/audio.lm2#L70291)
- [`audio\ma_fader_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L70292)
- [`audio\ma_fader_init`](../../docs/core_catalog/bindings/audio.lm2#L70293)
- [`audio\ma_fader_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70294)
- [`audio\ma_fader_set_fade`](../../docs/core_catalog/bindings/audio.lm2#L70295)
- [`audio\ma_fader_set_fade_ex`](../../docs/core_catalog/bindings/audio.lm2#L70296)
- [`audio\ma_gainer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70303)
- [`audio\ma_gainer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70304)
- [`audio\ma_gainer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L70305)
- [`audio\ma_gainer_init`](../../docs/core_catalog/bindings/audio.lm2#L70306)
- [`audio\ma_gainer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70307)
- [`audio\ma_gainer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70308)
- [`audio\ma_gainer_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L70309)
- [`audio\ma_gainer_set_gains`](../../docs/core_catalog/bindings/audio.lm2#L70310)
- [`audio\ma_gainer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L70311)
- [`audio\ma_gainer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70312)


<a id="family-audio-graph"></a>
### Граф и узлы обработки

| Аргументы | Назначение и использование |
| --- | --- |
| `pNode`, `pOtherNode`, `pNodeGraph`, `pSplitterNode` | Узел, подключаемый к нему узел и граф, которому они принадлежат; splitter разветвляет сигнал. |
| `outputBusIndex`, `inputBusIndex`, `otherNodeInputBusIndex` | Индексы выходной и входной шин соединения. |
| `globalTime`, `globalTimeBeg`, `globalTimeEnd`, `state` | Момент или интервал в PCM-кадрах и состояние узла на этой временной шкале. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Выходной буфер, запрошенное число PCM-кадров и фактически полученное число. |
| `volume` | Линейная громкость выходной шины. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_node_attach_output_bus`](../../docs/core_catalog/bindings/audio.lm2#L70442)
- [`audio\ma_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70443)
- [`audio\ma_node_detach_all_output_buses`](../../docs/core_catalog/bindings/audio.lm2#L70444)
- [`audio\ma_node_detach_output_bus`](../../docs/core_catalog/bindings/audio.lm2#L70445)
- [`audio\ma_node_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70446)
- [`audio\ma_node_get_input_bus_count`](../../docs/core_catalog/bindings/audio.lm2#L70447)
- [`audio\ma_node_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L70448)
- [`audio\ma_node_get_node_graph`](../../docs/core_catalog/bindings/audio.lm2#L70449)
- [`audio\ma_node_get_output_bus_count`](../../docs/core_catalog/bindings/audio.lm2#L70450)
- [`audio\ma_node_get_output_bus_volume`](../../docs/core_catalog/bindings/audio.lm2#L70451)
- [`audio\ma_node_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L70452)
- [`audio\ma_node_get_state`](../../docs/core_catalog/bindings/audio.lm2#L70453)
- [`audio\ma_node_get_state_by_time`](../../docs/core_catalog/bindings/audio.lm2#L70454)
- [`audio\ma_node_get_state_by_time_range`](../../docs/core_catalog/bindings/audio.lm2#L70455)
- [`audio\ma_node_get_state_time`](../../docs/core_catalog/bindings/audio.lm2#L70456)
- [`audio\ma_node_get_time`](../../docs/core_catalog/bindings/audio.lm2#L70457)
- [`audio\ma_node_graph_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70458)
- [`audio\ma_node_graph_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L70459)
- [`audio\ma_node_graph_get_endpoint`](../../docs/core_catalog/bindings/audio.lm2#L70460)
- [`audio\ma_node_graph_get_processing_size_in_frames`](../../docs/core_catalog/bindings/audio.lm2#L70461)
- [`audio\ma_node_graph_get_time`](../../docs/core_catalog/bindings/audio.lm2#L70462)
- [`audio\ma_node_graph_init`](../../docs/core_catalog/bindings/audio.lm2#L70463)
- [`audio\ma_node_graph_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70464)
- [`audio\ma_node_graph_set_time`](../../docs/core_catalog/bindings/audio.lm2#L70465)
- [`audio\ma_node_graph_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70466)
- [`audio\ma_node_init`](../../docs/core_catalog/bindings/audio.lm2#L70467)
- [`audio\ma_node_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70468)
- [`audio\ma_node_set_output_bus_volume`](../../docs/core_catalog/bindings/audio.lm2#L70469)
- [`audio\ma_node_set_state`](../../docs/core_catalog/bindings/audio.lm2#L70470)
- [`audio\ma_node_set_state_time`](../../docs/core_catalog/bindings/audio.lm2#L70471)
- [`audio\ma_node_set_time`](../../docs/core_catalog/bindings/audio.lm2#L70472)
- [`audio\ma_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70473)
- [`audio\ma_splitter_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70891)
- [`audio\ma_splitter_node_init`](../../docs/core_catalog/bindings/audio.lm2#L70892)
- [`audio\ma_splitter_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70893)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
