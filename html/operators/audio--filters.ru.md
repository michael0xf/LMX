# Фильтры и эффекты

Фильтры и эффекты — библиотека miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Фильтр подготавливается из частоты дискретизации и своих коэффициентов или частотных параметров. Затем один объект обрабатывает последовательные блоки PCM, сохраняя историю между ними. Для включения в граф обработки используются соответствующие варианты узлов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Создание аудиоустройств и обработка PCM с явным владением. |

<a id="purpose-filters"></a>
## Фильтры и эффекты


<a id="family-audio-biquad"></a>
### Секции biquad

| Аргументы | Назначение и использование |
| --- | --- |
| `pBQ`, `pNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `format` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `b0`, `b1`, `b2`, `a0`, `a1`, `a2` | Коэффициенты числителя `b` и знаменателя `a` секции biquad; `order` — порядок составного фильтра. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_biquad_clear_cache`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9020)
- [`audio\ma_biquad_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9032)
- [`audio\ma_biquad_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9051)
- [`audio\ma_biquad_get_latency`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9064)
- [`audio\ma_biquad_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9076)
- [`audio\ma_biquad_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9090)
- [`audio\ma_biquad_node_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9104)
- [`audio\ma_biquad_node_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9122)
- [`audio\ma_biquad_node_reinit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9137)
- [`audio\ma_biquad_node_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9150)
- [`audio\ma_biquad_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9163)
- [`audio\ma_biquad_reinit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9178)
- [`audio\ma_biquad_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9191)


<a id="family-audio-bandpass"></a>
### Полосовые фильтры

| Аргументы | Назначение и использование |
| --- | --- |
| `pBPF`, `pNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `format`, `sampleRate` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `cutoffFrequency`, `q` | Частота среза/центра в Hz, усиление в dB, добротность `q` либо наклон полки. |
| `order` | Коэффициенты числителя `b` и знаменателя `a` секции biquad; `order` — порядок составного фильтра. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_bpf2_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9220)
- [`audio\ma_bpf2_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9236)
- [`audio\ma_bpf2_get_latency`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9249)
- [`audio\ma_bpf2_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9261)
- [`audio\ma_bpf2_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9275)
- [`audio\ma_bpf2_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9289)
- [`audio\ma_bpf2_reinit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9304)
- [`audio\ma_bpf2_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9317)
- [`audio\ma_bpf_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9330)
- [`audio\ma_bpf_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9346)
- [`audio\ma_bpf_get_latency`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9359)
- [`audio\ma_bpf_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9371)
- [`audio\ma_bpf_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9385)
- [`audio\ma_bpf_node_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9399)
- [`audio\ma_bpf_node_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9414)
- [`audio\ma_bpf_node_reinit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9429)
- [`audio\ma_bpf_node_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9442)
- [`audio\ma_bpf_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9455)
- [`audio\ma_bpf_reinit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9470)
- [`audio\ma_bpf_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9483)


<a id="family-audio-delay"></a>
### Задержка и эхо

| Аргументы | Назначение и использование |
| --- | --- |
| `pDelay`, `pDelayNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `sampleRate` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `delayInFrames`, `decay`, `value` | Длительность задержки в PCM-кадрах и коэффициент затухания; `value` задаёт выбранный параметр delay. |
| `pConfig`, `pAllocationCallbacks` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_delay_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11296)
- [`audio\ma_delay_get_decay`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11311)
- [`audio\ma_delay_get_dry`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11323)
- [`audio\ma_delay_get_wet`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11335)
- [`audio\ma_delay_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11347)
- [`audio\ma_delay_node_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11361)
- [`audio\ma_delay_node_get_decay`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11376)
- [`audio\ma_delay_node_get_dry`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11388)
- [`audio\ma_delay_node_get_wet`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11400)
- [`audio\ma_delay_node_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11412)
- [`audio\ma_delay_node_set_decay`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11427)
- [`audio\ma_delay_node_set_dry`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11440)
- [`audio\ma_delay_node_set_wet`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11453)
- [`audio\ma_delay_node_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11466)
- [`audio\ma_delay_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11479)
- [`audio\ma_delay_set_decay`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11494)
- [`audio\ma_delay_set_dry`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11507)
- [`audio\ma_delay_set_wet`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11520)
- [`audio\ma_delay_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11533)


<a id="family-audio-equalizer"></a>
### Коррекция частотной характеристики

