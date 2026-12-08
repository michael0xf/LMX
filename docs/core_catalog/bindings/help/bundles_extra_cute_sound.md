# bundles_extra:cute_sound — method reference

Pinned source version: `3.00`. License: zlib (selected alternative; public-domain alternative also retained).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_1202d70e8bc15d9d"></a>
## `cs_error_as_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `cs_error_t` | Audio-library error code whose explanatory text is requested. † |

**LMX result type:** `const_char_ptr`.

```c
const char * cs_error_as_string ( cs_error_t error )
```

**Native result:** `const char *`.

**Call shape [`cs_error_as_string`](../audio.lm2#L953):**

```lm2
audio\cute_sound\cs_error_as_string(input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-833)

Source: [cute_sound.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L196)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_03bdf989d069450c"></a>
## `cs_free_audio_source`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `audio` | `@cs_audio_source_t` | Loaded PCM audio source containing sample data, channel layout and sample rate. † |

```c
void cs_free_audio_source ( cs_audio_source_t * audio )
```

**Native result:** `void`.

**Call shape [`cs_free_audio_source`](../audio.lm2#L1398):**

```lm2
audio\cute_sound\cs_free_audio_source(input_audio)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:1712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1712)

Source: [cute_sound.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L241)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_148441c4effa8003"></a>
## `cs_get_channel_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `audio` | `@const_cs_audio_source_t` | Loaded PCM audio source containing sample data, channel layout and sample rate. † |

**LMX result type:** `int`.

```c
int cs_get_channel_count ( const cs_audio_source_t * audio )
```

**Native result:** `int`.

