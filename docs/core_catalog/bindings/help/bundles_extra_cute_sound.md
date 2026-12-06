# bundles_extra:cute_sound — method reference

Pinned source version: `3.00`. License: zlib (selected alternative; public-domain alternative also retained).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_1202d70e8bc15d9d"></a>
## `cs_error_as_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `error` | `cs_error_t` | Parameter of the source C declaration. |

```c
const char * cs_error_as_string ( cs_error_t error )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
audio\cute_sound\cs_error_as_string(error := input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L196)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_03bdf989d069450c"></a>
## `cs_free_audio_source`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `audio` | `cs_audio_source_t *` | Parameter of the source C declaration. |

```c
void cs_free_audio_source ( cs_audio_source_t * audio )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_free_audio_source(audio := input_audio)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L241)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_148441c4effa8003"></a>
## `cs_get_channel_count`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `audio` | `const cs_audio_source_t *` | Parameter of the source C declaration. |

```c
int cs_get_channel_count ( const cs_audio_source_t * audio )
```

**Native result:** `int`.

**Call shape:**

```lm2
audio\cute_sound\cs_get_channel_count(audio := input_audio)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L272)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a8e5ffa270ef66d6"></a>
## `cs_get_context_ptr`

### Arguments

The C declaration does not specify an argument prototype.

```c
void * cs_get_context_ptr ( )
```

Sometimes useful for dynamic library shenanigans.

**Native result:** `void *`.

**Call form:** C99 f() does not establish the argument contract

Source: [cute_sound.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L215) · [cute_sound.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L218)


<a id="method-capi_47bce27fc57079dd"></a>
## `cs_get_global_context`

### Arguments

The C declaration does not specify an argument prototype.

```c
void * cs_get_global_context ( )
```

**Native result:** `void *`.

**Call form:** C99 f() does not establish the argument contract

Source: [cute_sound.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L344)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b2c2a06f20113d85"></a>
## `cs_get_global_user_allocator_context`

### Arguments

The C declaration does not specify an argument prototype.

```c
void * cs_get_global_user_allocator_context ( )
```

**Native result:** `void *`.

**Call form:** C99 f() does not establish the argument contract

Source: [cute_sound.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L347)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ea9c8edf52ca843e"></a>
## `cs_get_sample_count`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `audio` | `const cs_audio_source_t *` | Parameter of the source C declaration. |

```c
int cs_get_sample_count ( const cs_audio_source_t * audio )
```

**Native result:** `int`.

**Call shape:**

```lm2
audio\cute_sound\cs_get_sample_count(audio := input_audio)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L271)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_702e3d9a649549bb"></a>
## `cs_get_sample_rate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `audio` | `const cs_audio_source_t *` | Parameter of the source C declaration. |

```c
int cs_get_sample_rate ( const cs_audio_source_t * audio )
```

**Native result:** `int`.

**Call shape:**

```lm2
audio\cute_sound\cs_get_sample_rate(audio := input_audio)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L270)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4f9d26ab9acf7975"></a>
## `cs_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `play_frequency_in_Hz` | `unsigned` | Parameter of the source C declaration. |
| `user_allocator_context` | `void *` | Parameter of the source C declaration. |

```c
cs_error_t cs_init ( unsigned play_frequency_in_Hz , void * user_allocator_context )
```

play_frequency_in_Hz depends on your audio files, 44100 is typical.

**Native result:** `cs_error_t`.

**Call shape:**

```lm2
audio\cute_sound\cs_init(play_frequency_in_Hz := input_play_frequency_in_Hz; user_allocator_context := input_user_allocator_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L201) · [cute_sound.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L204)


<a id="method-capi_4ad2585d388c7fbc"></a>
## `cs_load_ogg`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const char *` | Parameter of the source C declaration. |
| `err` | `cs_error_t *` | Parameter of the source C declaration. |

```c
cs_audio_source_t * cs_load_ogg ( const char * path , cs_error_t * err )
```

If stb_vorbis was included *before* cute_sound go ahead and create some functions for dealing with OGG files.

**Native result:** `cs_audio_source_t *`.

**Call shape:**

