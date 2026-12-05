# Звуковой движок и граф обработки

Звуковой движок и граф обработки — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Звуковой движок объединяет источники, граф обработки и выход. Узлы соединяются выходными и входными шинами; чтение выходного узла протягивает обработку через граф. Параметры движка и узлов задаются при подготовке их конфигураций.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L923) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L43170) | Создание аудиоустройств и обработка PCM с явным владением. |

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

- [`audio\cs_update`](../../docs/core_catalog/bindings/audio.lm2#L961) — Обновить состояние; вызывать один раз на игровой такт.
- [`audio\ma_engine_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47330)
- [`audio\ma_engine_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L49357)
- [`audio\ma_engine_get_device`](../../docs/core_catalog/bindings/audio.lm2#L49362)
- [`audio\ma_engine_get_endpoint`](../../docs/core_catalog/bindings/audio.lm2#L49367)
- [`audio\ma_engine_get_gain_db`](../../docs/core_catalog/bindings/audio.lm2#L49372)
- [`audio\ma_engine_get_log`](../../docs/core_catalog/bindings/audio.lm2#L49382)
- [`audio\ma_engine_get_node_graph`](../../docs/core_catalog/bindings/audio.lm2#L49387)
- [`audio\ma_engine_get_resource_manager`](../../docs/core_catalog/bindings/audio.lm2#L49392)
- [`audio\ma_engine_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L49397)
- [`audio\ma_engine_get_time`](../../docs/core_catalog/bindings/audio.lm2#L49402)
- [`audio\ma_engine_get_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L49407)
- [`audio\ma_engine_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49412)
- [`audio\ma_engine_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L49417)
- [`audio\ma_engine_init`](../../docs/core_catalog/bindings/audio.lm2#L48204)
- [`audio\ma_engine_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L45838)
- [`audio\ma_engine_node_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48298)
- [`audio\ma_engine_node_init`](../../docs/core_catalog/bindings/audio.lm2#L47967)
- [`audio\ma_engine_node_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48458)
- [`audio\ma_engine_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49453)
- [`audio\ma_engine_play_sound`](../../docs/core_catalog/bindings/audio.lm2#L49489)
- [`audio\ma_engine_play_sound_ex`](../../docs/core_catalog/bindings/audio.lm2#L46240)
- [`audio\ma_engine_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46981)
- [`audio\ma_engine_set_gain_db`](../../docs/core_catalog/bindings/audio.lm2#L43882)
- [`audio\ma_engine_set_time`](../../docs/core_catalog/bindings/audio.lm2#L44786)
- [`audio\ma_engine_set_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L44791)
- [`audio\ma_engine_set_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44796)
- [`audio\ma_engine_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L43893)
- [`audio\ma_engine_start`](../../docs/core_catalog/bindings/audio.lm2#L49422)
- [`audio\ma_engine_stop`](../../docs/core_catalog/bindings/audio.lm2#L49427)
- [`audio\ma_engine_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49432)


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

- [`audio\ma_fader_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47577)
- [`audio\ma_fader_get_current_volume`](../../docs/core_catalog/bindings/audio.lm2#L49524)
- [`audio\ma_fader_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L49537)
- [`audio\ma_fader_init`](../../docs/core_catalog/bindings/audio.lm2#L48215)
- [`audio\ma_fader_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46253)
- [`audio\ma_fader_set_fade`](../../docs/core_catalog/bindings/audio.lm2#L44455)
- [`audio\ma_fader_set_fade_ex`](../../docs/core_catalog/bindings/audio.lm2#L44522)
- [`audio\ma_gainer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47475)
- [`audio\ma_gainer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48303)
- [`audio\ma_gainer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L49698)
- [`audio\ma_gainer_init`](../../docs/core_catalog/bindings/audio.lm2#L48006)
- [`audio\ma_gainer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48497)
- [`audio\ma_gainer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46294)
- [`audio\ma_gainer_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L43904)
- [`audio\ma_gainer_set_gains`](../../docs/core_catalog/bindings/audio.lm2#L49687)
- [`audio\ma_gainer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L43915)
- [`audio\ma_gainer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49676)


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

- [`audio\ma_node_attach_output_bus`](../../docs/core_catalog/bindings/audio.lm2#L45526)
- [`audio\ma_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47335)
- [`audio\ma_node_detach_all_output_buses`](../../docs/core_catalog/bindings/audio.lm2#L50106)
- [`audio\ma_node_detach_output_bus`](../../docs/core_catalog/bindings/audio.lm2#L44996)
- [`audio\ma_node_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L50271)
- [`audio\ma_node_get_input_bus_count`](../../docs/core_catalog/bindings/audio.lm2#L50111)
- [`audio\ma_node_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L44974)
- [`audio\ma_node_get_node_graph`](../../docs/core_catalog/bindings/audio.lm2#L50116)
- [`audio\ma_node_get_output_bus_count`](../../docs/core_catalog/bindings/audio.lm2#L50121)
- [`audio\ma_node_get_output_bus_volume`](../../docs/core_catalog/bindings/audio.lm2#L45001)
- [`audio\ma_node_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L45006)
- [`audio\ma_node_get_state`](../../docs/core_catalog/bindings/audio.lm2#L50126)
- [`audio\ma_node_get_state_by_time`](../../docs/core_catalog/bindings/audio.lm2#L44963)
- [`audio\ma_node_get_state_by_time_range`](../../docs/core_catalog/bindings/audio.lm2#L45850)
- [`audio\ma_node_get_state_time`](../../docs/core_catalog/bindings/audio.lm2#L45017)
- [`audio\ma_node_get_time`](../../docs/core_catalog/bindings/audio.lm2#L50131)
- [`audio\ma_node_graph_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47438)
- [`audio\ma_node_graph_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L50141)
- [`audio\ma_node_graph_get_endpoint`](../../docs/core_catalog/bindings/audio.lm2#L50146)
- [`audio\ma_node_graph_get_processing_size_in_frames`](../../docs/core_catalog/bindings/audio.lm2#L50151)
- [`audio\ma_node_graph_get_time`](../../docs/core_catalog/bindings/audio.lm2#L50156)
- [`audio\ma_node_graph_init`](../../docs/core_catalog/bindings/audio.lm2#L48086)
- [`audio\ma_node_graph_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46994)
- [`audio\ma_node_graph_set_time`](../../docs/core_catalog/bindings/audio.lm2#L44952)
- [`audio\ma_node_graph_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50167)
- [`audio\ma_node_init`](../../docs/core_catalog/bindings/audio.lm2#L50236)
- [`audio\ma_node_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L50284)
- [`audio\ma_node_set_output_bus_volume`](../../docs/core_catalog/bindings/audio.lm2#L45334)
- [`audio\ma_node_set_state`](../../docs/core_catalog/bindings/audio.lm2#L45022)
- [`audio\ma_node_set_state_time`](../../docs/core_catalog/bindings/audio.lm2#L45862)
- [`audio\ma_node_set_time`](../../docs/core_catalog/bindings/audio.lm2#L44985)
- [`audio\ma_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50325)
- [`audio\ma_splitter_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47443)
- [`audio\ma_splitter_node_init`](../../docs/core_catalog/bindings/audio.lm2#L50259)
- [`audio\ma_splitter_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51206)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
