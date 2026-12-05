# Фильтры и эффекты

Фильтры и эффекты — библиотека miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Фильтр подготавливается из частоты дискретизации и своих коэффициентов или частотных параметров. Затем один объект обрабатывает последовательные блоки PCM, сохраняя историю между ними. Для включения в граф обработки используются соответствующие варианты узлов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L48473) | Создание аудиоустройств и обработка PCM с явным владением. |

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

- [`audio\ma_biquad_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L70027)
- [`audio\ma_biquad_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70028)
- [`audio\ma_biquad_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70029)
- [`audio\ma_biquad_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L70030)
- [`audio\ma_biquad_init`](../../docs/core_catalog/bindings/audio.lm2#L70031)
- [`audio\ma_biquad_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70032)
- [`audio\ma_biquad_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70033)
- [`audio\ma_biquad_node_init`](../../docs/core_catalog/bindings/audio.lm2#L70034)
- [`audio\ma_biquad_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L70035)
- [`audio\ma_biquad_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70036)
- [`audio\ma_biquad_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70037)
- [`audio\ma_biquad_reinit`](../../docs/core_catalog/bindings/audio.lm2#L70038)
- [`audio\ma_biquad_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70039)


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

- [`audio\ma_bpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70041)
- [`audio\ma_bpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70042)
- [`audio\ma_bpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L70043)
- [`audio\ma_bpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L70044)
- [`audio\ma_bpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70045)
- [`audio\ma_bpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70046)
- [`audio\ma_bpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L70047)
- [`audio\ma_bpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70048)
- [`audio\ma_bpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70049)
- [`audio\ma_bpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70050)
- [`audio\ma_bpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L70051)
- [`audio\ma_bpf_init`](../../docs/core_catalog/bindings/audio.lm2#L70052)
- [`audio\ma_bpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70053)
- [`audio\ma_bpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70054)
- [`audio\ma_bpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L70055)
- [`audio\ma_bpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L70056)
- [`audio\ma_bpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70057)
- [`audio\ma_bpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70058)
- [`audio\ma_bpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L70059)
- [`audio\ma_bpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70060)


<a id="family-audio-delay"></a>
### Задержка и эхо

| Аргументы | Назначение и использование |
| --- | --- |
| `pDelay`, `pDelayNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `sampleRate` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `delayInFrames`, `decay`, `value` | Длительность задержки в PCM-кадрах и коэффициент затухания; `value` задаёт выбранный параметр delay. |
| `pConfig`, `pAllocationCallbacks` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_delay_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70189)
- [`audio\ma_delay_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L70190)
- [`audio\ma_delay_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L70191)
- [`audio\ma_delay_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L70192)
- [`audio\ma_delay_init`](../../docs/core_catalog/bindings/audio.lm2#L70193)
- [`audio\ma_delay_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70194)
- [`audio\ma_delay_node_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L70195)
- [`audio\ma_delay_node_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L70196)
- [`audio\ma_delay_node_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L70197)
- [`audio\ma_delay_node_init`](../../docs/core_catalog/bindings/audio.lm2#L70198)
- [`audio\ma_delay_node_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L70199)
- [`audio\ma_delay_node_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L70200)
- [`audio\ma_delay_node_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L70201)
- [`audio\ma_delay_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70202)
- [`audio\ma_delay_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70203)
- [`audio\ma_delay_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L70204)
- [`audio\ma_delay_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L70205)
- [`audio\ma_delay_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L70206)
- [`audio\ma_delay_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70207)


<a id="family-audio-equalizer"></a>
### Коррекция частотной характеристики

| Аргументы | Назначение и использование |
| --- | --- |
| `pFilter`, `pNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `format`, `sampleRate` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `frequency`, `gainDB`, `q`, `shelfSlope` | Частота среза/центра в Hz, усиление в dB, добротность `q` либо наклон полки. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_hishelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70319)
- [`audio\ma_hishelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70320)
- [`audio\ma_hishelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L70321)
- [`audio\ma_hishelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L70322)
- [`audio\ma_hishelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70323)
- [`audio\ma_hishelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70324)
- [`audio\ma_hishelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L70325)
- [`audio\ma_hishelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70326)
- [`audio\ma_hishelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70327)
- [`audio\ma_hishelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L70328)
- [`audio\ma_hishelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L70329)
- [`audio\ma_hishelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70330)
- [`audio\ma_loshelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70393)
- [`audio\ma_loshelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70394)
- [`audio\ma_loshelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L70395)
- [`audio\ma_loshelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L70396)
- [`audio\ma_loshelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70397)
- [`audio\ma_loshelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70398)
- [`audio\ma_loshelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L70399)
- [`audio\ma_loshelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70400)
- [`audio\ma_loshelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70401)
- [`audio\ma_loshelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L70402)
- [`audio\ma_loshelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L70403)
- [`audio\ma_loshelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70404)
- [`audio\ma_peak2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70564)
- [`audio\ma_peak2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70565)
- [`audio\ma_peak2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L70566)
- [`audio\ma_peak2_init`](../../docs/core_catalog/bindings/audio.lm2#L70567)
- [`audio\ma_peak2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70568)
- [`audio\ma_peak2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70569)
- [`audio\ma_peak2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L70570)
- [`audio\ma_peak2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70571)
- [`audio\ma_peak_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70572)
- [`audio\ma_peak_node_init`](../../docs/core_catalog/bindings/audio.lm2#L70573)
- [`audio\ma_peak_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L70574)
- [`audio\ma_peak_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70575)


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

- [`audio\ma_hpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70331)
- [`audio\ma_hpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70332)
- [`audio\ma_hpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L70333)
- [`audio\ma_hpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L70334)
- [`audio\ma_hpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70335)
- [`audio\ma_hpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70336)
- [`audio\ma_hpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L70337)
- [`audio\ma_hpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70338)
- [`audio\ma_hpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70339)
- [`audio\ma_hpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70340)
- [`audio\ma_hpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L70341)
- [`audio\ma_hpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L70342)
- [`audio\ma_hpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70343)
- [`audio\ma_hpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70344)
- [`audio\ma_hpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L70345)
- [`audio\ma_hpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70346)
- [`audio\ma_hpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70347)
- [`audio\ma_hpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70348)
- [`audio\ma_hpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L70349)
- [`audio\ma_hpf_init`](../../docs/core_catalog/bindings/audio.lm2#L70350)
- [`audio\ma_hpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70351)
- [`audio\ma_hpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70352)
- [`audio\ma_hpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L70353)
- [`audio\ma_hpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L70354)
- [`audio\ma_hpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70355)
- [`audio\ma_hpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70356)
- [`audio\ma_hpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L70357)
- [`audio\ma_hpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70358)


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

- [`audio\ma_lpf1_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L70405)
- [`audio\ma_lpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70406)
- [`audio\ma_lpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70407)
- [`audio\ma_lpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L70408)
- [`audio\ma_lpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L70409)
- [`audio\ma_lpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70410)
- [`audio\ma_lpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70411)
- [`audio\ma_lpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L70412)
- [`audio\ma_lpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70413)
- [`audio\ma_lpf2_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L70414)
- [`audio\ma_lpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70415)
- [`audio\ma_lpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70416)
- [`audio\ma_lpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L70417)
- [`audio\ma_lpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L70418)
- [`audio\ma_lpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70419)
- [`audio\ma_lpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70420)
- [`audio\ma_lpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L70421)
- [`audio\ma_lpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70422)
- [`audio\ma_lpf_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L70423)
- [`audio\ma_lpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70424)
- [`audio\ma_lpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70425)
- [`audio\ma_lpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L70426)
- [`audio\ma_lpf_init`](../../docs/core_catalog/bindings/audio.lm2#L70427)
- [`audio\ma_lpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70428)
- [`audio\ma_lpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70429)
- [`audio\ma_lpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L70430)
- [`audio\ma_lpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L70431)
- [`audio\ma_lpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70432)
- [`audio\ma_lpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70433)
- [`audio\ma_lpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L70434)
- [`audio\ma_lpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70435)


<a id="family-audio-notch"></a>
### Режекторные фильтры

| Аргументы | Назначение и использование |
| --- | --- |
| `pFilter`, `pNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `format`, `sampleRate` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `frequency`, `q` | Частота среза/центра в Hz, усиление в dB, добротность `q` либо наклон полки. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_notch2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70483)
- [`audio\ma_notch2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L70484)
- [`audio\ma_notch2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L70485)
- [`audio\ma_notch2_init`](../../docs/core_catalog/bindings/audio.lm2#L70486)
- [`audio\ma_notch2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L70487)
- [`audio\ma_notch2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70488)
- [`audio\ma_notch2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L70489)
- [`audio\ma_notch2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70490)
- [`audio\ma_notch_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70491)
- [`audio\ma_notch_node_init`](../../docs/core_catalog/bindings/audio.lm2#L70492)
- [`audio\ma_notch_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L70493)
- [`audio\ma_notch_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70494)


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
