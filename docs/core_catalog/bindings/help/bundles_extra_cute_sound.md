# bundles_extra:cute_sound — method reference

Pinned source version: `3.00`. License: zlib (selected alternative; public-domain alternative also retained).

<a id="example"></a>
## LMX example · `cs_get_channel_count`

Inspect a loaded audio source before choosing a processing path.

```lm2
MonoSource:
    const: @audio\cute_sound\cs_audio_source_t: recording
    return: int
    run:
        int: channels := audio\cute_sound\cs_get_channel_count(recording)
        return: channels = 1
```

A mono recording reports one channel. The method identifies sources suitable for single-channel processing.

[`cs_get_channel_count`](#method-capi_148441c4effa8003)

## Practical examples

- [Load a WAV source without an audio device](#scenario-more_systems_cute_sound_wav)

## Function examples

[`cs_free_audio_source`](#worked-capi_03bdf989d069450c) · [`cs_init`](#worked-capi_4f9d26ab9acf7975) · [`cs_load_ogg`](#worked-capi_4ad2585d388c7fbc) · [`cs_set_global_pan`](#worked-capi_b76b4c8473298edc)

[`cs_sound_get_pan`](#worked-capi_2f4fc24a5d806b69) · [`cs_sound_get_pitch`](#worked-capi_36985fb4bc066506)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_1202d70e8bc15d9d"></a>
## `cs_error_as_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `cs_error_t` | Audio-library error code whose explanatory text is requested. † |

**LMX result type:** `const: @char`.

```c
const char * cs_error_as_string ( cs_error_t error )
```

**Native result:** `const char *`.

**Call shape [`cs_error_as_string`](../audio.lm2#L962):**

```lm2
audio\cute_sound\cs_error_as_string(input_error)
```

**Implementation in header:** [cute_sound.h:833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-833) · [LMX adapter: audio.lm2:957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-957)

Source: [cute_sound.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-196) · [LMX adapter: audio.lm2:957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-957)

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

**Call shape [`cs_free_audio_source`](../audio.lm2#L1434):**

```lm2
audio\cute_sound\cs_free_audio_source(input_audio)
```

<a id="worked-capi_03bdf989d069450c"></a>
**LMX example · `cs_free_audio_source`**

Release a sound source once when leaving a scene, even if cleanup runs twice.

```lm2
if: ownsSource
    audio\cute_sound\cs_free_audio_source(soundSource)
    ownsSource := 0
```

The scene gives up ownership after the first call. If the sound is still playing, the library defers freeing its memory.

**Implementation in header:** [cute_sound.h:1712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1712) · [LMX adapter: audio.lm2:1430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1430)

Source: [cute_sound.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-241) · [LMX adapter: audio.lm2:1430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1430)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_148441c4effa8003"></a>
## `cs_get_channel_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `audio` | `const: @cs_audio_source_t` | Loaded PCM audio source containing sample data, channel layout and sample rate. † |

**LMX result type:** `int`.

```c
int cs_get_channel_count ( const cs_audio_source_t * audio )
```

**Native result:** `int`.

**Call shape [`cs_get_channel_count`](../audio.lm2#L1413):**

```lm2
audio\cute_sound\cs_get_channel_count(input_audio)
```

**Implementation in header:** [cute_sound.h:1748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1748) · [LMX adapter: audio.lm2:1407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1407)

Source: [cute_sound.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-272) · [LMX adapter: audio.lm2:1407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1407)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a8e5ffa270ef66d6"></a>
## `cs_get_context_ptr`

Sometimes useful for dynamic library shenanigans.

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `@`.

```c
void * cs_get_context_ptr ( )
```

**Native result:** `void *`.

**Call form `cs_get_context_ptr`:** C99 f() does not establish the argument contract

**Implementation in header:** [cute_sound.h:1506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1506) · [LMX description: bundles_extra_cute_sound.lmx:72](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-72)

Source: [cute_sound.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-215) · [LMX description: bundles_extra_cute_sound.lmx:72](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-72) · [cute_sound.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-218) · [LMX description: bundles_extra_cute_sound.lmx:72](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-72)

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

**Implementation in header:** [cute_sound.h:2418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2418) · [LMX description: bundles_extra_cute_sound.lmx:73](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-73)

Source: [cute_sound.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-344) · [LMX description: bundles_extra_cute_sound.lmx:73](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-73)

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

**Implementation in header:** [cute_sound.h:2428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2428) · [LMX description: bundles_extra_cute_sound.lmx:74](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-74)

Source: [cute_sound.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-347) · [LMX description: bundles_extra_cute_sound.lmx:74](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-74)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_ea9c8edf52ca843e"></a>
## `cs_get_sample_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `audio` | `const: @cs_audio_source_t` | Loaded PCM audio source containing sample data, channel layout and sample rate. † |

**LMX result type:** `int`.

```c
int cs_get_sample_count ( const cs_audio_source_t * audio )
```

**Native result:** `int`.

**Call shape [`cs_get_sample_count`](../audio.lm2#L1419):**

```lm2
audio\cute_sound\cs_get_sample_count(input_audio)
```

**Implementation in header:** [cute_sound.h:1743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1743) · [LMX adapter: audio.lm2:1407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1407)

Source: [cute_sound.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-271) · [LMX adapter: audio.lm2:1407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1407)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_702e3d9a649549bb"></a>
## `cs_get_sample_rate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `audio` | `const: @cs_audio_source_t` | Loaded PCM audio source containing sample data, channel layout and sample rate. † |

**LMX result type:** `int`.

```c
int cs_get_sample_rate ( const cs_audio_source_t * audio )
```

**Native result:** `int`.

**Call shape [`cs_get_sample_rate`](../audio.lm2#L1425):**

```lm2
audio\cute_sound\cs_get_sample_rate(input_audio)
```

**Implementation in header:** [cute_sound.h:1738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1738) · [LMX adapter: audio.lm2:1407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1407)

Source: [cute_sound.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-270) · [LMX adapter: audio.lm2:1407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1407)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4f9d26ab9acf7975"></a>
## `cs_init`

play_frequency_in_Hz depends on your audio files, 44100 is typical.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `play_frequency_in_Hz` | `uint` | Output playback sample rate in hertz. † |
| `user_allocator_context` | `@` | Custom context forwarded to the application's audio-memory allocator. † |

**LMX result type:** `cs_error_t`.

```c
cs_error_t cs_init ( unsigned play_frequency_in_Hz , void * user_allocator_context )
```

**Native result:** `cs_error_t`.

**Call shape [`cs_init`](../audio.lm2#L1360):**

```lm2
audio\cute_sound\cs_init(input_play_frequency_in_Hz input_user_allocator_context)
```

<a id="worked-capi_4f9d26ab9acf7975"></a>
**LMX example · `cs_init`**

Collect the inputs of `cs_init` in one method description.

```lm2
ReadCsInit:
    uint: play_frequency_in_Hz
    @: user_allocator_context
    return: audio\cute_sound\cs_error_t
    run:
        return: audio\cute_sound\cs_init(play_frequency_in_Hz user_allocator_context)
```

Calling `run` yields a `cs_error_t` value that another method of the same input type can receive.

**Implementation in header:** [cute_sound.h:996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-996) · [LMX adapter: audio.lm2:1352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1352)

Source: [cute_sound.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-201) · [LMX adapter: audio.lm2:1352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1352) · [cute_sound.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-204) · [LMX adapter: audio.lm2:1352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1352)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4ad2585d388c7fbc"></a>
## `cs_load_ogg`

If stb_vorbis was included *before* cute_sound go ahead and create some functions for dealing with OGG files.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `err` | `@cs_error_t` | Receives the error code explaining why audio loading failed. † |

**LMX result type:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_load_ogg ( const char * path , cs_error_t * err )
```

**Native result:** `cs_audio_source_t *`.

**Call shape [`cs_load_ogg`](../audio.lm2#L1149):**

```lm2
audio\cute_sound\cs_load_ogg(input_path input_err)
```

<a id="worked-capi_4ad2585d388c7fbc"></a>
**LMX example · `cs_load_ogg`**

Save the address returned by `cs_load_ogg` and check it before accessing the data.

```lm2
@audio\cute_sound\cs_audio_source_t: address := audio\cute_sound\cs_load_ogg(path err)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [cute_sound.h:1872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1872) · [LMX adapter: audio.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1141)

Source: [cute_sound.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-243) · [LMX adapter: audio.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1141) · [cute_sound.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-247) · [LMX adapter: audio.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1141)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_9b6f2eef056c4204"></a>
## `cs_load_ogg_rw`

Provides the ability to use cs_load_ogg with an SDL_RWops object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rw` | `@SDL_RWops` | SDL input-stream object used to read the encoded audio file. † |
| `err` | `@cs_error_t` | Receives the error code explaining why audio loading failed. † |

**LMX result type:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_load_ogg_rw ( SDL_RWops * rw , cs_error_t * err )
```

**Native result:** `cs_audio_source_t *`.

**Call shape [`cs_load_ogg_rw`](../audio.lm2#L1300):**

```lm2
audio\cute_sound\cs_load_ogg_rw(input_rw input_err)
```

**Implementation in header:** [cute_sound.h:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1884) · [LMX adapter: audio.lm2:1292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1292)

Source: [cute_sound.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-260) · [LMX adapter: audio.lm2:1292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1292) · [cute_sound.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-261) · [LMX adapter: audio.lm2:1292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1292)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0e9a258fd43788d6"></a>
## `cs_load_wav`

Load a WAV file from disk or memory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `err` | `@cs_error_t` | Receives the error code explaining why audio loading failed. † |

**LMX result type:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_load_wav ( const char * path , cs_error_t * err )
```

**Native result:** `cs_audio_source_t *`.

**Call shape [`cs_load_wav`](../audio.lm2#L1156):**

```lm2
audio\cute_sound\cs_load_wav(input_path input_err)
```

<details>
<summary>Details from the library documentation</summary>

Supported WAV formats:
- PCM 8-bit unsigned
- PCM 16-bit signed
- PCM 24-bit signed
- PCM 32-bit signed
- IEEE float 32-bit
- IEEE float 64-bit

Only mono and stereo channel configurations are supported.

</details>

**Implementation in header:** [cute_sound.h:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1573) · [LMX adapter: audio.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1141)

Source: [cute_sound.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-226) · [LMX adapter: audio.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1141) · [cute_sound.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-239) · [LMX adapter: audio.lm2:1141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1141)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1bd191ee30ad090b"></a>
## `cs_load_wav_rw`

Provides the ability to use cs_load_wav with an SDL_RWops object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@SDL_RWops` | SDL input-stream object used to read the encoded audio file. † |
| `err` | `@cs_error_t` | Receives the error code explaining why audio loading failed. † |

**LMX result type:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_load_wav_rw ( SDL_RWops * context , cs_error_t * err )
```

**Native result:** `cs_audio_source_t *`.

**Call shape [`cs_load_wav_rw`](../audio.lm2#L1288):**

```lm2
audio\cute_sound\cs_load_wav_rw(input_context input_err)
```

**Implementation in header:** [cute_sound.h:1783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1783) · [LMX adapter: audio.lm2:1280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1280)

Source: [cute_sound.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-255) · [LMX adapter: audio.lm2:1280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1280) · [cute_sound.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-256) · [LMX adapter: audio.lm2:1280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1280)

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

**Call shape [`cs_music_crossfade`](../audio.lm2#L1325):**

```lm2
audio\cute_sound\cs_music_crossfade(input_audio input_cross_fade_time)
```

**Implementation in header:** [cute_sound.h:2170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2170) · [LMX adapter: audio.lm2:1318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1318)

Source: [cute_sound.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-285) · [LMX adapter: audio.lm2:1318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1318)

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

**Implementation in header:** [cute_sound.h:2241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2241) · [LMX description: bundles_extra_cute_sound.lmx:131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-131)

Source: [cute_sound.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-286) · [LMX description: bundles_extra_cute_sound.lmx:131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-131)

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

**Implementation in header:** [cute_sound.h:2075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2075) · [LMX description: bundles_extra_cute_sound.lmx:132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-132)

Source: [cute_sound.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-279) · [LMX description: bundles_extra_cute_sound.lmx:132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-132)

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

**Call shape [`cs_music_play`](../audio.lm2#L1335):**

```lm2
audio\cute_sound\cs_music_play(input_audio input_fade_in_time)
```

**Implementation in header:** [cute_sound.h:1965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1965) · [LMX adapter: audio.lm2:1329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1329)

Source: [cute_sound.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-277) · [LMX adapter: audio.lm2:1329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1329)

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

**Implementation in header:** [cute_sound.h:2085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2085) · [LMX description: bundles_extra_cute_sound.lmx:134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-134)

Source: [cute_sound.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-280) · [LMX description: bundles_extra_cute_sound.lmx:134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-134)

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

**Call shape [`cs_music_set_loop`](../audio.lm2#L1377):**

```lm2
audio\cute_sound\cs_music_set_loop(input_true_to_loop)
```

**Implementation in header:** [cute_sound.h:2068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2068) · [LMX adapter: audio.lm2:1373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1373)

Source: [cute_sound.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-283) · [LMX adapter: audio.lm2:1373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1373)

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

**Call shape [`cs_music_set_pitch`](../audio.lm2#L1118):**

```lm2
audio\cute_sound\cs_music_set_pitch(input_pitch)
```

**Implementation in header:** [cute_sound.h:2061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2061) · [LMX adapter: audio.lm2:1114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1114)

Source: [cute_sound.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-282) · [LMX adapter: audio.lm2:1114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1114)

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

**Call shape [`cs_music_set_time`](../audio.lm2#L1084):**

```lm2
audio\cute_sound\cs_music_set_time(input_time_in_seconds)
```

**Implementation in header:** [cute_sound.h:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2247) · [LMX adapter: audio.lm2:1079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1079)

Source: [cute_sound.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-287) · [LMX adapter: audio.lm2:1079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1079)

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

**Call shape [`cs_music_set_volume`](../audio.lm2#L1126):**

```lm2
audio\cute_sound\cs_music_set_volume(input_volume_0_to_1)
```

**Implementation in header:** [cute_sound.h:2053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2053) · [LMX adapter: audio.lm2:1122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1122)

Source: [cute_sound.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-281) · [LMX adapter: audio.lm2:1122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1122)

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

**Call shape [`cs_music_stop`](../audio.lm2#L1102):**

```lm2
audio\cute_sound\cs_music_stop(input_fade_out_time)
```

**Implementation in header:** [cute_sound.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1985) · [LMX adapter: audio.lm2:1098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1098)

Source: [cute_sound.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-278) · [LMX adapter: audio.lm2:1098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1098)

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

**Call shape [`cs_music_switch_to`](../audio.lm2#L1347):**

```lm2
audio\cute_sound\cs_music_switch_to(input_audio input_fade_out_time input_fade_in_time)
```

**Implementation in header:** [cute_sound.h:2093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2093) · [LMX adapter: audio.lm2:1340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1340)

Source: [cute_sound.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-284) · [LMX adapter: audio.lm2:1340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1340)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a66f3012e1470771"></a>
## `cs_on_music_finished_callback`

Setup a callback for whenever the current song finishes playing. This will get called from the mixer thread, which means you'll need to deal with a multithreaded callback if you've spawned a separate mixing thread.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `on_finish` | `cs_on_music_finished_callback_on_finish_callback` | Callback invoked by the mixer when the current music finishes. † |
| `udata` | `@` | Application context passed to the sound-completion callback. † |

```c
void cs_on_music_finished_callback ( void ( * on_finish ) ( void * ) , void * udata )
```

**Native result:** `void`.

**Call shape [`cs_on_music_finished_callback`](../audio.lm2#L1191):**

```lm2
audio\cute_sound\cs_on_music_finished_callback(input_on_finish input_udata)
```

**Implementation in header:** [cute_sound.h:2289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2289) · [LMX adapter: audio.lm2:1183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1183)

Source: [cute_sound.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-316) · [LMX adapter: audio.lm2:1183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1183) · [cute_sound.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-321) · [LMX adapter: audio.lm2:1183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4a6010a2557833bc"></a>
## `cs_on_sound_finished_callback`

Setup a callback for whenever a sound finishes playing. This will get called from the mixer thread, which means you'll need to deal with a multithreaded callback if you've spawned a separate mixing thread.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `on_finish` | `cs_on_sound_finished_callback_on_finish_callback` | Callback invoked by the mixer with the identifier of a sound that has finished. † |
| `udata` | `@` | Application context passed to the sound-completion callback. † |

```c
void cs_on_sound_finished_callback ( void ( * on_finish ) ( cs_playing_sound_t , void * ) , void * udata )
```

**Native result:** `void`.

**Call shape [`cs_on_sound_finished_callback`](../audio.lm2#L1205):**

```lm2
audio\cute_sound\cs_on_sound_finished_callback(input_on_finish input_udata)
```

**Implementation in header:** [cute_sound.h:2283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2283) · [LMX adapter: audio.lm2:1196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1196)

Source: [cute_sound.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-309) · [LMX adapter: audio.lm2:1196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1196) · [cute_sound.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-314) · [LMX adapter: audio.lm2:1196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1196)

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

**Call shape [`cs_play_sound`](../audio.lm2#L1313):**

```lm2
audio\cute_sound\cs_play_sound(input_audio input_params)
```

**Implementation in header:** [cute_sound.h:2276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2276) · [LMX adapter: audio.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1305)

Source: [cute_sound.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-307) · [LMX adapter: audio.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1305)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_8168050afbc0dc42"></a>
## `cs_read_mem_ogg`

If stb_vorbis was included *before* cute_sound go ahead and create some functions for dealing with OGG files.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `memory` | `const: @` | Memory containing the encoded Ogg or WAV audio file. † |
| `size` | `size_t` | Length of the encoded audio buffer in bytes. † |
| `err` | `@cs_error_t` | Receives the error code explaining why audio loading failed. † |

**LMX result type:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_read_mem_ogg ( const void * memory , size_t size , cs_error_t * err )
```

**Native result:** `cs_audio_source_t *`.

**Call shape [`cs_read_mem_ogg`](../audio.lm2#L1171):**

```lm2
audio\cute_sound\cs_read_mem_ogg(input_memory input_size input_err)
```

**Implementation in header:** [cute_sound.h:1799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1799) · [LMX adapter: audio.lm2:1161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1161)

Source: [cute_sound.h:1795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1795) · [LMX adapter: audio.lm2:1161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1161) · [cute_sound.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-248) · [LMX adapter: audio.lm2:1161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1161)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_f27bdb9f5215efae"></a>
## `cs_read_mem_wav`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `memory` | `const: @` | Memory containing the encoded Ogg or WAV audio file. † |
| `size` | `size_t` | Length of the encoded audio buffer in bytes. † |
| `err` | `@cs_error_t` | Receives the error code explaining why audio loading failed. † |

**LMX result type:** `@cs_audio_source_t`.

```c
cs_audio_source_t * cs_read_mem_wav ( const void * memory , size_t size , cs_error_t * err )
```

**Native result:** `cs_audio_source_t *`.

**Call shape [`cs_read_mem_wav`](../audio.lm2#L1178):**

```lm2
audio\cute_sound\cs_read_mem_wav(input_memory input_size input_err)
```

**Implementation in header:** [cute_sound.h:1592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1592) · [LMX adapter: audio.lm2:1161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1161)

Source: [cute_sound.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-240) · [LMX adapter: audio.lm2:1161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1161)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)

<a id="scenario-more_systems_cute_sound_wav"></a>
**Load a WAV source without an audio device**

Read an in-memory WAV containing four mono samples. Loading a source separately from playback lets an application prepare audio in advance.

```lm3
include: "../bindings/audio.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/bundles_extra_cute_sound.lm2"
include: "fixtures/more_systems_media.lm3"

MoreSystemsCuteSoundWav:
    return: int
    run:
        audio\cute_sound\cs_error_t: error
        @audio\cute_sound\cs_audio_source_t: source := audio\cute_sound\cs_read_mem_wav(@SystemsFixtures\wav[0] length(SystemsFixtures\wav) @error)
        Standard\assert(source != 0 && error = CuteSoundNative\CUTE_SOUND_ERROR_NONE())
        Standard\assert(audio\cute_sound\cs_get_sample_rate(source) = 8000 && audio\cute_sound\cs_get_channel_count(source) = 1)
        Standard\assert(audio\cute_sound\cs_get_sample_count(source) = 4)
        audio\cute_sound\cs_free_audio_source(source)
        Standard\assert(audio\cute_sound\cs_read_mem_wav(@SystemsFixtures\wav[0] 8 @error) = 0)
        Standard\assert(error = CuteSoundNative\CUTE_SOUND_ERROR_THE_FILE_IS_NOT_A_WAV_FILE())
        Standard\puts("cute_sound source: 8000 Hz, mono, 4 samples")
        return: 0
```

The source reports 8000 Hz, one channel and four samples. A truncated header is rejected; release the valid source without starting a device.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_sound_wav.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_sound_wav.lm3&lang=en&ref=main#line-1)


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

**Call shape [`cs_set_context_ptr`](../audio.lm2#L1394):**

```lm2
audio\cute_sound\cs_set_context_ptr(input_ctx)
```

**Implementation in header:** [cute_sound.h:1511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1511) · [LMX adapter: audio.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1390)

Source: [cute_sound.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-219) · [LMX adapter: audio.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1390)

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

**Call shape [`cs_set_global_context`](../audio.lm2#L1386):**

```lm2
audio\cute_sound\cs_set_global_context(input_context)
```

**Implementation in header:** [cute_sound.h:2423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2423) · [LMX adapter: audio.lm2:1382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1382)

Source: [cute_sound.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-345) · [LMX adapter: audio.lm2:1382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1382)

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

**Call shape [`cs_set_global_pan`](../audio.lm2#L1110):**

```lm2
audio\cute_sound\cs_set_global_pan(input_pan_0_to_1)
```

<a id="worked-capi_b76b4c8473298edc"></a>
**LMX example · `cs_set_global_pan`**

Place the sound at the centre of the stereo field.

```lm2
float: left := 0.0, right := 1.0
audio\cute_sound\cs_set_global_pan((left + right) / 2.0)
```

Position 0.5 is halfway between the two extremes.

**Implementation in header:** [cute_sound.h:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1160) · [LMX adapter: audio.lm2:1106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1106)

Source: [cute_sound.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-212) · [LMX adapter: audio.lm2:1106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1106)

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

**Call shape [`cs_set_global_pause`](../audio.lm2#L1369):**

```lm2
audio\cute_sound\cs_set_global_pause(input_true_for_paused)
```

**Implementation in header:** [cute_sound.h:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1167) · [LMX adapter: audio.lm2:1365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1365)

Source: [cute_sound.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-213) · [LMX adapter: audio.lm2:1365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1365)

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

**Call shape [`cs_set_global_user_allocator_context`](../audio.lm2#L1402):**

```lm2
audio\cute_sound\cs_set_global_user_allocator_context(input_user_allocator_context)
```

**Implementation in header:** [cute_sound.h:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2433) · [LMX adapter: audio.lm2:1398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1398)

Source: [cute_sound.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-348) · [LMX adapter: audio.lm2:1398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1398)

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

**Call shape [`cs_set_global_volume`](../audio.lm2#L1131):**

```lm2
audio\cute_sound\cs_set_global_volume(input_volume_0_to_1)
```

**Implementation in header:** [cute_sound.h:1154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1154) · [LMX adapter: audio.lm2:1122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1122)

Source: [cute_sound.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-211) · [LMX adapter: audio.lm2:1122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1122)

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

**Call shape [`cs_set_playing_sounds_volume`](../audio.lm2#L1136):**

```lm2
audio\cute_sound\cs_set_playing_sounds_volume(input_volume_0_to_1)
```

**Implementation in header:** [cute_sound.h:2400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2400) · [LMX adapter: audio.lm2:1122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1122)

Source: [cute_sound.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-338) · [LMX adapter: audio.lm2:1122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1122)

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

**Implementation in header:** [cute_sound.h:1033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1033) · [LMX description: bundles_extra_cute_sound.lmx:168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-168)

Source: [cute_sound.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-205) · [LMX description: bundles_extra_cute_sound.lmx:168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-168)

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

**Call shape [`cs_sound_get_is_looped`](../audio.lm2#L1041):**

```lm2
audio\cute_sound\cs_sound_get_is_looped(input_sound)
```

**Implementation in header:** [cute_sound.h:2309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2309) · [LMX adapter: audio.lm2:1035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1035)

Source: [cute_sound.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-325) · [LMX adapter: audio.lm2:1035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1035)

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

**Call shape [`cs_sound_get_is_paused`](../audio.lm2#L1047):**

```lm2
audio\cute_sound\cs_sound_get_is_paused(input_sound)
```

**Implementation in header:** [cute_sound.h:2302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2302) · [LMX adapter: audio.lm2:1035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1035)

Source: [cute_sound.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-324) · [LMX adapter: audio.lm2:1035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1035)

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

**Call shape [`cs_sound_get_pan`](../audio.lm2#L1019):**

```lm2
audio\cute_sound\cs_sound_get_pan(input_sound)
```

<a id="worked-capi_2f4fc24a5d806b69"></a>
**LMX example · `cs_sound_get_pan`**

Measure how far the result of `cs_sound_get_pan` lies from `reference`.

```lm2
float:
    observed := audio\cute_sound\cs_sound_get_pan(sound)
    difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**Implementation in header:** [cute_sound.h:2330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2330) · [LMX adapter: audio.lm2:1013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1013)

Source: [cute_sound.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-328) · [LMX adapter: audio.lm2:1013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1013)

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

**Call shape [`cs_sound_get_pitch`](../audio.lm2#L1025):**

```lm2
audio\cute_sound\cs_sound_get_pitch(input_sound)
```

<a id="worked-capi_36985fb4bc066506"></a>
**LMX example · `cs_sound_get_pitch`**

Measure how far the result of `cs_sound_get_pitch` lies from `reference`.

```lm2
float:
    observed := audio\cute_sound\cs_sound_get_pitch(sound)
    difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**Implementation in header:** [cute_sound.h:2323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2323) · [LMX adapter: audio.lm2:1013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1013)

Source: [cute_sound.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-327) · [LMX adapter: audio.lm2:1013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1013)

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

**Call shape [`cs_sound_get_time`](../audio.lm2#L1009):**

```lm2
audio\cute_sound\cs_sound_get_time(input_sound)
```

**Implementation in header:** [cute_sound.h:2337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2337) · [LMX adapter: audio.lm2:1003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1003)

Source: [cute_sound.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-329) · [LMX adapter: audio.lm2:1003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1003)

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

**Call shape [`cs_sound_get_volume`](../audio.lm2#L1031):**

```lm2
audio\cute_sound\cs_sound_get_volume(input_sound)
```

**Implementation in header:** [cute_sound.h:2316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2316) · [LMX adapter: audio.lm2:1013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1013)

Source: [cute_sound.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-326) · [LMX adapter: audio.lm2:1013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1013)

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

**Call shape [`cs_sound_is_active`](../audio.lm2#L1053):**

```lm2
audio\cute_sound\cs_sound_is_active(input_sound)
```

**Implementation in header:** [cute_sound.h:2295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2295) · [LMX adapter: audio.lm2:1035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1035)

Source: [cute_sound.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-323) · [LMX adapter: audio.lm2:1035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1035)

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

**Implementation in header:** [cute_sound.h:2259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2259) · [LMX description: bundles_extra_cute_sound.lmx:176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-176)

Source: [cute_sound.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-305) · [LMX description: bundles_extra_cute_sound.lmx:176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-176)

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

**Call shape [`cs_sound_set_is_looped`](../audio.lm2#L1264):**

```lm2
audio\cute_sound\cs_sound_set_is_looped(input_sound input_true_for_looped)
```

**Implementation in header:** [cute_sound.h:2351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2351) · [LMX adapter: audio.lm2:1257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1257)

Source: [cute_sound.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-331) · [LMX adapter: audio.lm2:1257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1257)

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

**Call shape [`cs_sound_set_is_paused`](../audio.lm2#L1275):**

```lm2
audio\cute_sound\cs_sound_set_is_paused(input_sound input_true_for_paused)
```

**Implementation in header:** [cute_sound.h:2344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2344) · [LMX adapter: audio.lm2:1268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1268)

Source: [cute_sound.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-330) · [LMX adapter: audio.lm2:1268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1268)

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

**Call shape [`cs_sound_set_pan`](../audio.lm2#L1230):**

```lm2
audio\cute_sound\cs_sound_set_pan(input_sound input_pan_0_to_1)
```

**Implementation in header:** [cute_sound.h:2373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2373) · [LMX adapter: audio.lm2:1223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1223)

Source: [cute_sound.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-333) · [LMX adapter: audio.lm2:1223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1223)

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

**Call shape [`cs_sound_set_pitch`](../audio.lm2#L1241):**

```lm2
audio\cute_sound\cs_sound_set_pitch(input_sound input_pitch)
```

**Implementation in header:** [cute_sound.h:2366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2366) · [LMX adapter: audio.lm2:1234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1234)

Source: [cute_sound.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-334) · [LMX adapter: audio.lm2:1234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1234)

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

**Call shape [`cs_sound_set_time`](../audio.lm2#L1218):**

```lm2
audio\cute_sound\cs_sound_set_time(input_sound input_time_in_seconds)
```

**Implementation in header:** [cute_sound.h:2383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2383) · [LMX adapter: audio.lm2:1210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1210)

Source: [cute_sound.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-335) · [LMX adapter: audio.lm2:1210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1210)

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

**Call shape [`cs_sound_set_volume`](../audio.lm2#L1252):**

```lm2
audio\cute_sound\cs_sound_set_volume(input_sound input_volume_0_to_1)
```

**Implementation in header:** [cute_sound.h:2358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2358) · [LMX adapter: audio.lm2:1245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1245)

Source: [cute_sound.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-332) · [LMX adapter: audio.lm2:1245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1245)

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

**Call shape [`cs_sound_stop`](../audio.lm2#L1062):**

```lm2
audio\cute_sound\cs_sound_stop(input_sound)
```

**Implementation in header:** [cute_sound.h:2393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2393) · [LMX adapter: audio.lm2:1057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1057)

Source: [cute_sound.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-336) · [LMX adapter: audio.lm2:1057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1057)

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

**Implementation in header:** [cute_sound.h:2406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-2406) · [LMX description: bundles_extra_cute_sound.lmx:184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-184)

Source: [cute_sound.h:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-339) · [LMX description: bundles_extra_cute_sound.lmx:184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=en#line-184)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_55d0ac352aafe132"></a>
## `cs_update`

Call this function once per game-tick.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dt` | `float` | Elapsed time in seconds since the previous update, used to advance music fades and transitions. † |

```c
void cs_update ( float dt )
```

**Native result:** `void`.

**Call shape [`cs_update`](../audio.lm2#L1094):**

```lm2
audio\cute_sound\cs_update(input_dt)
```

**Implementation in header:** [cute_sound.h:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-1070) · [LMX adapter: audio.lm2:1089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1089)

Source: [cute_sound.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-207) · [LMX adapter: audio.lm2:1089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1089) · [cute_sound.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=en#line-210) · [LMX adapter: audio.lm2:1089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-1089)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: cute_sound](https://github.com/RandyGaul/cute_headers)
