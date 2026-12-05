# Playback and sound control

Playback and sound control — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A sound object connects a source to playback. After loading, set volume, looping and position, start playback and update settings while it plays. Fades and scheduled starts use engine time or PCM frames according to the interface.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L1028) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L48473) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

<a id="purpose-sound"></a>
## Playback and sound control

| Arguments | Meaning and use |
| --- | --- |
| `pSound`, `pGroup`, `sound`, `audio`, `pEngine` | Playing sound, group or loaded data, and the engine owning the sound. |
| `volume_0_to_1`, `pitch` | cute_sound linear volume and pitch/playback-rate multiplier. |
| `volumeBeg`, `volumeEnd` | Fade start/end linear volume; −1 in miniaudio selects the current volume. |
| `fadeLengthInFrames`, `absoluteGlobalTimeInFrames`, `pCursor`, `pLength` | Duration/time and positions measured in PCM frames. |
| `fadeLengthInMilliseconds`, `absoluteGlobalTimeInMilliseconds` | Fade duration or start time in milliseconds. |
| `fade_in_time`, `fade_out_time`, `time_in_seconds` | cute_sound times are in seconds. |
| `flags`, `pFilePath`, `pDataSource`, `pConfig` | Sound creation flags, file/source and settings. |

- [`audio\cs_get_channel_count`](../../docs/core_catalog/bindings/audio.lm2#L69775)
- [`audio\cs_get_context_ptr`](../../docs/core_catalog/bindings/audio.lm2#L69776)
- [`audio\cs_get_global_context`](../../docs/core_catalog/bindings/audio.lm2#L69777)
- [`audio\cs_get_global_user_allocator_context`](../../docs/core_catalog/bindings/audio.lm2#L69778)
- [`audio\cs_get_sample_count`](../../docs/core_catalog/bindings/audio.lm2#L69779)
- [`audio\cs_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L69780)
- [`audio\cs_music_crossfade`](../../docs/core_catalog/bindings/audio.lm2#L69786)
- [`audio\cs_music_get_time`](../../docs/core_catalog/bindings/audio.lm2#L69787)
- [`audio\cs_music_pause`](../../docs/core_catalog/bindings/audio.lm2#L69788)
- [`audio\cs_music_play`](../../docs/core_catalog/bindings/audio.lm2#L69789)
- [`audio\cs_music_resume`](../../docs/core_catalog/bindings/audio.lm2#L69790)
- [`audio\cs_music_set_loop`](../../docs/core_catalog/bindings/audio.lm2#L69791)
- [`audio\cs_music_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L69792)
- [`audio\cs_music_set_time`](../../docs/core_catalog/bindings/audio.lm2#L69793)
- [`audio\cs_music_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L69794)
- [`audio\cs_music_stop`](../../docs/core_catalog/bindings/audio.lm2#L69795)
- [`audio\cs_music_switch_to`](../../docs/core_catalog/bindings/audio.lm2#L69796)
- [`audio\cs_play_sound`](../../docs/core_catalog/bindings/audio.lm2#L69799)
- [`audio\cs_set_context_ptr`](../../docs/core_catalog/bindings/audio.lm2#L69802)
- [`audio\cs_set_global_context`](../../docs/core_catalog/bindings/audio.lm2#L69803)
- [`audio\cs_set_global_pause`](../../docs/core_catalog/bindings/audio.lm2#L69805)
- [`audio\cs_set_global_user_allocator_context`](../../docs/core_catalog/bindings/audio.lm2#L69806)
- [`audio\cs_set_global_volume`](../../docs/core_catalog/bindings/audio.lm2#L69807)
- [`audio\cs_set_playing_sounds_volume`](../../docs/core_catalog/bindings/audio.lm2#L69808)
- [`audio\cs_sound_get_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L69810)
- [`audio\cs_sound_get_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L69811)
- [`audio\cs_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L69813)
- [`audio\cs_sound_get_time`](../../docs/core_catalog/bindings/audio.lm2#L69814)
- [`audio\cs_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L69815)
- [`audio\cs_sound_is_active`](../../docs/core_catalog/bindings/audio.lm2#L69816)
- [`audio\cs_sound_params_default`](../../docs/core_catalog/bindings/audio.lm2#L69817)
- [`audio\cs_sound_set_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L69818)
- [`audio\cs_sound_set_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L69819)
- [`audio\cs_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L69821)
- [`audio\cs_sound_set_time`](../../docs/core_catalog/bindings/audio.lm2#L69822)
- [`audio\cs_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L69823)
- [`audio\cs_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L69824)
- [`audio\cs_stop_all_playing_sounds`](../../docs/core_catalog/bindings/audio.lm2#L69825)
- [`audio\ma_sound_at_end`](../../docs/core_catalog/bindings/audio.lm2#L70691)
- [`audio\ma_sound_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70692)
- [`audio\ma_sound_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L70693)
- [`audio\ma_sound_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L70696)
- [`audio\ma_sound_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70697)
- [`audio\ma_sound_get_cursor_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L70698)
- [`audio\ma_sound_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L70699)
- [`audio\ma_sound_get_data_source`](../../docs/core_catalog/bindings/audio.lm2#L70700)
- [`audio\ma_sound_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L70705)
- [`audio\ma_sound_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70706)
- [`audio\ma_sound_get_length_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L70707)
- [`audio\ma_sound_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L70709)
- [`audio\ma_sound_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L70710)
- [`audio\ma_sound_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L70711)
- [`audio\ma_sound_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L70712)
- [`audio\ma_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L70716)
- [`audio\ma_sound_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L70719)
- [`audio\ma_sound_get_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70720)
- [`audio\ma_sound_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70721)
- [`audio\ma_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L70723)
- [`audio\ma_sound_group_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70724)
- [`audio\ma_sound_group_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L70725)
- [`audio\ma_sound_group_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L70728)
- [`audio\ma_sound_group_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L70733)
- [`audio\ma_sound_group_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L70735)
- [`audio\ma_sound_group_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L70736)
- [`audio\ma_sound_group_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L70737)
- [`audio\ma_sound_group_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L70738)
- [`audio\ma_sound_group_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L70742)
- [`audio\ma_sound_group_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L70745)
- [`audio\ma_sound_group_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70746)
- [`audio\ma_sound_group_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L70748)
- [`audio\ma_sound_group_init`](../../docs/core_catalog/bindings/audio.lm2#L70749)
- [`audio\ma_sound_group_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L70750)
- [`audio\ma_sound_group_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L70751)
- [`audio\ma_sound_group_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70758)
- [`audio\ma_sound_group_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70759)
- [`audio\ma_sound_group_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L70760)
- [`audio\ma_sound_group_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L70761)
- [`audio\ma_sound_group_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L70762)
- [`audio\ma_sound_group_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L70763)
- [`audio\ma_sound_group_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L70767)
- [`audio\ma_sound_group_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L70770)
- [`audio\ma_sound_group_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70772)
- [`audio\ma_sound_group_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70773)
- [`audio\ma_sound_group_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70774)
- [`audio\ma_sound_group_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70775)
- [`audio\ma_sound_group_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L70777)
- [`audio\ma_sound_group_start`](../../docs/core_catalog/bindings/audio.lm2#L70778)
- [`audio\ma_sound_group_stop`](../../docs/core_catalog/bindings/audio.lm2#L70779)
- [`audio\ma_sound_group_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70780)
- [`audio\ma_sound_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L70781)
- [`audio\ma_sound_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L70782)
- [`audio\ma_sound_init_from_data_source`](../../docs/core_catalog/bindings/audio.lm2#L70783)
- [`audio\ma_sound_init_from_file`](../../docs/core_catalog/bindings/audio.lm2#L70784)
- [`audio\ma_sound_init_from_file_w`](../../docs/core_catalog/bindings/audio.lm2#L70785)
- [`audio\ma_sound_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L70786)
- [`audio\ma_sound_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L70787)
- [`audio\ma_sound_reset_fade`](../../docs/core_catalog/bindings/audio.lm2#L70789)
- [`audio\ma_sound_reset_start_time`](../../docs/core_catalog/bindings/audio.lm2#L70790)
- [`audio\ma_sound_reset_stop_time`](../../docs/core_catalog/bindings/audio.lm2#L70791)
- [`audio\ma_sound_reset_stop_time_and_fade`](../../docs/core_catalog/bindings/audio.lm2#L70792)
- [`audio\ma_sound_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L70793)
- [`audio\ma_sound_seek_to_second`](../../docs/core_catalog/bindings/audio.lm2#L70794)
- [`audio\ma_sound_set_end_callback`](../../docs/core_catalog/bindings/audio.lm2#L70800)
- [`audio\ma_sound_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70801)
- [`audio\ma_sound_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70802)
- [`audio\ma_sound_set_fade_start_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70803)
- [`audio\ma_sound_set_fade_start_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70804)
- [`audio\ma_sound_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L70805)
- [`audio\ma_sound_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L70806)
- [`audio\ma_sound_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L70807)
- [`audio\ma_sound_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L70808)
- [`audio\ma_sound_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L70809)
- [`audio\ma_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L70813)
- [`audio\ma_sound_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L70816)
- [`audio\ma_sound_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70818)
- [`audio\ma_sound_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70819)
- [`audio\ma_sound_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70820)
- [`audio\ma_sound_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70821)
- [`audio\ma_sound_set_stop_time_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70822)
- [`audio\ma_sound_set_stop_time_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70823)
- [`audio\ma_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L70825)
- [`audio\ma_sound_start`](../../docs/core_catalog/bindings/audio.lm2#L70826)
- [`audio\ma_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L70827)
- [`audio\ma_sound_stop_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L70828)
- [`audio\ma_sound_stop_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L70829)
- [`audio\ma_sound_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70830)

<a id="example-capi_148441c4effa8003"></a>
### Example: `audio\cs_get_channel_count`

Inspect the channel count of a prepared mono PCM source.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: audio\cute_sound\prepared\cs_get_channel_count(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `audio` | A live cs_audio_source_t loaded from a valid mono PCM WAV fixture; it has one channel. |

Conditions of this example:

- Prepare the mono source through the supported loader, retain it for the query and release it with the matching source-free function; no device playback is required.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx#L62)


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