**Call shape [`cs_get_channel_count`](../audio.lm2#L1379):**

```lm2
audio\cute_sound\cs_get_channel_count(input_audio)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:1748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1748)

Source: [cute_sound.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L272)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a8e5ffa270ef66d6"></a>
## `cs_get_context_ptr`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `@`.

```c
void * cs_get_context_ptr ( )
```

Sometimes useful for dynamic library shenanigans.

**Native result:** `void *`.

**Call form `cs_get_context_ptr`:** C99 f() does not establish the argument contract

**Implementation in header:** [cute_sound.h:1506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1506)

Source: [cute_sound.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L215) · [cute_sound.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L218)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_47bce27fc57079dd"></a>
## `cs_get_global_context`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `@`.

```c
void * cs_get_global_context ( )
```

**Native result:** `void *`.

**Call form `cs_get_global_context`:** C99 f() does not establish the argument contract

**Implementation in header:** [cute_sound.h:2418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2418)

Source: [cute_sound.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L344)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b2c2a06f20113d85"></a>
## `cs_get_global_user_allocator_context`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `@`.

```c
void * cs_get_global_user_allocator_context ( )
```

**Native result:** `void *`.

**Call form `cs_get_global_user_allocator_context`:** C99 f() does not establish the argument contract

**Implementation in header:** [cute_sound.h:2428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2428)

Source: [cute_sound.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L347)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_ea9c8edf52ca843e"></a>
## `cs_get_sample_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `audio` | `@const_cs_audio_source_t` | Loaded PCM audio source containing sample data, channel layout and sample rate. † |

**LMX result type:** `int`.

```c
int cs_get_sample_count ( const cs_audio_source_t * audio )
```

**Native result:** `int`.

**Call shape [`cs_get_sample_count`](../audio.lm2#L1384):**

```lm2
audio\cute_sound\cs_get_sample_count(input_audio)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:1743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1743)

Source: [cute_sound.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L271)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_702e3d9a649549bb"></a>
## `cs_get_sample_rate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `audio` | `@const_cs_audio_source_t` | Loaded PCM audio source containing sample data, channel layout and sample rate. † |

**LMX result type:** `int`.

```c
int cs_get_sample_rate ( const cs_audio_source_t * audio )
```

**Native result:** `int`.

**Call shape [`cs_get_sample_rate`](../audio.lm2#L1389):**

```lm2
audio\cute_sound\cs_get_sample_rate(input_audio)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:1738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1738)

Source: [cute_sound.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L270)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4f9d26ab9acf7975"></a>
## `cs_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `play_frequency_in_Hz` | `uint` | Output playback sample rate in hertz. † |
| `user_allocator_context` | `@` | Custom context forwarded to the application's audio-memory allocator. † |

**LMX result type:** `cs_error_t`.

```c
cs_error_t cs_init ( unsigned play_frequency_in_Hz , void * user_allocator_context )
```

play_frequency_in_Hz depends on your audio files, 44100 is typical.

**Native result:** `cs_error_t`.

**Call shape [`cs_init`](../audio.lm2#L1327):**

```lm2
audio\cute_sound\cs_init(input_play_frequency_in_Hz input_user_allocator_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-996)

Source: [cute_sound.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L201) · [cute_sound.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L204)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4ad2585d388c7fbc"></a>
## `cs_load_ogg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `err` | `@cs_error_t` | Receives the error code explaining why audio loading failed. † |

**LMX result type:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_load_ogg ( const char * path , cs_error_t * err )
```

If stb_vorbis was included *before* cute_sound go ahead and create some functions for dealing with OGG files.

**Native result:** `cs_audio_source_t *`.

**Call shape [`cs_load_ogg`](../audio.lm2#L1124):**

```lm2
audio\cute_sound\cs_load_ogg(input_path input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:1872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1872)

Source: [cute_sound.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L243) · [cute_sound.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L247)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_9b6f2eef056c4204"></a>
## `cs_load_ogg_rw`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rw` | `@SDL_RWops` | SDL input-stream object used to read the encoded audio file. † |
| `err` | `@cs_error_t` | Receives the error code explaining why audio loading failed. † |

**LMX result type:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_load_ogg_rw ( SDL_RWops * rw , cs_error_t * err )
```

Provides the ability to use cs_load_ogg with an SDL_RWops object.

**Native result:** `cs_audio_source_t *`.

**Call shape [`cs_load_ogg_rw`](../audio.lm2#L1268):**

```lm2
audio\cute_sound\cs_load_ogg_rw(input_rw input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1884)

Source: [cute_sound.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L260) · [cute_sound.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L261)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0e9a258fd43788d6"></a>
## `cs_load_wav`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `err` | `@cs_error_t` | Receives the error code explaining why audio loading failed. † |

**LMX result type:** `@cs_audio_source_t`.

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

**Call shape [`cs_load_wav`](../audio.lm2#L1131):**

```lm2
audio\cute_sound\cs_load_wav(input_path input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1573)

Source: [cute_sound.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L226) · [cute_sound.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L239)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1bd191ee30ad090b"></a>
## `cs_load_wav_rw`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@SDL_RWops` | SDL input-stream object used to read the encoded audio file. † |
| `err` | `@cs_error_t` | Receives the error code explaining why audio loading failed. † |

**LMX result type:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_load_wav_rw ( SDL_RWops * context , cs_error_t * err )
```

Provides the ability to use cs_load_wav with an SDL_RWops object.

**Native result:** `cs_audio_source_t *`.

**Call shape [`cs_load_wav_rw`](../audio.lm2#L1256):**

```lm2
audio\cute_sound\cs_load_wav_rw(input_context input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:1783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1783)

Source: [cute_sound.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L255) · [cute_sound.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L256)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_3d2529c4d22f8de7"></a>
## `cs_music_crossfade`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `audio` | `@cs_audio_source_t` | Loaded PCM audio source containing sample data, channel layout and sample rate. † |
| `cross_fade_time` | `float` | Duration in seconds of overlapping fade-out of the old music and fade-in of the new music. † |

```c
void cs_music_crossfade ( cs_audio_source_t * audio , float cross_fade_time )
```

**Native result:** `void`.

**Call shape [`cs_music_crossfade`](../audio.lm2#L1291):**

```lm2
audio\cute_sound\cs_music_crossfade(input_audio input_cross_fade_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2170)

Source: [cute_sound.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L285)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_e48951ff974beadc"></a>
## `cs_music_get_time`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `double`.

```c
double cs_music_get_time ( )
```

**Native result:** `double`.

**Call form `cs_music_get_time`:** C99 f() does not establish the argument contract

**Implementation in header:** [cute_sound.h:2241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2241)

Source: [cute_sound.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L286)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7dc688770ee49b7b"></a>
## `cs_music_pause`

### Arguments

The C declaration does not specify an argument prototype.

```c
void cs_music_pause ( )
```

**Native result:** `void`.

**Call form `cs_music_pause`:** C99 f() does not establish the argument contract

**Implementation in header:** [cute_sound.h:2075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2075)

Source: [cute_sound.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L279)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1cadecee0587ccb2"></a>
## `cs_music_play`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `audio` | `@cs_audio_source_t` | Loaded PCM audio source containing sample data, channel layout and sample rate. † |
| `fade_in_time` | `float` | Duration in seconds of the fade from silence to the music volume. † |

```c
void cs_music_play ( cs_audio_source_t * audio , float fade_in_time )
```

**Native result:** `void`.

**Call shape [`cs_music_play`](../audio.lm2#L1301):**

```lm2
audio\cute_sound\cs_music_play(input_audio input_fade_in_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:1965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1965)

Source: [cute_sound.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L277)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_3ea1f11521777fe6"></a>
## `cs_music_resume`

### Arguments

The C declaration does not specify an argument prototype.

```c
void cs_music_resume ( )
```

**Native result:** `void`.

**Call form `cs_music_resume`:** C99 f() does not establish the argument contract

**Implementation in header:** [cute_sound.h:2085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2085)

Source: [cute_sound.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L280)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_89962fa106e38188"></a>
## `cs_music_set_loop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `true_to_loop` | `native_bool` | True repeats the audio after its end, and false plays it once. † |

```c
void cs_music_set_loop ( bool true_to_loop )
```

**Native result:** `void`.

**Call shape [`cs_music_set_loop`](../audio.lm2#L1344):**

```lm2
audio\cute_sound\cs_music_set_loop(input_true_to_loop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2068)

Source: [cute_sound.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L283)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a56a5c3298250b45"></a>
## `cs_music_set_pitch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pitch` | `float` | Playback-rate multiplier controlling pitch, with 1 preserving the original rate. † |

```c
void cs_music_set_pitch ( float pitch )
```

**Native result:** `void`.

**Call shape [`cs_music_set_pitch`](../audio.lm2#L1093):**

```lm2
audio\cute_sound\cs_music_set_pitch(input_pitch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2061)

Source: [cute_sound.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L282)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_eedff240b515718a"></a>
## `cs_music_set_time`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `time_in_seconds` | `double` | Playback position in seconds from the start of the sound. † |

**LMX result type:** `cs_error_t`.

```c
cs_error_t cs_music_set_time ( double time_in_seconds )
```

**Native result:** `cs_error_t`.

**Call shape [`cs_music_set_time`](../audio.lm2#L1059):**

```lm2
audio\cute_sound\cs_music_set_time(input_time_in_seconds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2247)

Source: [cute_sound.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L287)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_503d3bc3f195349f"></a>
## `cs_music_set_volume`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `volume_0_to_1` | `float` | Linear volume level from 0 for silence to 1 for full volume. † |

```c
void cs_music_set_volume ( float volume_0_to_1 )
```

**Native result:** `void`.

**Call shape [`cs_music_set_volume`](../audio.lm2#L1101):**

```lm2
audio\cute_sound\cs_music_set_volume(input_volume_0_to_1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2053)

Source: [cute_sound.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L281)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7c97e9ac89f1961f"></a>
## `cs_music_stop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fade_out_time` | `float` | Duration in seconds of the fade from the current music volume to silence. † |

```c
void cs_music_stop ( float fade_out_time )
```

**Native result:** `void`.

**Call shape [`cs_music_stop`](../audio.lm2#L1077):**

```lm2
audio\cute_sound\cs_music_stop(input_fade_out_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1985)

Source: [cute_sound.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L278)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_33b3852c63e40e93"></a>
## `cs_music_switch_to`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `audio` | `@cs_audio_source_t` | Loaded PCM audio source containing sample data, channel layout and sample rate. † |
| `fade_out_time` | `float` | Duration in seconds of the fade from the current music volume to silence. † |
| `fade_in_time` | `float` | Duration in seconds of the fade from silence to the music volume. † |

```c
void cs_music_switch_to ( cs_audio_source_t * audio , float fade_out_time , float fade_in_time )
```

**Native result:** `void`.

**Call shape [`cs_music_switch_to`](../audio.lm2#L1314):**

```lm2
audio\cute_sound\cs_music_switch_to(input_audio input_fade_out_time input_fade_in_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2093)

Source: [cute_sound.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L284)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a66f3012e1470771"></a>
## `cs_on_music_finished_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `on_finish` | `cs_on_music_finished_callback_on_finish_callback` | Callback invoked by the mixer when the current music finishes. † |
| `udata` | `@` | Application context passed to the sound-completion callback. † |

```c
void cs_on_music_finished_callback ( void ( * on_finish ) ( void * ) , void * udata )
```

Setup a callback for whenever the current song finishes playing. This will get called from the mixer thread, which means you'll need to deal with a multithreaded callback if you've spawned a separate mixing thread.

**Native result:** `void`.

**Call shape [`cs_on_music_finished_callback`](../audio.lm2#L1166):**

```lm2
audio\cute_sound\cs_on_music_finished_callback(input_on_finish input_udata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2289)

Source: [cute_sound.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L316) · [cute_sound.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L321)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4a6010a2557833bc"></a>
## `cs_on_sound_finished_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `on_finish` | `cs_on_sound_finished_callback_on_finish_callback` | Callback invoked by the mixer with the identifier of a sound that has finished. † |
| `udata` | `@` | Application context passed to the sound-completion callback. † |

```c
void cs_on_sound_finished_callback ( void ( * on_finish ) ( cs_playing_sound_t , void * ) , void * udata )
```

Setup a callback for whenever a sound finishes playing. This will get called from the mixer thread, which means you'll need to deal with a multithreaded callback if you've spawned a separate mixing thread.

**Native result:** `void`.

**Call shape [`cs_on_sound_finished_callback`](../audio.lm2#L1179):**

```lm2
audio\cute_sound\cs_on_sound_finished_callback(input_on_finish input_udata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2283)

Source: [cute_sound.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L309) · [cute_sound.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L314)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_08bac8d509749d6c"></a>
## `cs_play_sound`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `audio` | `@cs_audio_source_t` | Loaded PCM audio source containing sample data, channel layout and sample rate. † |
| `params` | `cs_sound_params_t` | Initial sound settings: pause and loop flags, volume, pan, pitch and start time in seconds. † |

**LMX result type:** `cs_playing_sound_t`.

```c
cs_playing_sound_t cs_play_sound ( cs_audio_source_t * audio , cs_sound_params_t params )
```

**Native result:** `cs_playing_sound_t`.

**Call shape [`cs_play_sound`](../audio.lm2#L1280):**

```lm2
audio\cute_sound\cs_play_sound(input_audio input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2276)

Source: [cute_sound.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L307)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_8168050afbc0dc42"></a>
## `cs_read_mem_ogg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `memory` | `const_void_ptr` | Memory containing the encoded Ogg or WAV audio file. † |
| `size` | `size_t` | Length of the encoded audio buffer in bytes. † |
| `err` | `@cs_error_t` | Receives the error code explaining why audio loading failed. † |

**LMX result type:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_read_mem_ogg ( const void * memory , size_t size , cs_error_t * err )
```

If stb_vorbis was included *before* cute_sound go ahead and create some functions for dealing with OGG files.

**Native result:** `cs_audio_source_t *`.

**Call shape [`cs_read_mem_ogg`](../audio.lm2#L1146):**

```lm2
audio\cute_sound\cs_read_mem_ogg(input_memory input_size input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:1799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1799)

Source: [cute_sound.h:1795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L1795) · [cute_sound.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L248)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_f27bdb9f5215efae"></a>
## `cs_read_mem_wav`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `memory` | `const_void_ptr` | Memory containing the encoded Ogg or WAV audio file. † |
| `size` | `size_t` | Length of the encoded audio buffer in bytes. † |
| `err` | `@cs_error_t` | Receives the error code explaining why audio loading failed. † |

**LMX result type:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_read_mem_wav ( const void * memory , size_t size , cs_error_t * err )
```

**Native result:** `cs_audio_source_t *`.

**Call shape [`cs_read_mem_wav`](../audio.lm2#L1153):**

```lm2
audio\cute_sound\cs_read_mem_wav(input_memory input_size input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:1592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1592)

Source: [cute_sound.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L240)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a6eb0537847c77f5"></a>
## `cs_set_context_ptr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@` | Audio-library context containing the active mixer and playback state. † |

```c
void cs_set_context_ptr ( void * ctx )
```

**Native result:** `void`.

**Call shape [`cs_set_context_ptr`](../audio.lm2#L1361):**

```lm2
audio\cute_sound\cs_set_context_ptr(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:1511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1511)

Source: [cute_sound.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L219)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_ffdbbd59267083d8"></a>
## `cs_set_global_context`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@` | Audio-library context containing the active mixer and playback state. † |

```c
void cs_set_global_context ( void * context )
```

**Native result:** `void`.

**Call shape [`cs_set_global_context`](../audio.lm2#L1353):**

```lm2
audio\cute_sound\cs_set_global_context(input_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2423)

Source: [cute_sound.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L345)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b76b4c8473298edc"></a>
## `cs_set_global_pan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pan_0_to_1` | `float` | Stereo position from 0 at the left speaker to 1 at the right, with 0.5 centred. † |

```c
void cs_set_global_pan ( float pan_0_to_1 )
```

**Native result:** `void`.

**Call shape [`cs_set_global_pan`](../audio.lm2#L1085):**

```lm2
audio\cute_sound\cs_set_global_pan(input_pan_0_to_1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1160)

Source: [cute_sound.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L212)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0c9293dc712899c5"></a>
## `cs_set_global_pause`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `true_for_paused` | `native_bool` | True pauses playback and false allows it to continue. † |

```c
void cs_set_global_pause ( bool true_for_paused )
```

**Native result:** `void`.

**Call shape [`cs_set_global_pause`](../audio.lm2#L1336):**

```lm2
audio\cute_sound\cs_set_global_pause(input_true_for_paused)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1167)

Source: [cute_sound.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L213)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a412059b43d1819c"></a>
## `cs_set_global_user_allocator_context`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `user_allocator_context` | `@` | Custom context forwarded to the application's audio-memory allocator. † |

```c
void cs_set_global_user_allocator_context ( void * user_allocator_context )
```

**Native result:** `void`.

**Call shape [`cs_set_global_user_allocator_context`](../audio.lm2#L1369):**

```lm2
audio\cute_sound\cs_set_global_user_allocator_context(input_user_allocator_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2433)

Source: [cute_sound.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L348)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a85adf3c5a826d5f"></a>
## `cs_set_global_volume`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `volume_0_to_1` | `float` | Linear volume level from 0 for silence to 1 for full volume. † |

```c
void cs_set_global_volume ( float volume_0_to_1 )
```

**Native result:** `void`.

**Call shape [`cs_set_global_volume`](../audio.lm2#L1106):**

```lm2
audio\cute_sound\cs_set_global_volume(input_volume_0_to_1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:1154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1154)

Source: [cute_sound.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L211)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_957767f60272f4ab"></a>
## `cs_set_playing_sounds_volume`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `volume_0_to_1` | `float` | Linear volume level from 0 for silence to 1 for full volume. † |

```c
void cs_set_playing_sounds_volume ( float volume_0_to_1 )
```

**Native result:** `void`.

**Call shape [`cs_set_playing_sounds_volume`](../audio.lm2#L1111):**

```lm2
audio\cute_sound\cs_set_playing_sounds_volume(input_volume_0_to_1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2400)

Source: [cute_sound.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L338)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_fb6989d73ee1817e"></a>
## `cs_shutdown`

### Arguments

The C declaration does not specify an argument prototype.

```c
void cs_shutdown ( )
```

**Native result:** `void`.

**Call form `cs_shutdown`:** C99 f() does not establish the argument contract

**Implementation in header:** [cute_sound.h:1033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1033)

Source: [cute_sound.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L205)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_dd47d890ba72d688"></a>
## `cs_sound_get_is_looped`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Identifier of a particular playing sound instance, distinct from the reusable audio source. † |

**LMX result type:** `native_bool`.

```c
bool cs_sound_get_is_looped ( cs_playing_sound_t sound )
```

**Native result:** `bool`.

**Call shape [`cs_sound_get_is_looped`](../audio.lm2#L1021):**

```lm2
audio\cute_sound\cs_sound_get_is_looped(input_sound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2309)

Source: [cute_sound.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L325)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7b5137610f41bcf7"></a>
## `cs_sound_get_is_paused`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Identifier of a particular playing sound instance, distinct from the reusable audio source. † |

**LMX result type:** `native_bool`.

```c
bool cs_sound_get_is_paused ( cs_playing_sound_t sound )
```

**Native result:** `bool`.

**Call shape [`cs_sound_get_is_paused`](../audio.lm2#L1026):**

```lm2
audio\cute_sound\cs_sound_get_is_paused(input_sound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2302)

Source: [cute_sound.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L324)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_2f4fc24a5d806b69"></a>
## `cs_sound_get_pan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Identifier of a particular playing sound instance, distinct from the reusable audio source. † |

**LMX result type:** `float`.

```c
float cs_sound_get_pan ( cs_playing_sound_t sound )
```

**Native result:** `float`.

**Call shape [`cs_sound_get_pan`](../audio.lm2#L1002):**

```lm2
audio\cute_sound\cs_sound_get_pan(input_sound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2330)

Source: [cute_sound.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L328)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_36985fb4bc066506"></a>
## `cs_sound_get_pitch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Identifier of a particular playing sound instance, distinct from the reusable audio source. † |

**LMX result type:** `float`.

```c
float cs_sound_get_pitch ( cs_playing_sound_t sound )
```

**Native result:** `float`.

**Call shape [`cs_sound_get_pitch`](../audio.lm2#L1007):**

```lm2
audio\cute_sound\cs_sound_get_pitch(input_sound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2323)

Source: [cute_sound.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L327)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_6ba9e60f3882ef6f"></a>
## `cs_sound_get_time`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Identifier of a particular playing sound instance, distinct from the reusable audio source. † |

**LMX result type:** `double`.

```c
double cs_sound_get_time ( cs_playing_sound_t sound )
```

**Native result:** `double`.

**Call shape [`cs_sound_get_time`](../audio.lm2#L993):**

```lm2
audio\cute_sound\cs_sound_get_time(input_sound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2337)

Source: [cute_sound.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L329)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_243b8a34509b5493"></a>
## `cs_sound_get_volume`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Identifier of a particular playing sound instance, distinct from the reusable audio source. † |

**LMX result type:** `float`.

```c
float cs_sound_get_volume ( cs_playing_sound_t sound )
```

**Native result:** `float`.

**Call shape [`cs_sound_get_volume`](../audio.lm2#L1012):**

```lm2
audio\cute_sound\cs_sound_get_volume(input_sound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2316)

Source: [cute_sound.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L326)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_767e52337702525b"></a>
## `cs_sound_is_active`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Identifier of a particular playing sound instance, distinct from the reusable audio source. † |

**LMX result type:** `native_bool`.

```c
bool cs_sound_is_active ( cs_playing_sound_t sound )
```

**Native result:** `bool`.

**Call shape [`cs_sound_is_active`](../audio.lm2#L1031):**

```lm2
audio\cute_sound\cs_sound_is_active(input_sound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2295)

Source: [cute_sound.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L323)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c6f877a128719520"></a>
## `cs_sound_params_default`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `cs_sound_params_t`.

```c
cs_sound_params_t cs_sound_params_default ( )
```

**Native result:** `cs_sound_params_t`.

**Call form `cs_sound_params_default`:** C99 f() does not establish the argument contract

**Implementation in header:** [cute_sound.h:2259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2259)

Source: [cute_sound.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L305)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_114943e2bcdfc1df"></a>
## `cs_sound_set_is_looped`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Identifier of a particular playing sound instance, distinct from the reusable audio source. † |
| `true_for_looped` | `native_bool` | True repeats the audio after its end, and false plays it once. † |

```c
void cs_sound_set_is_looped ( cs_playing_sound_t sound , bool true_for_looped )
```

**Native result:** `void`.

**Call shape [`cs_sound_set_is_looped`](../audio.lm2#L1233):**

```lm2
audio\cute_sound\cs_sound_set_is_looped(input_sound input_true_for_looped)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2351)

Source: [cute_sound.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L331)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4f684c4067c483db"></a>
## `cs_sound_set_is_paused`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Identifier of a particular playing sound instance, distinct from the reusable audio source. † |
| `true_for_paused` | `native_bool` | True pauses playback and false allows it to continue. † |

```c
void cs_sound_set_is_paused ( cs_playing_sound_t sound , bool true_for_paused )
```

**Native result:** `void`.

**Call shape [`cs_sound_set_is_paused`](../audio.lm2#L1243):**

```lm2
audio\cute_sound\cs_sound_set_is_paused(input_sound input_true_for_paused)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2344)

Source: [cute_sound.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L330)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_af8da3a693df7024"></a>
## `cs_sound_set_pan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Identifier of a particular playing sound instance, distinct from the reusable audio source. † |
| `pan_0_to_1` | `float` | Stereo position from 0 at the left speaker to 1 at the right, with 0.5 centred. † |

```c
void cs_sound_set_pan ( cs_playing_sound_t sound , float pan_0_to_1 )
```

**Native result:** `void`.

**Call shape [`cs_sound_set_pan`](../audio.lm2#L1202):**

```lm2
audio\cute_sound\cs_sound_set_pan(input_sound input_pan_0_to_1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2373)

Source: [cute_sound.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L333)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4fb33356b7fd8cd7"></a>
## `cs_sound_set_pitch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Identifier of a particular playing sound instance, distinct from the reusable audio source. † |
| `pitch` | `float` | Playback-rate multiplier controlling pitch, with 1 preserving the original rate. † |

```c
void cs_sound_set_pitch ( cs_playing_sound_t sound , float pitch )
```

**Native result:** `void`.

**Call shape [`cs_sound_set_pitch`](../audio.lm2#L1212):**

```lm2
audio\cute_sound\cs_sound_set_pitch(input_sound input_pitch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2366)

Source: [cute_sound.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L334)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_2fcbd5f51cd3a7be"></a>
## `cs_sound_set_time`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Identifier of a particular playing sound instance, distinct from the reusable audio source. † |
| `time_in_seconds` | `double` | Playback position in seconds from the start of the sound. † |

**LMX result type:** `cs_error_t`.

```c
cs_error_t cs_sound_set_time ( cs_playing_sound_t sound , double time_in_seconds )
```

**Native result:** `cs_error_t`.

**Call shape [`cs_sound_set_time`](../audio.lm2#L1191):**

```lm2
audio\cute_sound\cs_sound_set_time(input_sound input_time_in_seconds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2383)

Source: [cute_sound.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L335)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_073e430a0248fa8b"></a>
## `cs_sound_set_volume`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Identifier of a particular playing sound instance, distinct from the reusable audio source. † |
| `volume_0_to_1` | `float` | Linear volume level from 0 for silence to 1 for full volume. † |

```c
void cs_sound_set_volume ( cs_playing_sound_t sound , float volume_0_to_1 )
```

**Native result:** `void`.

**Call shape [`cs_sound_set_volume`](../audio.lm2#L1222):**

```lm2
audio\cute_sound\cs_sound_set_volume(input_sound input_volume_0_to_1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2358)

Source: [cute_sound.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L332)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_327f4aca1e1e9295"></a>
## `cs_sound_stop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sound` | `cs_playing_sound_t` | Identifier of a particular playing sound instance, distinct from the reusable audio source. † |

```c
void cs_sound_stop ( cs_playing_sound_t sound )
```

**Native result:** `void`.

**Call shape [`cs_sound_stop`](../audio.lm2#L1039):**

```lm2
audio\cute_sound\cs_sound_stop(input_sound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:2393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2393)

Source: [cute_sound.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L336)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5a40d38de1f7933b"></a>
## `cs_stop_all_playing_sounds`

### Arguments

The C declaration does not specify an argument prototype.

```c
void cs_stop_all_playing_sounds ( )
```

**Native result:** `void`.

**Call form `cs_stop_all_playing_sounds`:** C99 f() does not establish the argument contract

**Implementation in header:** [cute_sound.h:2406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2406)

Source: [cute_sound.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L339)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_55d0ac352aafe132"></a>
## `cs_update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dt` | `float` | Elapsed time in seconds since the previous update, used to advance music fades and transitions. † |

```c
void cs_update ( float dt )
```

Call this function once per game-tick.

**Native result:** `void`.

**Call shape [`cs_update`](../audio.lm2#L1069):**

```lm2
audio\cute_sound\cs_update(input_dt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cute_sound.h:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1070)

Source: [cute_sound.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L207) · [cute_sound.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L210)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)