```lm2
audio\cute_sound\cs_load_ogg(path := input_path; err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L243) · [cute_sound.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L247)


<a id="method-capi_9b6f2eef056c4204"></a>
## `cs_load_ogg_rw`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rw` | `SDL_RWops *` | Parameter of the source C declaration. |
| `err` | `cs_error_t *` | Parameter of the source C declaration. |

```c
cs_audio_source_t * cs_load_ogg_rw ( SDL_RWops * rw , cs_error_t * err )
```

Provides the ability to use cs_load_ogg with an SDL_RWops object.

**Native result:** `cs_audio_source_t *`.

**Call shape:**

```lm2
audio\cute_sound\cs_load_ogg_rw(rw := input_rw; err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L260) · [cute_sound.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L261)


<a id="method-capi_0e9a258fd43788d6"></a>
## `cs_load_wav`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const char *` | Parameter of the source C declaration. |
| `err` | `cs_error_t *` | Parameter of the source C declaration. |

```c
cs_audio_source_t * cs_load_wav ( const char * path , cs_error_t * err )
```

Load a WAV file from disk or memory.

Supported WAV formats:
- PCM 8-bit unsigned
- PCM 16-bit signed
- PCM 24-bit signed
- PCM 32-bit signed
- IEEE float 32-bit
- IEEE float 64-bit

Only mono and stereo channel configurations are supported.

**Native result:** `cs_audio_source_t *`.

**Call shape:**

```lm2
audio\cute_sound\cs_load_wav(path := input_path; err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L226) · [cute_sound.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L239)


<a id="method-capi_1bd191ee30ad090b"></a>
## `cs_load_wav_rw`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `context` | `SDL_RWops *` | Parameter of the source C declaration. |
| `err` | `cs_error_t *` | Parameter of the source C declaration. |

```c
cs_audio_source_t * cs_load_wav_rw ( SDL_RWops * context , cs_error_t * err )
```

Provides the ability to use cs_load_wav with an SDL_RWops object.

**Native result:** `cs_audio_source_t *`.

**Call shape:**

```lm2
audio\cute_sound\cs_load_wav_rw(context := input_context; err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L255) · [cute_sound.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L256)


<a id="method-capi_3d2529c4d22f8de7"></a>
## `cs_music_crossfade`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `audio` | `cs_audio_source_t *` | Parameter of the source C declaration. |
| `cross_fade_time` | `float` | Parameter of the source C declaration. |

```c
void cs_music_crossfade ( cs_audio_source_t * audio , float cross_fade_time )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_music_crossfade(audio := input_audio; cross_fade_time := input_cross_fade_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L285)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e48951ff974beadc"></a>
## `cs_music_get_time`

### Arguments

The C declaration does not specify an argument prototype.

```c
double cs_music_get_time ( )
```

**Native result:** `double`.

**Call form:** C99 f() does not establish the argument contract

Source: [cute_sound.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L286)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7dc688770ee49b7b"></a>
## `cs_music_pause`

### Arguments

The C declaration does not specify an argument prototype.

```c
void cs_music_pause ( )
```

**Native result:** `void`.

**Call form:** C99 f() does not establish the argument contract

Source: [cute_sound.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L279)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1cadecee0587ccb2"></a>
## `cs_music_play`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `audio` | `cs_audio_source_t *` | Parameter of the source C declaration. |
| `fade_in_time` | `float` | Parameter of the source C declaration. |

```c
void cs_music_play ( cs_audio_source_t * audio , float fade_in_time )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_music_play(audio := input_audio; fade_in_time := input_fade_in_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L277)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3ea1f11521777fe6"></a>
## `cs_music_resume`

### Arguments

The C declaration does not specify an argument prototype.

```c
void cs_music_resume ( )
```

**Native result:** `void`.

**Call form:** C99 f() does not establish the argument contract

Source: [cute_sound.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L280)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_89962fa106e38188"></a>
## `cs_music_set_loop`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `true_to_loop` | `bool` | Parameter of the source C declaration. |

```c
void cs_music_set_loop ( bool true_to_loop )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_music_set_loop(true_to_loop := input_true_to_loop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L283)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a56a5c3298250b45"></a>
## `cs_music_set_pitch`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pitch` | `float` | Parameter of the source C declaration. |

