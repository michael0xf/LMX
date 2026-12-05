# Sample formats and channels

Sample formats and channels — the miniaudio and SDL 3 libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Group: `audio`.

Format conversion changes sample representation; channel conversion changes channel count or order. A general data converter combines these steps with resampling and reports the numbers of input and output frames processed.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-conversion"></a>
## Sample formats and channels


<a id="family-audio-convert"></a>
### Sample format

- `audio\SDL_ConvertAudioSamples` — Convert some audio data of one format to another format.
- `audio\SDL_GetAudioFormatName` — Get the human readable name of an audio format.
- `audio\SDL_GetSilenceValueForFormat` — Get the appropriate memset value for silencing an audio format.
- `audio\ma_convert_frames`
- `audio\ma_convert_frames_ex`
- `audio\ma_convert_pcm_frames_format`
- `audio\ma_data_converter_config_init`
- `audio\ma_data_converter_config_init_default`
- `audio\ma_data_converter_get_expected_output_frame_count`
- `audio\ma_data_converter_get_heap_size`
- `audio\ma_data_converter_get_input_channel_map`
- `audio\ma_data_converter_get_input_latency`
- `audio\ma_data_converter_get_output_channel_map`
- `audio\ma_data_converter_get_output_latency`
- `audio\ma_data_converter_get_required_input_frame_count`
- `audio\ma_data_converter_init`
- `audio\ma_data_converter_init_preallocated`
- `audio\ma_data_converter_process_pcm_frames`
- `audio\ma_data_converter_reset`
- `audio\ma_data_converter_set_rate`
- `audio\ma_data_converter_set_rate_ratio`
- `audio\ma_data_converter_uninit`
- `audio\ma_deinterleave_pcm_frames`
- `audio\ma_get_bytes_per_frame`
- `audio\ma_get_bytes_per_sample`
- `audio\ma_get_format_name`
- `audio\ma_interleave_pcm_frames`
- `audio\ma_offset_pcm_frames_const_ptr`
- `audio\ma_offset_pcm_frames_const_ptr_f32`
- `audio\ma_offset_pcm_frames_ptr`
- `audio\ma_offset_pcm_frames_ptr_f32`
- `audio\ma_pcm_convert`
- `audio\ma_pcm_f32_to_s16`
- `audio\ma_pcm_f32_to_s24`
- `audio\ma_pcm_f32_to_s32`
- `audio\ma_pcm_f32_to_u8`
- `audio\ma_pcm_s16_to_f32`
- `audio\ma_pcm_s16_to_s24`
- `audio\ma_pcm_s16_to_s32`
- `audio\ma_pcm_s16_to_u8`
- `audio\ma_pcm_s24_to_f32`
- `audio\ma_pcm_s24_to_s16`
- `audio\ma_pcm_s24_to_s32`
- `audio\ma_pcm_s24_to_u8`
- `audio\ma_pcm_s32_to_f32`
- `audio\ma_pcm_s32_to_s16`
- `audio\ma_pcm_s32_to_s24`
- `audio\ma_pcm_s32_to_u8`
- `audio\ma_pcm_u8_to_f32`
- `audio\ma_pcm_u8_to_s16`
- `audio\ma_pcm_u8_to_s24`
- `audio\ma_pcm_u8_to_s32`
- `audio\ma_silence_pcm_frames`


<a id="family-audio-channels"></a>
### Channels and channel maps

- `audio\ma_channel_converter_config_init`
- `audio\ma_channel_converter_get_heap_size`
- `audio\ma_channel_converter_get_input_channel_map`
- `audio\ma_channel_converter_get_output_channel_map`
- `audio\ma_channel_converter_init`
- `audio\ma_channel_converter_init_preallocated`
- `audio\ma_channel_converter_process_pcm_frames`
- `audio\ma_channel_converter_uninit`
- `audio\ma_channel_map_copy`
- `audio\ma_channel_map_copy_or_default`
- `audio\ma_channel_map_get_channel`
- `audio\ma_channel_map_init_blank`
- `audio\ma_channel_map_init_standard`
- `audio\ma_channel_map_is_blank`
- `audio\ma_channel_map_is_equal`
- `audio\ma_channel_map_is_valid`
- `audio\ma_channel_map_to_string`


<a id="family-audio-ring"></a>
### Ring buffers

- `audio\ma_pcm_rb_acquire_read`
- `audio\ma_pcm_rb_acquire_write`
- `audio\ma_pcm_rb_available_read`
- `audio\ma_pcm_rb_available_write`
- `audio\ma_pcm_rb_commit_read`
- `audio\ma_pcm_rb_commit_write`
- `audio\ma_pcm_rb_get_channels`
- `audio\ma_pcm_rb_get_format`
- `audio\ma_pcm_rb_get_sample_rate`
- `audio\ma_pcm_rb_get_subbuffer_offset`
- `audio\ma_pcm_rb_get_subbuffer_ptr`
- `audio\ma_pcm_rb_get_subbuffer_size`
- `audio\ma_pcm_rb_get_subbuffer_stride`
- `audio\ma_pcm_rb_init`
- `audio\ma_pcm_rb_init_ex`
- `audio\ma_pcm_rb_pointer_distance`
- `audio\ma_pcm_rb_reset`
- `audio\ma_pcm_rb_seek_read`
- `audio\ma_pcm_rb_seek_write`
- `audio\ma_pcm_rb_set_sample_rate`
- `audio\ma_pcm_rb_uninit`


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
