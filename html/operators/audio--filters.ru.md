# Фильтры и эффекты

Фильтры и эффекты — библиотека miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Фильтр подготавливается из частоты дискретизации и своих коэффициентов или частотных параметров. Затем один объект обрабатывает последовательные блоки PCM, сохраняя историю между ними. Для включения в граф обработки используются соответствующие варианты узлов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L43170) | Создание аудиоустройств и обработка PCM с явным владением. |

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

- [`audio\ma_biquad_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L47858)
- [`audio\ma_biquad_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43303)
- [`audio\ma_biquad_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48273)
- [`audio\ma_biquad_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L47863)
- [`audio\ma_biquad_init`](../../docs/core_catalog/bindings/audio.lm2#L47926)
- [`audio\ma_biquad_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48429)
- [`audio\ma_biquad_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43285)
- [`audio\ma_biquad_node_init`](../../docs/core_catalog/bindings/audio.lm2#L50206)
- [`audio\ma_biquad_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L48638)
- [`audio\ma_biquad_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50295)
- [`audio\ma_biquad_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46188)
- [`audio\ma_biquad_reinit`](../../docs/core_catalog/bindings/audio.lm2#L48182)
- [`audio\ma_biquad_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47874)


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

- [`audio\ma_bpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43557)
- [`audio\ma_bpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48278)
- [`audio\ma_bpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L47827)
- [`audio\ma_bpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L47909)
- [`audio\ma_bpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48412)
- [`audio\ma_bpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46170)
- [`audio\ma_bpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L48166)
- [`audio\ma_bpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47843)
- [`audio\ma_bpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43665)
- [`audio\ma_bpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48283)
- [`audio\ma_bpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L47832)
- [`audio\ma_bpf_init`](../../docs/core_catalog/bindings/audio.lm2#L47914)
- [`audio\ma_bpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48417)
- [`audio\ma_bpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43317)
- [`audio\ma_bpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L50211)
- [`audio\ma_bpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L48643)
- [`audio\ma_bpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50300)
- [`audio\ma_bpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46175)
- [`audio\ma_bpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L48171)
- [`audio\ma_bpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47848)


<a id="family-audio-delay"></a>
### Задержка и эхо

| Аргументы | Назначение и использование |
| --- | --- |
| `pDelay`, `pDelayNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `sampleRate` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `delayInFrames`, `decay`, `value` | Длительность задержки в PCM-кадрах и коэффициент затухания; `value` задаёт выбранный параметр delay. |
| `pConfig`, `pAllocationCallbacks` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_delay_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43614)
- [`audio\ma_delay_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L49223)
- [`audio\ma_delay_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L49228)
- [`audio\ma_delay_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L49233)
- [`audio\ma_delay_init`](../../docs/core_catalog/bindings/audio.lm2#L47955)
- [`audio\ma_delay_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43619)
- [`audio\ma_delay_node_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L49243)
- [`audio\ma_delay_node_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L49248)
- [`audio\ma_delay_node_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L49253)
- [`audio\ma_delay_node_init`](../../docs/core_catalog/bindings/audio.lm2#L50193)
- [`audio\ma_delay_node_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L43818)
- [`audio\ma_delay_node_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L43823)
- [`audio\ma_delay_node_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L43828)
- [`audio\ma_delay_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49264)
- [`audio\ma_delay_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46214)
- [`audio\ma_delay_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L43839)
- [`audio\ma_delay_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L43844)
- [`audio\ma_delay_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L43849)
- [`audio\ma_delay_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49275)


<a id="family-audio-equalizer"></a>
### Коррекция частотной характеристики

| Аргументы | Назначение и использование |
| --- | --- |
| `pFilter`, `pNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `format`, `sampleRate` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `frequency`, `gainDB`, `q`, `shelfSlope` | Частота среза/центра в Hz, усиление в dB, добротность `q` либо наклон полки. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_hishelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43429)
- [`audio\ma_hishelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48308)
- [`audio\ma_hishelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L49624)
- [`audio\ma_hishelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L47979)
- [`audio\ma_hishelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48470)
- [`audio\ma_hishelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46266)
- [`audio\ma_hishelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L48226)
- [`audio\ma_hishelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49650)
- [`audio\ma_hishelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43356)
- [`audio\ma_hishelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L50216)
- [`audio\ma_hishelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L48648)
- [`audio\ma_hishelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50305)
- [`audio\ma_loshelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43434)
- [`audio\ma_loshelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48338)
- [`audio\ma_loshelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L49629)
- [`audio\ma_loshelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L47984)
- [`audio\ma_loshelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48475)
- [`audio\ma_loshelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46271)
- [`audio\ma_loshelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L48231)
- [`audio\ma_loshelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49655)
- [`audio\ma_loshelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43361)
- [`audio\ma_loshelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L50226)
- [`audio\ma_loshelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L48658)
- [`audio\ma_loshelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50315)
- [`audio\ma_peak2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43414)
- [`audio\ma_peak2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48368)
- [`audio\ma_peak2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L49639)
- [`audio\ma_peak2_init`](../../docs/core_catalog/bindings/audio.lm2#L47994)
- [`audio\ma_peak2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48485)
- [`audio\ma_peak2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46281)
- [`audio\ma_peak2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L48241)
- [`audio\ma_peak2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49665)
- [`audio\ma_peak_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43366)
- [`audio\ma_peak_node_init`](../../docs/core_catalog/bindings/audio.lm2#L50246)
- [`audio\ma_peak_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L48673)
- [`audio\ma_peak_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50335)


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

- [`audio\ma_hpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43595)
- [`audio\ma_hpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48313)
- [`audio\ma_hpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L49861)
- [`audio\ma_hpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L48018)
- [`audio\ma_hpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48526)
- [`audio\ma_hpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46307)
- [`audio\ma_hpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L48252)
- [`audio\ma_hpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49882)
- [`audio\ma_hpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43562)
- [`audio\ma_hpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48318)
- [`audio\ma_hpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L49866)
- [`audio\ma_hpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L48023)
- [`audio\ma_hpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48509)
- [`audio\ma_hpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46312)
- [`audio\ma_hpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L48257)
- [`audio\ma_hpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49887)
- [`audio\ma_hpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43670)
- [`audio\ma_hpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48323)
- [`audio\ma_hpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L49871)
- [`audio\ma_hpf_init`](../../docs/core_catalog/bindings/audio.lm2#L48028)
- [`audio\ma_hpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48531)
- [`audio\ma_hpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43322)
- [`audio\ma_hpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L50221)
- [`audio\ma_hpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L48653)
- [`audio\ma_hpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50310)
- [`audio\ma_hpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46317)
- [`audio\ma_hpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L48262)
- [`audio\ma_hpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49892)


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

- [`audio\ma_lpf1_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L49939)
- [`audio\ma_lpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43600)
- [`audio\ma_lpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48343)
- [`audio\ma_lpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L49944)
- [`audio\ma_lpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L48052)
- [`audio\ma_lpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48536)
- [`audio\ma_lpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46330)
- [`audio\ma_lpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L48617)
- [`audio\ma_lpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49975)
- [`audio\ma_lpf2_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L49949)
- [`audio\ma_lpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43567)
- [`audio\ma_lpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48348)
- [`audio\ma_lpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L49954)
- [`audio\ma_lpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L48057)
- [`audio\ma_lpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48514)
- [`audio\ma_lpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46335)
- [`audio\ma_lpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L48622)
- [`audio\ma_lpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49980)
- [`audio\ma_lpf_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L49959)
- [`audio\ma_lpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43675)
- [`audio\ma_lpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48353)
- [`audio\ma_lpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L49964)
- [`audio\ma_lpf_init`](../../docs/core_catalog/bindings/audio.lm2#L48062)
- [`audio\ma_lpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48541)
- [`audio\ma_lpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43327)
- [`audio\ma_lpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L50231)
- [`audio\ma_lpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L48663)
- [`audio\ma_lpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50320)
- [`audio\ma_lpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46340)
- [`audio\ma_lpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L48627)
- [`audio\ma_lpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49985)


<a id="family-audio-notch"></a>
### Режекторные фильтры

| Аргументы | Назначение и использование |
| --- | --- |
| `pFilter`, `pNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `format`, `sampleRate` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `frequency`, `q` | Частота среза/центра в Hz, усиление в dB, добротность `q` либо наклон полки. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_notch2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43581)
- [`audio\ma_notch2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L48363)
- [`audio\ma_notch2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L49634)
- [`audio\ma_notch2_init`](../../docs/core_catalog/bindings/audio.lm2#L47989)
- [`audio\ma_notch2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L48480)
- [`audio\ma_notch2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46276)
- [`audio\ma_notch2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L48236)
- [`audio\ma_notch2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49660)
- [`audio\ma_notch_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43341)
- [`audio\ma_notch_node_init`](../../docs/core_catalog/bindings/audio.lm2#L50241)
- [`audio\ma_notch_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L48668)
- [`audio\ma_notch_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50330)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
