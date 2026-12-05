# Playback and sound control

Playback and sound control — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Group: `audio`.

A sound object connects a source to playback. After loading, set volume, looping and position, start playback and update settings while it plays. Fades and scheduled starts use engine time or PCM frames according to the interface.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-sound"></a>
## Playback and sound control

- `audio\cs_get_channel_count`
- `audio\cs_get_context_ptr`
- `audio\cs_get_global_context`
- `audio\cs_get_global_user_allocator_context`
- `audio\cs_get_sample_count`
- `audio\cs_get_sample_rate`
- `audio\cs_music_crossfade`
- `audio\cs_music_get_time`
- `audio\cs_music_pause`
- `audio\cs_music_play`
- `audio\cs_music_resume`
- `audio\cs_music_set_loop`
- `audio\cs_music_set_pitch`
- `audio\cs_music_set_time`
- `audio\cs_music_set_volume`
- `audio\cs_music_stop`
- `audio\cs_music_switch_to`
- `audio\cs_play_sound`
- `audio\cs_set_context_ptr`
- `audio\cs_set_global_context`
- `audio\cs_set_global_pause`
- `audio\cs_set_global_user_allocator_context`
- `audio\cs_set_global_volume`
- `audio\cs_set_playing_sounds_volume`
- `audio\cs_sound_get_is_looped`
- `audio\cs_sound_get_is_paused`
- `audio\cs_sound_get_pitch`
- `audio\cs_sound_get_time`
- `audio\cs_sound_get_volume`
- `audio\cs_sound_is_active`
- `audio\cs_sound_params_default`
- `audio\cs_sound_set_is_looped`
- `audio\cs_sound_set_is_paused`
- `audio\cs_sound_set_pitch`
- `audio\cs_sound_set_time`
- `audio\cs_sound_set_volume`
- `audio\cs_sound_stop`
- `audio\cs_stop_all_playing_sounds`
- `audio\ma_sound_at_end`
- `audio\ma_sound_config_init`
- `audio\ma_sound_config_init_2`
- `audio\ma_sound_get_current_fade_volume`
- `audio\ma_sound_get_cursor_in_pcm_frames`
- `audio\ma_sound_get_cursor_in_seconds`
- `audio\ma_sound_get_data_format`
- `audio\ma_sound_get_data_source`
- `audio\ma_sound_get_engine`
- `audio\ma_sound_get_length_in_pcm_frames`
- `audio\ma_sound_get_length_in_seconds`
- `audio\ma_sound_get_max_distance`
- `audio\ma_sound_get_max_gain`
- `audio\ma_sound_get_min_distance`
- `audio\ma_sound_get_min_gain`
- `audio\ma_sound_get_pitch`
- `audio\ma_sound_get_rolloff`
- `audio\ma_sound_get_time_in_milliseconds`
- `audio\ma_sound_get_time_in_pcm_frames`
- `audio\ma_sound_get_volume`
- `audio\ma_sound_group_config_init`
- `audio\ma_sound_group_config_init_2`
- `audio\ma_sound_group_get_current_fade_volume`
- `audio\ma_sound_group_get_engine`
- `audio\ma_sound_group_get_max_distance`
- `audio\ma_sound_group_get_max_gain`
- `audio\ma_sound_group_get_min_distance`
- `audio\ma_sound_group_get_min_gain`
- `audio\ma_sound_group_get_pitch`
- `audio\ma_sound_group_get_rolloff`
- `audio\ma_sound_group_get_time_in_pcm_frames`
- `audio\ma_sound_group_get_volume`
- `audio\ma_sound_group_init`
- `audio\ma_sound_group_init_ex`
- `audio\ma_sound_group_is_playing`
- `audio\ma_sound_group_set_fade_in_milliseconds`
- `audio\ma_sound_group_set_fade_in_pcm_frames`
- `audio\ma_sound_group_set_max_distance`
- `audio\ma_sound_group_set_max_gain`
- `audio\ma_sound_group_set_min_distance`
- `audio\ma_sound_group_set_min_gain`
- `audio\ma_sound_group_set_pitch`
- `audio\ma_sound_group_set_rolloff`
- `audio\ma_sound_group_set_start_time_in_milliseconds`
- `audio\ma_sound_group_set_start_time_in_pcm_frames`
- `audio\ma_sound_group_set_stop_time_in_milliseconds`
- `audio\ma_sound_group_set_stop_time_in_pcm_frames`
- `audio\ma_sound_group_set_volume`
- `audio\ma_sound_group_start`
- `audio\ma_sound_group_stop`
- `audio\ma_sound_group_uninit`
- `audio\ma_sound_init_copy`
- `audio\ma_sound_init_ex`
- `audio\ma_sound_init_from_data_source`
- `audio\ma_sound_init_from_file`
- `audio\ma_sound_init_from_file_w`
- `audio\ma_sound_is_looping`
- `audio\ma_sound_is_playing`
- `audio\ma_sound_reset_fade`
- `audio\ma_sound_reset_start_time`
- `audio\ma_sound_reset_stop_time`
- `audio\ma_sound_reset_stop_time_and_fade`
- `audio\ma_sound_seek_to_pcm_frame`
- `audio\ma_sound_seek_to_second`
- `audio\ma_sound_set_end_callback`
- `audio\ma_sound_set_fade_in_milliseconds`
- `audio\ma_sound_set_fade_in_pcm_frames`
- `audio\ma_sound_set_fade_start_in_milliseconds`
- `audio\ma_sound_set_fade_start_in_pcm_frames`
- `audio\ma_sound_set_looping`
- `audio\ma_sound_set_max_distance`
- `audio\ma_sound_set_max_gain`
- `audio\ma_sound_set_min_distance`
- `audio\ma_sound_set_min_gain`
- `audio\ma_sound_set_pitch`
- `audio\ma_sound_set_rolloff`
- `audio\ma_sound_set_start_time_in_milliseconds`
- `audio\ma_sound_set_start_time_in_pcm_frames`
- `audio\ma_sound_set_stop_time_in_milliseconds`
- `audio\ma_sound_set_stop_time_in_pcm_frames`
- `audio\ma_sound_set_stop_time_with_fade_in_milliseconds`
- `audio\ma_sound_set_stop_time_with_fade_in_pcm_frames`
- `audio\ma_sound_set_volume`
- `audio\ma_sound_start`
- `audio\ma_sound_stop`
- `audio\ma_sound_stop_with_fade_in_milliseconds`
- `audio\ma_sound_stop_with_fade_in_pcm_frames`
- `audio\ma_sound_uninit`

<a id="example-capi_148441c4effa8003"></a>
### Example: `audio\cs_get_channel_count`

Inspect the channel count of a prepared mono PCM source.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_bundles_extra_cute_sound\capi_148441c4effa8003(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `audio` | A live cs_audio_source_t loaded from a valid mono PCM WAV fixture; it has one channel. |

Conditions of this example:

- Prepare the mono source through the supported loader, retain it for the query and release it with the matching source-free function; no device playback is required.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx#L61)


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