```c
void cs_music_set_pitch ( float pitch )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_music_set_pitch(pitch := input_pitch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L282)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eedff240b515718a"></a>
## `cs_music_set_time`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `time_in_seconds` | `double` | Parameter of the source C declaration. |

```c
cs_error_t cs_music_set_time ( double time_in_seconds )
```

**Native result:** `cs_error_t`.

**Call shape:**

```lm2
audio\cute_sound\cs_music_set_time(time_in_seconds := input_time_in_seconds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L287)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_503d3bc3f195349f"></a>
## `cs_music_set_volume`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `volume_0_to_1` | `float` | Parameter of the source C declaration. |

```c
void cs_music_set_volume ( float volume_0_to_1 )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_music_set_volume(volume_0_to_1 := input_volume_0_to_1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L281)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7c97e9ac89f1961f"></a>
## `cs_music_stop`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fade_out_time` | `float` | Parameter of the source C declaration. |

```c
void cs_music_stop ( float fade_out_time )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_music_stop(fade_out_time := input_fade_out_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L278)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_33b3852c63e40e93"></a>
## `cs_music_switch_to`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `audio` | `cs_audio_source_t *` | Parameter of the source C declaration. |
| `fade_out_time` | `float` | Parameter of the source C declaration. |
| `fade_in_time` | `float` | Parameter of the source C declaration. |

```c
void cs_music_switch_to ( cs_audio_source_t * audio , float fade_out_time , float fade_in_time )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_music_switch_to(audio := input_audio; fade_out_time := input_fade_out_time; fade_in_time := input_fade_in_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L284)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a66f3012e1470771"></a>
## `cs_on_music_finished_callback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `on_finish` | `void ( * ) ( void * )` | Parameter of the source C declaration. |
| `udata` | `void *` | Parameter of the source C declaration. |

```c
void cs_on_music_finished_callback ( void ( * on_finish ) ( void * ) , void * udata )
```

Setup a callback for whenever the current song finishes playing. This will get called from the mixer thread, which means you'll need to deal with a multithreaded callback if you've spawned a separate mixing thread.

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_on_music_finished_callback(on_finish := input_on_finish; udata := input_udata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L316) · [cute_sound.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L321)


<a id="method-capi_4a6010a2557833bc"></a>
## `cs_on_sound_finished_callback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `on_finish` | `void ( * ) ( cs_playing_sound_t , void * )` | Parameter of the source C declaration. |
| `udata` | `void *` | Parameter of the source C declaration. |

```c
void cs_on_sound_finished_callback ( void ( * on_finish ) ( cs_playing_sound_t , void * ) , void * udata )
```

Setup a callback for whenever a sound finishes playing. This will get called from the mixer thread, which means you'll need to deal with a multithreaded callback if you've spawned a separate mixing thread.

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_on_sound_finished_callback(on_finish := input_on_finish; udata := input_udata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L309) · [cute_sound.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L314)


<a id="method-capi_08bac8d509749d6c"></a>
## `cs_play_sound`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `audio` | `cs_audio_source_t *` | Parameter of the source C declaration. |
| `params` | `cs_sound_params_t` | Parameter of the source C declaration. |

```c
cs_playing_sound_t cs_play_sound ( cs_audio_source_t * audio , cs_sound_params_t params )
```

**Native result:** `cs_playing_sound_t`.

**Call shape:**

```lm2
audio\cute_sound\cs_play_sound(audio := input_audio; params := input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L307)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8168050afbc0dc42"></a>
## `cs_read_mem_ogg`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `memory` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `err` | `cs_error_t *` | Parameter of the source C declaration. |

```c
cs_audio_source_t * cs_read_mem_ogg ( const void * memory , size_t size , cs_error_t * err )
```

If stb_vorbis was included *before* cute_sound go ahead and create some functions for dealing with OGG files.

**Native result:** `cs_audio_source_t *`.

**Call shape:**

```lm2
audio\cute_sound\cs_read_mem_ogg(memory := input_memory; size := input_size; err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:1795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L1795) · [cute_sound.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L248)


<a id="method-capi_f27bdb9f5215efae"></a>
## `cs_read_mem_wav`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `memory` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `err` | `cs_error_t *` | Parameter of the source C declaration. |

```c
cs_audio_source_t * cs_read_mem_wav ( const void * memory , size_t size , cs_error_t * err )
```

