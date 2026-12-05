# Звуковой движок и граф обработки

Звуковой движок и граф обработки — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Звуковой движок объединяет источники, граф обработки и выход. Узлы соединяются выходными и входными шинами; чтение выходного узла протягивает обработку через граф. Параметры движка и узлов задаются при подготовке их конфигураций.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Создание аудиоустройств и обработка PCM с явным владением. |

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

- [`audio\cs_update`](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3#L1144) — Обновить состояние; вызывать один раз на игровой такт.
- [`audio\ma_engine_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12007)
- [`audio\ma_engine_get_channels`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12033)
- [`audio\ma_engine_get_device`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12045)
- [`audio\ma_engine_get_endpoint`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12057)
- [`audio\ma_engine_get_gain_db`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12069)
- [`audio\ma_engine_get_log`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12093)
- [`audio\ma_engine_get_node_graph`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12105)
- [`audio\ma_engine_get_resource_manager`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12117)
- [`audio\ma_engine_get_sample_rate`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12129)
- [`audio\ma_engine_get_time`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12141)
- [`audio\ma_engine_get_time_in_milliseconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12153)
- [`audio\ma_engine_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12165)
- [`audio\ma_engine_get_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12177)
- [`audio\ma_engine_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12189)
- [`audio\ma_engine_node_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12377)
- [`audio\ma_engine_node_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12391)
- [`audio\ma_engine_node_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12404)
- [`audio\ma_engine_node_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12418)
- [`audio\ma_engine_node_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12432)
- [`audio\ma_engine_play_sound`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12445)
- [`audio\ma_engine_play_sound_ex`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12459)
- [`audio\ma_engine_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12474)
- [`audio\ma_engine_set_gain_db`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12489)
- [`audio\ma_engine_set_time`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12502)
- [`audio\ma_engine_set_time_in_milliseconds`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12515)
- [`audio\ma_engine_set_time_in_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12528)
- [`audio\ma_engine_set_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12541)
- [`audio\ma_engine_start`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12554)
- [`audio\ma_engine_stop`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12566)
- [`audio\ma_engine_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12578)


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

- [`audio\ma_fader_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12638)
- [`audio\ma_fader_get_current_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12652)
- [`audio\ma_fader_get_data_format`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12664)
- [`audio\ma_fader_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12679)
- [`audio\ma_fader_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12692)
- [`audio\ma_fader_set_fade`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12707)
- [`audio\ma_fader_set_fade_ex`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12722)
- [`audio\ma_gainer_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12811)
- [`audio\ma_gainer_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12824)
- [`audio\ma_gainer_get_master_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12837)
- [`audio\ma_gainer_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12850)
- [`audio\ma_gainer_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12864)
- [`audio\ma_gainer_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12878)
- [`audio\ma_gainer_set_gain`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12893)
- [`audio\ma_gainer_set_gains`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12906)
- [`audio\ma_gainer_set_master_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12919)
- [`audio\ma_gainer_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12932)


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

- [`audio\ma_node_attach_output_bus`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14693)
- [`audio\ma_node_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14708)
- [`audio\ma_node_detach_all_output_buses`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14719)
- [`audio\ma_node_detach_output_bus`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14731)
- [`audio\ma_node_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14744)
- [`audio\ma_node_get_input_bus_count`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14758)
- [`audio\ma_node_get_input_channels`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14770)
- [`audio\ma_node_get_node_graph`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14783)
- [`audio\ma_node_get_output_bus_count`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14795)
- [`audio\ma_node_get_output_bus_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14807)
- [`audio\ma_node_get_output_channels`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14820)
- [`audio\ma_node_get_state`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14833)
- [`audio\ma_node_get_state_by_time`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14845)
- [`audio\ma_node_get_state_by_time_range`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14858)
- [`audio\ma_node_get_state_time`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14872)
- [`audio\ma_node_get_time`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14885)
- [`audio\ma_node_graph_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14897)
- [`audio\ma_node_graph_get_channels`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14909)
- [`audio\ma_node_graph_get_endpoint`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14921)
- [`audio\ma_node_graph_get_processing_size_in_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14933)
- [`audio\ma_node_graph_get_time`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14945)
- [`audio\ma_node_graph_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14957)
- [`audio\ma_node_graph_read_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14971)
- [`audio\ma_node_graph_set_time`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14986)
- [`audio\ma_node_graph_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14999)
- [`audio\ma_node_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15012)
- [`audio\ma_node_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15027)
- [`audio\ma_node_set_output_bus_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15042)
- [`audio\ma_node_set_state`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15056)
- [`audio\ma_node_set_state_time`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15069)
- [`audio\ma_node_set_time`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15083)
- [`audio\ma_node_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15096)
- [`audio\ma_splitter_node_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20667)
- [`audio\ma_splitter_node_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20679)
- [`audio\ma_splitter_node_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L20694)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
