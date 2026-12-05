# Фильтры и эффекты

Фильтры и эффекты — библиотека miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Группа: `audio`.

Фильтр подготавливается из частоты дискретизации и своих коэффициентов или частотных параметров. Затем один объект обрабатывает последовательные блоки PCM, сохраняя историю между ними. Для включения в граф обработки используются соответствующие варианты узлов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Создание аудиоустройств и обработка PCM с явным владением. |

<a id="purpose-filters"></a>
## Фильтры и эффекты


<a id="family-audio-biquad"></a>
### Секции biquad

- `audio\ma_biquad_clear_cache`
- `audio\ma_biquad_config_init`
- `audio\ma_biquad_get_heap_size`
- `audio\ma_biquad_get_latency`
- `audio\ma_biquad_init`
- `audio\ma_biquad_init_preallocated`
- `audio\ma_biquad_node_config_init`
- `audio\ma_biquad_node_init`
- `audio\ma_biquad_node_reinit`
- `audio\ma_biquad_node_uninit`
- `audio\ma_biquad_process_pcm_frames`
- `audio\ma_biquad_reinit`
- `audio\ma_biquad_uninit`


<a id="family-audio-bandpass"></a>
### Полосовые фильтры

- `audio\ma_bpf2_config_init`
- `audio\ma_bpf2_get_heap_size`
- `audio\ma_bpf2_get_latency`
- `audio\ma_bpf2_init`
- `audio\ma_bpf2_init_preallocated`
- `audio\ma_bpf2_process_pcm_frames`
- `audio\ma_bpf2_reinit`
- `audio\ma_bpf2_uninit`
- `audio\ma_bpf_config_init`
- `audio\ma_bpf_get_heap_size`
- `audio\ma_bpf_get_latency`
- `audio\ma_bpf_init`
- `audio\ma_bpf_init_preallocated`
- `audio\ma_bpf_node_config_init`
- `audio\ma_bpf_node_init`
- `audio\ma_bpf_node_reinit`
- `audio\ma_bpf_node_uninit`
- `audio\ma_bpf_process_pcm_frames`
- `audio\ma_bpf_reinit`
- `audio\ma_bpf_uninit`


<a id="family-audio-delay"></a>
### Задержка и эхо

- `audio\ma_delay_config_init`
- `audio\ma_delay_get_decay`
- `audio\ma_delay_get_dry`
- `audio\ma_delay_get_wet`
- `audio\ma_delay_init`
- `audio\ma_delay_node_config_init`
- `audio\ma_delay_node_get_decay`
- `audio\ma_delay_node_get_dry`
- `audio\ma_delay_node_get_wet`
- `audio\ma_delay_node_init`
- `audio\ma_delay_node_set_decay`
- `audio\ma_delay_node_set_dry`
- `audio\ma_delay_node_set_wet`
- `audio\ma_delay_node_uninit`
- `audio\ma_delay_process_pcm_frames`
- `audio\ma_delay_set_decay`
- `audio\ma_delay_set_dry`
- `audio\ma_delay_set_wet`
- `audio\ma_delay_uninit`


<a id="family-audio-equalizer"></a>
### Коррекция частотной характеристики

- `audio\ma_hishelf2_config_init`
- `audio\ma_hishelf2_get_heap_size`
- `audio\ma_hishelf2_get_latency`
- `audio\ma_hishelf2_init`
- `audio\ma_hishelf2_init_preallocated`
- `audio\ma_hishelf2_process_pcm_frames`
- `audio\ma_hishelf2_reinit`
- `audio\ma_hishelf2_uninit`
- `audio\ma_hishelf_node_config_init`
- `audio\ma_hishelf_node_init`
- `audio\ma_hishelf_node_reinit`
- `audio\ma_hishelf_node_uninit`
- `audio\ma_loshelf2_config_init`
- `audio\ma_loshelf2_get_heap_size`
- `audio\ma_loshelf2_get_latency`
- `audio\ma_loshelf2_init`
- `audio\ma_loshelf2_init_preallocated`
- `audio\ma_loshelf2_process_pcm_frames`
- `audio\ma_loshelf2_reinit`
- `audio\ma_loshelf2_uninit`
- `audio\ma_loshelf_node_config_init`
- `audio\ma_loshelf_node_init`
- `audio\ma_loshelf_node_reinit`
- `audio\ma_loshelf_node_uninit`
- `audio\ma_peak2_config_init`
- `audio\ma_peak2_get_heap_size`
- `audio\ma_peak2_get_latency`
- `audio\ma_peak2_init`
- `audio\ma_peak2_init_preallocated`
- `audio\ma_peak2_process_pcm_frames`
- `audio\ma_peak2_reinit`
- `audio\ma_peak2_uninit`
- `audio\ma_peak_node_config_init`
- `audio\ma_peak_node_init`
- `audio\ma_peak_node_reinit`
- `audio\ma_peak_node_uninit`


