# Playback and sound control

Playback and sound control — the cute_sound and miniaudio libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A sound object connects a source to playback. After loading, set volume, looping and position, start playback and update settings while it plays. Fades and scheduled starts use engine time or PCM frames according to the interface.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sound | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L923) | Load audio sources and schedule playback/mixing through owned engine objects. |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L43170) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |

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

- [`audio\cs_get_channel_count`](../../docs/core_catalog/bindings/audio.lm2#L1297)
- [`audio\cs_get_context_ptr`](../../docs/core_catalog/bindings/audio.lm2#L1185)
- [`audio\cs_get_global_context`](../../docs/core_catalog/bindings/audio.lm2#L1190)
- [`audio\cs_get_global_user_allocator_context`](../../docs/core_catalog/bindings/audio.lm2#L1195)
- [`audio\cs_get_sample_count`](../../docs/core_catalog/bindings/audio.lm2#L1302)
- [`audio\cs_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L1307)
- [`audio\cs_music_crossfade`](../../docs/core_catalog/bindings/audio.lm2#L1109)
- [`audio\cs_music_get_time`](../../docs/core_catalog/bindings/audio.lm2#L1200)
- [`audio\cs_music_pause`](../../docs/core_catalog/bindings/audio.lm2#L1205)
- [`audio\cs_music_play`](../../docs/core_catalog/bindings/audio.lm2#L1120)
- [`audio\cs_music_resume`](../../docs/core_catalog/bindings/audio.lm2#L1210)
- [`audio\cs_music_set_loop`](../../docs/core_catalog/bindings/audio.lm2#L939)
- [`audio\cs_music_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L991)
- [`audio\cs_music_set_time`](../../docs/core_catalog/bindings/audio.lm2#L950)
- [`audio\cs_music_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L1001)
- [`audio\cs_music_stop`](../../docs/core_catalog/bindings/audio.lm2#L971)
- [`audio\cs_music_switch_to`](../../docs/core_catalog/bindings/audio.lm2#L1133)
- [`audio\cs_play_sound`](../../docs/core_catalog/bindings/audio.lm2#L1145)
- [`audio\cs_set_context_ptr`](../../docs/core_catalog/bindings/audio.lm2#L1338)
- [`audio\cs_set_global_context`](../../docs/core_catalog/bindings/audio.lm2#L1317)
- [`audio\cs_set_global_pause`](../../docs/core_catalog/bindings/audio.lm2#L929)
- [`audio\cs_set_global_user_allocator_context`](../../docs/core_catalog/bindings/audio.lm2#L1375)
- [`audio\cs_set_global_volume`](../../docs/core_catalog/bindings/audio.lm2#L1006)
- [`audio\cs_set_playing_sounds_volume`](../../docs/core_catalog/bindings/audio.lm2#L1011)
- [`audio\cs_sound_get_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L1246)
- [`audio\cs_sound_get_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L1251)
- [`audio\cs_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L1261)
- [`audio\cs_sound_get_time`](../../docs/core_catalog/bindings/audio.lm2#L1266)
- [`audio\cs_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L1271)
- [`audio\cs_sound_is_active`](../../docs/core_catalog/bindings/audio.lm2#L1276)
- [`audio\cs_sound_params_default`](../../docs/core_catalog/bindings/audio.lm2#L1220)
- [`audio\cs_sound_set_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L1040)
- [`audio\cs_sound_set_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L1051)
- [`audio\cs_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L1086)
- [`audio\cs_sound_set_time`](../../docs/core_catalog/bindings/audio.lm2#L1063)
- [`audio\cs_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L1097)
- [`audio\cs_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L1281)
- [`audio\cs_stop_all_playing_sounds`](../../docs/core_catalog/bindings/audio.lm2#L1225)
- [`audio\ma_sound_at_end`](../../docs/core_catalog/bindings/audio.lm2#L50837)
- [`audio\ma_sound_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47355)
- [`audio\ma_sound_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L49437)
- [`audio\ma_sound_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L50847)
- [`audio\ma_sound_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51018)
- [`audio\ma_sound_get_cursor_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L51023)
- [`audio\ma_sound_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L46599)
- [`audio\ma_sound_get_data_source`](../../docs/core_catalog/bindings/audio.lm2#L50852)
- [`audio\ma_sound_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L50877)
- [`audio\ma_sound_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L51047)
- [`audio\ma_sound_get_length_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L51052)
- [`audio\ma_sound_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L50887)
- [`audio\ma_sound_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L50892)
- [`audio\ma_sound_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L50897)
- [`audio\ma_sound_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L50902)
- [`audio\ma_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L50922)
- [`audio\ma_sound_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L50937)
- [`audio\ma_sound_get_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L50942)
- [`audio\ma_sound_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50947)
- [`audio\ma_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L50957)
- [`audio\ma_sound_group_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47360)
- [`audio\ma_sound_group_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L49442)
- [`audio\ma_sound_group_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L49713)
- [`audio\ma_sound_group_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L49738)
- [`audio\ma_sound_group_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L49748)
- [`audio\ma_sound_group_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L49753)
- [`audio\ma_sound_group_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L49758)
- [`audio\ma_sound_group_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L49763)
- [`audio\ma_sound_group_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L49783)
- [`audio\ma_sound_group_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L49798)
- [`audio\ma_sound_group_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49803)
- [`audio\ma_sound_group_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L49813)
- [`audio\ma_sound_group_init`](../../docs/core_catalog/bindings/audio.lm2#L45478)
- [`audio\ma_sound_group_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L49465)
- [`audio\ma_sound_group_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L49818)
- [`audio\ma_sound_group_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L44481)
- [`audio\ma_sound_group_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44468)
- [`audio\ma_sound_group_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L43948)
- [`audio\ma_sound_group_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L43959)
- [`audio\ma_sound_group_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L43970)
- [`audio\ma_sound_group_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L43981)
- [`audio\ma_sound_group_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L44003)
- [`audio\ma_sound_group_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L44014)
- [`audio\ma_sound_group_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L44854)
- [`audio\ma_sound_group_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44838)
- [`audio\ma_sound_group_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L44859)
- [`audio\ma_sound_group_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44843)
- [`audio\ma_sound_group_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L44025)
- [`audio\ma_sound_group_start`](../../docs/core_catalog/bindings/audio.lm2#L49828)
- [`audio\ma_sound_group_stop`](../../docs/core_catalog/bindings/audio.lm2#L49833)
- [`audio\ma_sound_group_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49838)
- [`audio\ma_sound_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L46840)
- [`audio\ma_sound_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L49477)
- [`audio\ma_sound_init_from_data_source`](../../docs/core_catalog/bindings/audio.lm2#L46826)
- [`audio\ma_sound_init_from_file`](../../docs/core_catalog/bindings/audio.lm2#L46679)
- [`audio\ma_sound_init_from_file_w`](../../docs/core_catalog/bindings/audio.lm2#L46684)
- [`audio\ma_sound_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L50962)
- [`audio\ma_sound_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L50967)
- [`audio\ma_sound_reset_fade`](../../docs/core_catalog/bindings/audio.lm2#L50977)
- [`audio\ma_sound_reset_start_time`](../../docs/core_catalog/bindings/audio.lm2#L50982)
- [`audio\ma_sound_reset_stop_time`](../../docs/core_catalog/bindings/audio.lm2#L50987)
- [`audio\ma_sound_reset_stop_time_and_fade`](../../docs/core_catalog/bindings/audio.lm2#L50992)
- [`audio\ma_sound_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L45201)
- [`audio\ma_sound_seek_to_second`](../../docs/core_catalog/bindings/audio.lm2#L44179)
- [`audio\ma_sound_set_end_callback`](../../docs/core_catalog/bindings/audio.lm2#L44600)
- [`audio\ma_sound_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L44507)
- [`audio\ma_sound_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44494)
- [`audio\ma_sound_set_fade_start_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L44550)
- [`audio\ma_sound_set_fade_start_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44536)
- [`audio\ma_sound_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L45212)
- [`audio\ma_sound_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L44102)
- [`audio\ma_sound_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L44113)
- [`audio\ma_sound_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L44124)
- [`audio\ma_sound_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L44135)
- [`audio\ma_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L44157)
- [`audio\ma_sound_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L44168)
- [`audio\ma_sound_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L45147)
- [`audio\ma_sound_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45131)
- [`audio\ma_sound_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L45152)
- [`audio\ma_sound_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45136)
- [`audio\ma_sound_set_stop_time_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L45903)
- [`audio\ma_sound_set_stop_time_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45891)
- [`audio\ma_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L44190)
- [`audio\ma_sound_start`](../../docs/core_catalog/bindings/audio.lm2#L50997)
- [`audio\ma_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L51002)
- [`audio\ma_sound_stop_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L45185)
- [`audio\ma_sound_stop_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45190)
- [`audio\ma_sound_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51007)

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