**Native result:** `cs_audio_source_t *`.

**Call shape:**

```lm2
audio\cute_sound\cs_read_mem_wav(memory := input_memory; size := input_size; err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L240)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a6eb0537847c77f5"></a>
## `cs_set_context_ptr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `void *` | Parameter of the source C declaration. |

```c
void cs_set_context_ptr ( void * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_set_context_ptr(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L219)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ffdbbd59267083d8"></a>
## `cs_set_global_context`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `context` | `void *` | Parameter of the source C declaration. |

```c
void cs_set_global_context ( void * context )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_set_global_context(context := input_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L345)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b76b4c8473298edc"></a>
## `cs_set_global_pan`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pan_0_to_1` | `float` | Parameter of the source C declaration. |

```c
void cs_set_global_pan ( float pan_0_to_1 )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_set_global_pan(pan_0_to_1 := input_pan_0_to_1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L212)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0c9293dc712899c5"></a>
## `cs_set_global_pause`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `true_for_paused` | `bool` | Parameter of the source C declaration. |

```c
void cs_set_global_pause ( bool true_for_paused )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_set_global_pause(true_for_paused := input_true_for_paused)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L213)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a412059b43d1819c"></a>
## `cs_set_global_user_allocator_context`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `user_allocator_context` | `void *` | Parameter of the source C declaration. |

```c
void cs_set_global_user_allocator_context ( void * user_allocator_context )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_set_global_user_allocator_context(user_allocator_context := input_user_allocator_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L348)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a85adf3c5a826d5f"></a>
## `cs_set_global_volume`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `volume_0_to_1` | `float` | Parameter of the source C declaration. |

```c
void cs_set_global_volume ( float volume_0_to_1 )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_set_global_volume(volume_0_to_1 := input_volume_0_to_1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L211)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_957767f60272f4ab"></a>
## `cs_set_playing_sounds_volume`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `volume_0_to_1` | `float` | Parameter of the source C declaration. |

```c
void cs_set_playing_sounds_volume ( float volume_0_to_1 )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_set_playing_sounds_volume(volume_0_to_1 := input_volume_0_to_1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L338)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fb6989d73ee1817e"></a>
## `cs_shutdown`

### Arguments

The C declaration does not specify an argument prototype.

```c
void cs_shutdown ( )
```

**Native result:** `void`.

**Call form:** C99 f() does not establish the argument contract

Source: [cute_sound.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L205)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dd47d890ba72d688"></a>
## `cs_sound_get_is_looped`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Parameter of the source C declaration. |

```c
bool cs_sound_get_is_looped ( cs_playing_sound_t sound )
```

**Native result:** `bool`.

**Call shape:**

```lm2
audio\cute_sound\cs_sound_get_is_looped(sound := input_sound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L325)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7b5137610f41bcf7"></a>
## `cs_sound_get_is_paused`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Parameter of the source C declaration. |

```c
bool cs_sound_get_is_paused ( cs_playing_sound_t sound )
```

**Native result:** `bool`.

**Call shape:**

```lm2
audio\cute_sound\cs_sound_get_is_paused(sound := input_sound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L324)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2f4fc24a5d806b69"></a>
## `cs_sound_get_pan`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Parameter of the source C declaration. |

```c
float cs_sound_get_pan ( cs_playing_sound_t sound )
```

**Native result:** `float`.

**Call shape:**

```lm2
audio\cute_sound\cs_sound_get_pan(sound := input_sound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L328)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_36985fb4bc066506"></a>
## `cs_sound_get_pitch`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Parameter of the source C declaration. |

```c
float cs_sound_get_pitch ( cs_playing_sound_t sound )
```

**Native result:** `float`.

**Call shape:**

```lm2
audio\cute_sound\cs_sound_get_pitch(sound := input_sound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L327)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6ba9e60f3882ef6f"></a>
## `cs_sound_get_time`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Parameter of the source C declaration. |

```c
double cs_sound_get_time ( cs_playing_sound_t sound )
```

**Native result:** `double`.

**Call shape:**

```lm2
audio\cute_sound\cs_sound_get_time(sound := input_sound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L329)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_243b8a34509b5493"></a>
## `cs_sound_get_volume`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Parameter of the source C declaration. |