<a id="family-audio-highpass"></a>
### Фильтры верхних частот

- `audio\ma_hpf1_config_init`
- `audio\ma_hpf1_get_heap_size`
- `audio\ma_hpf1_get_latency`
- `audio\ma_hpf1_init`
- `audio\ma_hpf1_init_preallocated`
- `audio\ma_hpf1_process_pcm_frames`
- `audio\ma_hpf1_reinit`
- `audio\ma_hpf1_uninit`
- `audio\ma_hpf2_config_init`
- `audio\ma_hpf2_get_heap_size`
- `audio\ma_hpf2_get_latency`
- `audio\ma_hpf2_init`
- `audio\ma_hpf2_init_preallocated`
- `audio\ma_hpf2_process_pcm_frames`
- `audio\ma_hpf2_reinit`
- `audio\ma_hpf2_uninit`
- `audio\ma_hpf_config_init`
- `audio\ma_hpf_get_heap_size`
- `audio\ma_hpf_get_latency`
- `audio\ma_hpf_init`
- `audio\ma_hpf_init_preallocated`
- `audio\ma_hpf_node_config_init`
- `audio\ma_hpf_node_init`
- `audio\ma_hpf_node_reinit`
- `audio\ma_hpf_node_uninit`
- `audio\ma_hpf_process_pcm_frames`
- `audio\ma_hpf_reinit`
- `audio\ma_hpf_uninit`


<a id="family-audio-lowpass"></a>
### Фильтры нижних частот

- `audio\ma_lpf1_clear_cache`
- `audio\ma_lpf1_config_init`
- `audio\ma_lpf1_get_heap_size`
- `audio\ma_lpf1_get_latency`
- `audio\ma_lpf1_init`
- `audio\ma_lpf1_init_preallocated`
- `audio\ma_lpf1_process_pcm_frames`
- `audio\ma_lpf1_reinit`
- `audio\ma_lpf1_uninit`
- `audio\ma_lpf2_clear_cache`
- `audio\ma_lpf2_config_init`
- `audio\ma_lpf2_get_heap_size`
- `audio\ma_lpf2_get_latency`
- `audio\ma_lpf2_init`
- `audio\ma_lpf2_init_preallocated`
- `audio\ma_lpf2_process_pcm_frames`
- `audio\ma_lpf2_reinit`
- `audio\ma_lpf2_uninit`
- `audio\ma_lpf_clear_cache`
- `audio\ma_lpf_config_init`
- `audio\ma_lpf_get_heap_size`
- `audio\ma_lpf_get_latency`
- `audio\ma_lpf_init`
- `audio\ma_lpf_init_preallocated`
- `audio\ma_lpf_node_config_init`
- `audio\ma_lpf_node_init`
- `audio\ma_lpf_node_reinit`
- `audio\ma_lpf_node_uninit`
- `audio\ma_lpf_process_pcm_frames`
- `audio\ma_lpf_reinit`
- `audio\ma_lpf_uninit`


<a id="family-audio-notch"></a>
### Режекторные фильтры

- `audio\ma_notch2_config_init`
- `audio\ma_notch2_get_heap_size`
- `audio\ma_notch2_get_latency`
- `audio\ma_notch2_init`
- `audio\ma_notch2_init_preallocated`
- `audio\ma_notch2_process_pcm_frames`
- `audio\ma_notch2_reinit`
- `audio\ma_notch2_uninit`
- `audio\ma_notch_node_config_init`
- `audio\ma_notch_node_init`
- `audio\ma_notch_node_reinit`
- `audio\ma_notch_node_uninit`


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
