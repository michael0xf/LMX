# cute_sound

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Group: `audio`.

<a id="library-bundles-extra-cute-sound"></a>
## cute_sound

Load audio sources and schedule playback/mixing through owned engine objects. Source metadata can be queried without starting an audio output device.

[Library help](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3) · [Operation catalog](../../docs/core_catalog/catalog/bundles_extra_cute_sound.lmx)

### Example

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
| `audio` | A live cs\_audio\_source\_t loaded from a valid mono PCM WAV fixture; it has one channel. |

Conditions of this example:

- Prepare the mono source through the supported loader, retain it for the query and release it with the matching source-free function; no device playback is required.

The example check expects: `1`.

[Example, result check and source references](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`audio\cs_error_as_string`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L196) | `const char * cs_error_as_string ( cs_error_t error )` |
| [`audio\cs_free_audio_source`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L241) | `void cs_free_audio_source ( cs_audio_source_t * audio )` |
| [`audio\cs_get_channel_count`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L272) | `int cs_get_channel_count ( const cs_audio_source_t * audio )` |
| [`audio\cs_get_context_ptr`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L218) | Sometimes useful for dynamic library shenanigans. `void * cs_get_context_ptr ( )` |
| [`audio\cs_get_global_context`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L344) | `void * cs_get_global_context ( )` |
| [`audio\cs_get_global_user_allocator_context`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L347) | `void * cs_get_global_user_allocator_context ( )` |
| [`audio\cs_get_sample_count`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L271) | `int cs_get_sample_count ( const cs_audio_source_t * audio )` |
| [`audio\cs_get_sample_rate`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L270) | `int cs_get_sample_rate ( const cs_audio_source_t * audio )` |
| [`audio\cs_init`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L204) | play\_frequency\_in\_Hz depends on your audio files, 44100 is typical. `cs_error_t cs_init ( unsigned play_frequency_in_Hz , void * user_allocator_context )` |
| [`audio\cs_load_ogg`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L247) | `cs_audio_source_t * cs_load_ogg ( const char * path , cs_error_t * err )` |
| [`audio\cs_load_ogg_rw`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L261) | `cs_audio_source_t * cs_load_ogg_rw ( SDL_RWops * rw , cs_error_t * err )` |
| [`audio\cs_load_wav`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L239) | Load a WAV file from disk or memory. `cs_audio_source_t * cs_load_wav ( const char * path , cs_error_t * err )` |
| [`audio\cs_load_wav_rw`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L256) | `cs_audio_source_t * cs_load_wav_rw ( SDL_RWops * context , cs_error_t * err )` |
| [`audio\cs_music_crossfade`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L285) | `void cs_music_crossfade ( cs_audio_source_t * audio , float cross_fade_time )` |
| [`audio\cs_music_get_time`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L286) | `double cs_music_get_time ( )` |
| [`audio\cs_music_pause`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L279) | `void cs_music_pause ( )` |
| [`audio\cs_music_play`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L277) | `void cs_music_play ( cs_audio_source_t * audio , float fade_in_time )` |
| [`audio\cs_music_resume`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L280) | `void cs_music_resume ( )` |
| [`audio\cs_music_set_loop`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L283) | `void cs_music_set_loop ( bool true_to_loop )` |
| [`audio\cs_music_set_pitch`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L282) | `void cs_music_set_pitch ( float pitch )` |
| [`audio\cs_music_set_time`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L287) | `cs_error_t cs_music_set_time ( double time_in_seconds )` |
| [`audio\cs_music_set_volume`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L281) | `void cs_music_set_volume ( float volume_0_to_1 )` |
| [`audio\cs_music_stop`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L278) | `void cs_music_stop ( float fade_out_time )` |
| [`audio\cs_music_switch_to`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L284) | `void cs_music_switch_to ( cs_audio_source_t * audio , float fade_out_time , float fade_in_time )` |
| [`audio\cs_on_music_finished_callback`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L321) | `void cs_on_music_finished_callback ( void ( * on_finish ) ( void * ) , void * udata )` |
| [`audio\cs_on_sound_finished_callback`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L314) | `void cs_on_sound_finished_callback ( void ( * on_finish ) ( cs_playing_sound_t , void * ) , void * udata )` |
| [`audio\cs_play_sound`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L307) | `cs_playing_sound_t cs_play_sound ( cs_audio_source_t * audio , cs_sound_params_t params )` |
| [`audio\cs_read_mem_ogg`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L248) | `cs_audio_source_t * cs_read_mem_ogg ( const void * memory , size_t size , cs_error_t * err )` |
| [`audio\cs_read_mem_wav`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L240) | `cs_audio_source_t * cs_read_mem_wav ( const void * memory , size_t size , cs_error_t * err )` |
| [`audio\cs_set_context_ptr`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L219) | `void cs_set_context_ptr ( void * ctx )` |
| [`audio\cs_set_global_context`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L345) | `void cs_set_global_context ( void * context )` |
| [`audio\cs_set_global_pan`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L212) | `void cs_set_global_pan ( float pan_0_to_1 )` |
| [`audio\cs_set_global_pause`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L213) | `void cs_set_global_pause ( bool true_for_paused )` |
| [`audio\cs_set_global_user_allocator_context`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L348) | `void cs_set_global_user_allocator_context ( void * user_allocator_context )` |
| [`audio\cs_set_global_volume`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L211) | `void cs_set_global_volume ( float volume_0_to_1 )` |
| [`audio\cs_set_playing_sounds_volume`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L338) | `void cs_set_playing_sounds_volume ( float volume_0_to_1 )` |
| [`audio\cs_shutdown`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L205) | `void cs_shutdown ( )` |
| [`audio\cs_sound_get_is_looped`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L325) | `bool cs_sound_get_is_looped ( cs_playing_sound_t sound )` |
| [`audio\cs_sound_get_is_paused`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L324) | `bool cs_sound_get_is_paused ( cs_playing_sound_t sound )` |
| [`audio\cs_sound_get_pan`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L328) | `float cs_sound_get_pan ( cs_playing_sound_t sound )` |
| [`audio\cs_sound_get_pitch`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L327) | `float cs_sound_get_pitch ( cs_playing_sound_t sound )` |
| [`audio\cs_sound_get_time`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L329) | `double cs_sound_get_time ( cs_playing_sound_t sound )` |
| [`audio\cs_sound_get_volume`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L326) | `float cs_sound_get_volume ( cs_playing_sound_t sound )` |
| [`audio\cs_sound_is_active`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L323) | `bool cs_sound_is_active ( cs_playing_sound_t sound )` |
| [`audio\cs_sound_params_default`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L305) | `cs_sound_params_t cs_sound_params_default ( )` |
| [`audio\cs_sound_set_is_looped`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L331) | `void cs_sound_set_is_looped ( cs_playing_sound_t sound , bool true_for_looped )` |
| [`audio\cs_sound_set_is_paused`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L330) | `void cs_sound_set_is_paused ( cs_playing_sound_t sound , bool true_for_paused )` |
| [`audio\cs_sound_set_pan`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L333) | `void cs_sound_set_pan ( cs_playing_sound_t sound , float pan_0_to_1 )` |
| [`audio\cs_sound_set_pitch`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L334) | `void cs_sound_set_pitch ( cs_playing_sound_t sound , float pitch )` |
| [`audio\cs_sound_set_time`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L335) | `cs_error_t cs_sound_set_time ( cs_playing_sound_t sound , double time_in_seconds )` |
| [`audio\cs_sound_set_volume`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L332) | `void cs_sound_set_volume ( cs_playing_sound_t sound , float volume_0_to_1 )` |
| [`audio\cs_sound_stop`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L336) | `void cs_sound_stop ( cs_playing_sound_t sound )` |
| [`audio\cs_stop_all_playing_sounds`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L339) | `void cs_stop_all_playing_sounds ( )` |
| [`audio\cs_update`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L210) | Call this function once per game-tick. `void cs_update ( float dt )` |

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