| Аргументы | Назначение и использование |
| --- | --- |
| `pFilter`, `pNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `format`, `sampleRate` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `frequency`, `gainDB`, `q`, `shelfSlope` | Частота среза/центра в Hz, усиление в dB, добротность `q` либо наклон полки. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_hishelf2_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13021)
- [`audio\ma_hishelf2_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13038)
- [`audio\ma_hishelf2_get_latency`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13051)
- [`audio\ma_hishelf2_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13063)
- [`audio\ma_hishelf2_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13077)
- [`audio\ma_hishelf2_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13091)
- [`audio\ma_hishelf2_reinit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13106)
- [`audio\ma_hishelf2_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13119)
- [`audio\ma_hishelf_node_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13132)
- [`audio\ma_hishelf_node_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13148)
- [`audio\ma_hishelf_node_reinit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13163)
- [`audio\ma_hishelf_node_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13176)
- [`audio\ma_loshelf2_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14027)
- [`audio\ma_loshelf2_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14044)
- [`audio\ma_loshelf2_get_latency`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14057)
- [`audio\ma_loshelf2_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14069)
- [`audio\ma_loshelf2_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14083)
- [`audio\ma_loshelf2_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14097)
- [`audio\ma_loshelf2_reinit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14112)
- [`audio\ma_loshelf2_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14125)
- [`audio\ma_loshelf_node_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14138)
- [`audio\ma_loshelf_node_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14154)
- [`audio\ma_loshelf_node_reinit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14169)
- [`audio\ma_loshelf_node_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14182)
- [`audio\ma_peak2_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16354)
- [`audio\ma_peak2_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16371)
- [`audio\ma_peak2_get_latency`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16384)
- [`audio\ma_peak2_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16396)
- [`audio\ma_peak2_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16410)
- [`audio\ma_peak2_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16424)
- [`audio\ma_peak2_reinit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16439)
- [`audio\ma_peak2_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16452)
- [`audio\ma_peak_node_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16465)
- [`audio\ma_peak_node_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16481)
- [`audio\ma_peak_node_reinit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16496)
- [`audio\ma_peak_node_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L16509)


<a id="family-audio-highpass"></a>
### Фильтры верхних частот

| Аргументы | Назначение и использование |
| --- | --- |
| `pHPF`, `pLPF`, `pNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `format`, `sampleRate` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `cutoffFrequency`, `q` | Частота среза/центра в Hz, усиление в dB, добротность `q` либо наклон полки. |
| `order` | Коэффициенты числителя `b` и знаменателя `a` секции biquad; `order` — порядок составного фильтра. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_hpf1_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13189)
- [`audio\ma_hpf1_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13204)
- [`audio\ma_hpf1_get_latency`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13217)
- [`audio\ma_hpf1_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13229)
- [`audio\ma_hpf1_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13243)
- [`audio\ma_hpf1_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13257)
- [`audio\ma_hpf1_reinit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13272)
- [`audio\ma_hpf1_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13285)
- [`audio\ma_hpf2_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13298)
- [`audio\ma_hpf2_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13314)
- [`audio\ma_hpf2_get_latency`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13327)
- [`audio\ma_hpf2_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13339)
- [`audio\ma_hpf2_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13353)
- [`audio\ma_hpf2_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13367)
- [`audio\ma_hpf2_reinit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13382)
- [`audio\ma_hpf2_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13395)
- [`audio\ma_hpf_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13408)
- [`audio\ma_hpf_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13424)
- [`audio\ma_hpf_get_latency`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13437)
- [`audio\ma_hpf_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13449)
- [`audio\ma_hpf_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13463)
- [`audio\ma_hpf_node_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13477)
- [`audio\ma_hpf_node_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13492)
- [`audio\ma_hpf_node_reinit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13507)
- [`audio\ma_hpf_node_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13520)
- [`audio\ma_hpf_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13533)
- [`audio\ma_hpf_reinit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13548)
- [`audio\ma_hpf_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13561)


<a id="family-audio-lowpass"></a>
### Фильтры нижних частот

| Аргументы | Назначение и использование |
| --- | --- |
| `pHPF`, `pLPF`, `pNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `format`, `sampleRate` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `cutoffFrequency`, `q` | Частота среза/центра в Hz, усиление в dB, добротность `q` либо наклон полки. |
| `order` | Коэффициенты числителя `b` и знаменателя `a` секции biquad; `order` — порядок составного фильтра. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_lpf1_clear_cache`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14195)
- [`audio\ma_lpf1_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14207)
- [`audio\ma_lpf1_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14222)
- [`audio\ma_lpf1_get_latency`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14235)
- [`audio\ma_lpf1_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14247)
- [`audio\ma_lpf1_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14261)
- [`audio\ma_lpf1_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14275)
- [`audio\ma_lpf1_reinit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14290)
- [`audio\ma_lpf1_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14303)
- [`audio\ma_lpf2_clear_cache`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14316)
- [`audio\ma_lpf2_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14328)
- [`audio\ma_lpf2_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14344)
- [`audio\ma_lpf2_get_latency`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14357)
- [`audio\ma_lpf2_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14369)
- [`audio\ma_lpf2_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14383)
- [`audio\ma_lpf2_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14397)
- [`audio\ma_lpf2_reinit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14412)
- [`audio\ma_lpf2_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14425)
- [`audio\ma_lpf_clear_cache`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14438)
- [`audio\ma_lpf_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14450)
- [`audio\ma_lpf_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14466)
- [`audio\ma_lpf_get_latency`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14479)
- [`audio\ma_lpf_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14491)
- [`audio\ma_lpf_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14505)
- [`audio\ma_lpf_node_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14519)
- [`audio\ma_lpf_node_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14534)
- [`audio\ma_lpf_node_reinit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14549)
- [`audio\ma_lpf_node_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14562)
- [`audio\ma_lpf_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14575)
- [`audio\ma_lpf_reinit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14590)
- [`audio\ma_lpf_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L14603)


<a id="family-audio-notch"></a>
### Режекторные фильтры

| Аргументы | Назначение и использование |
| --- | --- |
| `pFilter`, `pNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `format`, `sampleRate` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `frequency`, `q` | Частота среза/центра в Hz, усиление в dB, добротность `q` либо наклон полки. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_notch2_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15233)
- [`audio\ma_notch2_get_heap_size`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15249)
- [`audio\ma_notch2_get_latency`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15262)
- [`audio\ma_notch2_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15274)
- [`audio\ma_notch2_init_preallocated`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15288)
- [`audio\ma_notch2_process_pcm_frames`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15302)
- [`audio\ma_notch2_reinit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15317)
- [`audio\ma_notch2_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15330)
- [`audio\ma_notch_node_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15343)
- [`audio\ma_notch_node_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15358)
- [`audio\ma_notch_node_reinit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15373)
- [`audio\ma_notch_node_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L15386)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