```c
float cs_sound_get_volume ( cs_playing_sound_t sound )
```

**Native result:** `float`.

**Call shape:**

```lm2
audio\cute_sound\cs_sound_get_volume(sound := input_sound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L326)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_767e52337702525b"></a>
## `cs_sound_is_active`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Parameter of the source C declaration. |

```c
bool cs_sound_is_active ( cs_playing_sound_t sound )
```

**Native result:** `bool`.

**Call shape:**

```lm2
audio\cute_sound\cs_sound_is_active(sound := input_sound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L323)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c6f877a128719520"></a>
## `cs_sound_params_default`

### Arguments

The C declaration does not specify an argument prototype.

```c
cs_sound_params_t cs_sound_params_default ( )
```

**Native result:** `cs_sound_params_t`.

**Call form:** C99 f() does not establish the argument contract

Source: [cute_sound.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L305)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_114943e2bcdfc1df"></a>
## `cs_sound_set_is_looped`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Parameter of the source C declaration. |
| `true_for_looped` | `bool` | Parameter of the source C declaration. |

```c
void cs_sound_set_is_looped ( cs_playing_sound_t sound , bool true_for_looped )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_sound_set_is_looped(sound := input_sound; true_for_looped := input_true_for_looped)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L331)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4f684c4067c483db"></a>
## `cs_sound_set_is_paused`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Parameter of the source C declaration. |
| `true_for_paused` | `bool` | Parameter of the source C declaration. |

```c
void cs_sound_set_is_paused ( cs_playing_sound_t sound , bool true_for_paused )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_sound_set_is_paused(sound := input_sound; true_for_paused := input_true_for_paused)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L330)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_af8da3a693df7024"></a>
## `cs_sound_set_pan`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Parameter of the source C declaration. |
| `pan_0_to_1` | `float` | Parameter of the source C declaration. |

```c
void cs_sound_set_pan ( cs_playing_sound_t sound , float pan_0_to_1 )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_sound_set_pan(sound := input_sound; pan_0_to_1 := input_pan_0_to_1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L333)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4fb33356b7fd8cd7"></a>
## `cs_sound_set_pitch`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Parameter of the source C declaration. |
| `pitch` | `float` | Parameter of the source C declaration. |

```c
void cs_sound_set_pitch ( cs_playing_sound_t sound , float pitch )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_sound_set_pitch(sound := input_sound; pitch := input_pitch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L334)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2fcbd5f51cd3a7be"></a>
## `cs_sound_set_time`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Parameter of the source C declaration. |
| `time_in_seconds` | `double` | Parameter of the source C declaration. |

```c
cs_error_t cs_sound_set_time ( cs_playing_sound_t sound , double time_in_seconds )
```

**Native result:** `cs_error_t`.

**Call shape:**

```lm2
audio\cute_sound\cs_sound_set_time(sound := input_sound; time_in_seconds := input_time_in_seconds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L335)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_073e430a0248fa8b"></a>
## `cs_sound_set_volume`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Parameter of the source C declaration. |
| `volume_0_to_1` | `float` | Parameter of the source C declaration. |

```c
void cs_sound_set_volume ( cs_playing_sound_t sound , float volume_0_to_1 )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_sound_set_volume(sound := input_sound; volume_0_to_1 := input_volume_0_to_1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L332)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_327f4aca1e1e9295"></a>
## `cs_sound_stop`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Parameter of the source C declaration. |

```c
void cs_sound_stop ( cs_playing_sound_t sound )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_sound_stop(sound := input_sound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L336)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5a40d38de1f7933b"></a>
## `cs_stop_all_playing_sounds`

### Arguments

The C declaration does not specify an argument prototype.

```c
void cs_stop_all_playing_sounds ( )
```

**Native result:** `void`.

**Call form:** C99 f() does not establish the argument contract

Source: [cute_sound.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L339)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_55d0ac352aafe132"></a>
## `cs_update`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dt` | `float` | Parameter of the source C declaration. |

```c
void cs_update ( float dt )
```

Call this function once per game-tick.

**Native result:** `void`.

**Call shape:**

```lm2
audio\cute_sound\cs_update(dt := input_dt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cute_sound.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L207) · [cute_sound.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L210)
