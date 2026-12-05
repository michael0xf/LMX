# Filters and effects

Filters and effects — the miniaudio library.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Group: `audio`.

A filter is prepared from the sample rate and its coefficients or frequency parameters. The same object then processes successive PCM blocks while retaining history. Corresponding node variants integrate it into a processing graph.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-filters"></a>
## Filters and effects


<a id="family-audio-biquad"></a>
### Biquad sections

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
### Band-pass filters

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
### Delay and echo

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
### Frequency-response equalization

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
### High-pass filters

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
### Low-pass filters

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
### Notch filters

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


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
