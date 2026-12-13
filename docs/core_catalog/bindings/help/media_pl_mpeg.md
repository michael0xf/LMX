# media:pl_mpeg — method reference

Pinned source version: `c871f2be022ece7ef4f64230b4fb8e1fb9eb6023`. License: MIT.

<a id="example"></a>
## LMX example · `plm_buffer_get_remaining`

Wrap hexadecimal bytes `00 00 01 B3` in an MPEG buffer. Check that a four-byte sequence start code fits before reading.

```lm2
CanReadStartCode:
    @video\pl_mpeg\plm_buffer_t: buffer
    return: int
    run:
        size_t: remaining := video\pl_mpeg\plm_buffer_get_remaining(buffer)
        return: remaining >= 4
```

All four bytes remain. The length check permits a read, while the bytes themselves identify the code.

[`plm_buffer_get_remaining`](#method-capi_c159a44fbad96ea6)

## Practical examples

- [Convert luma and chroma planes into RGB](#scenario-more_systems_plmpeg_yuv_rgb)

## Function examples

[`plm_get_width`](#worked-capi_8f743c3fad5bb492)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_069b75a031c88c74"></a>
## `plm_audio_create_with_buffer`

----------------------------------------------------------------------------- plm_audio public API Decode MPEG-1 Audio Layer II ("mp2") data into raw samples

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@plm_buffer_t` | Input byte buffer for the MPEG decoder or demultiplexer. † |
| `destroy_when_done` | `int` | Nonzero transfers responsibility for destroying the supplied input buffer to the created decoder or demuxer. † |

**LMX result type:** `@plm_audio_t`.

```c
plm_audio_t * plm_audio_create_with_buffer ( plm_buffer_t * buffer , int destroy_when_done )
```

**Native result:** `plm_audio_t *`.

**Call shape [`plm_audio_create_with_buffer`](../video.lm2#L3211):**

```lm2
video\pl_mpeg\plm_audio_create_with_buffer(input_buffer input_destroy_when_done)
```

<details>
<summary>Details from the library documentation</summary>

Create an audio decoder with a plm_buffer as source.

</details>

**Implementation in header:** [pl_mpeg.h:3893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3893) · [LMX adapter: video.lm2:3201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3201)

Source: [pl_mpeg.h:755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-755) · [LMX adapter: video.lm2:3201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3201) · [pl_mpeg.h:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-762) · [LMX adapter: video.lm2:3201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3201)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:762 (pl_mpeg: plm_audio_create_with_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-762) · [LMX adapter: video.lm2:3201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3201)


<a id="method-capi_95a5e52f740a3bf3"></a>
## `plm_audio_decode`

Decode and return one "frame" of audio and advance the internal time by (PLM_AUDIO_SAMPLES_PER_FRAME/samplerate) seconds. The returned samples_t is valid until the next call of plm_audio_decode() or until the audio decoder is destroyed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_audio_t` | MPEG audio decoder state. † |

**LMX result type:** `@plm_samples_t`.

```c
plm_samples_t * plm_audio_decode ( plm_audio_t * self )
```

**Native result:** `plm_samples_t *`.

**Call shape [`plm_audio_decode`](../video.lm2#L3794):**

```lm2
video\pl_mpeg\plm_audio_decode(input_self)
```

**Implementation in header:** [pl_mpeg.h:3954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3954) · [LMX adapter: video.lm2:3786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3786)

Source: [pl_mpeg.h:803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-803) · [LMX adapter: video.lm2:3786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3786) · [pl_mpeg.h:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-808) · [LMX adapter: video.lm2:3786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3786)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:808 (pl_mpeg: plm_audio_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-808) · [LMX adapter: video.lm2:3786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3786)


<a id="method-capi_053deaeba3faa106"></a>
## `plm_audio_destroy`

Destroy an audio decoder and free all data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_audio_t` | MPEG audio decoder state. † |

```c
void plm_audio_destroy ( plm_audio_t * self )
```

**Native result:** `void`.

**Call shape [`plm_audio_destroy`](../video.lm2#L3803):**

```lm2
video\pl_mpeg\plm_audio_destroy(input_self)
```

**Implementation in header:** [pl_mpeg.h:3911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3911) · [LMX adapter: video.lm2:3798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3798)

Source: [pl_mpeg.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-765) · [LMX adapter: video.lm2:3798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3798) · [pl_mpeg.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-767) · [LMX adapter: video.lm2:3798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3798)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:767 (pl_mpeg: plm_audio_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-767) · [LMX adapter: video.lm2:3798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3798)


<a id="method-capi_11ef164780a01045"></a>
## `plm_audio_get_samplerate`

Get the samplerate in samples per second.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_audio_t` | MPEG audio decoder state. † |

**LMX result type:** `int`.

```c
int plm_audio_get_samplerate ( plm_audio_t * self )
```

**Native result:** `int`.

**Call shape [`plm_audio_get_samplerate`](../video.lm2#L3770):**

```lm2
video\pl_mpeg\plm_audio_get_samplerate(input_self)
```

**Implementation in header:** [pl_mpeg.h:3927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3927) · [LMX adapter: video.lm2:3764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3764)

Source: [pl_mpeg.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-776) · [LMX adapter: video.lm2:3764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3764) · [pl_mpeg.h:778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-778) · [LMX adapter: video.lm2:3764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3764)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:778 (pl_mpeg: plm_audio_get_samplerate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-778) · [LMX adapter: video.lm2:3764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3764)


<a id="method-capi_cb99f7a37620782f"></a>
## `plm_audio_get_time`

Get the current internal time in seconds.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_audio_t` | MPEG audio decoder state. † |

**LMX result type:** `double`.

```c
double plm_audio_get_time ( plm_audio_t * self )
```

**Native result:** `double`.

**Call shape [`plm_audio_get_time`](../video.lm2#L3760):**

```lm2
video\pl_mpeg\plm_audio_get_time(input_self)
```

**Implementation in header:** [pl_mpeg.h:3933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3933) · [LMX adapter: video.lm2:3754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3754)

Source: [pl_mpeg.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-781) · [LMX adapter: video.lm2:3754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3754) · [pl_mpeg.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-783) · [LMX adapter: video.lm2:3754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3754)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:783 (pl_mpeg: plm_audio_get_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-783) · [LMX adapter: video.lm2:3754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3754)


<a id="method-capi_a3e0510b7b0e4cde"></a>
## `plm_audio_has_ended`

Get whether the file has ended. This will be cleared on rewind.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_audio_t` | MPEG audio decoder state. † |

**LMX result type:** `int`.

```c
int plm_audio_has_ended ( plm_audio_t * self )
```

**Native result:** `int`.

**Call shape [`plm_audio_has_ended`](../video.lm2#L3776):**

```lm2
video\pl_mpeg\plm_audio_has_ended(input_self)
```

**Implementation in header:** [pl_mpeg.h:3950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3950) · [LMX adapter: video.lm2:3764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3764)

Source: [pl_mpeg.h:798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-798) · [LMX adapter: video.lm2:3764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3764) · [pl_mpeg.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-800) · [LMX adapter: video.lm2:3764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3764)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:800 (pl_mpeg: plm_audio_has_ended)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-800) · [LMX adapter: video.lm2:3764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3764)


<a id="method-capi_a3277ed03bad6044"></a>
## `plm_audio_has_header`

Get whether a frame header was found and we can accurately report on samplerate.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_audio_t` | MPEG audio decoder state. † |

**LMX result type:** `int`.

```c
int plm_audio_has_header ( plm_audio_t * self )
```

**Native result:** `int`.

**Call shape [`plm_audio_has_header`](../video.lm2#L3782):**

```lm2
video\pl_mpeg\plm_audio_has_header(input_self)
```

**Implementation in header:** [pl_mpeg.h:3918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3918) · [LMX adapter: video.lm2:3764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3764)

Source: [pl_mpeg.h:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-770) · [LMX adapter: video.lm2:3764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3764) · [pl_mpeg.h:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-773) · [LMX adapter: video.lm2:3764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3764)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:773 (pl_mpeg: plm_audio_has_header)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-773) · [LMX adapter: video.lm2:3764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3764)


<a id="method-capi_10533d82417182c9"></a>
## `plm_audio_rewind`

Rewind the internal buffer. See plm_buffer_rewind().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_audio_t` | MPEG audio decoder state. † |

```c
void plm_audio_rewind ( plm_audio_t * self )
```

**Native result:** `void`.

**Call shape [`plm_audio_rewind`](../video.lm2#L3809):**

```lm2
video\pl_mpeg\plm_audio_rewind(input_self)
```

**Implementation in header:** [pl_mpeg.h:3943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3943) · [LMX adapter: video.lm2:3798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3798)

Source: [pl_mpeg.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-793) · [LMX adapter: video.lm2:3798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3798) · [pl_mpeg.h:795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-795) · [LMX adapter: video.lm2:3798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3798)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:795 (pl_mpeg: plm_audio_rewind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-795) · [LMX adapter: video.lm2:3798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3798)


<a id="method-capi_0fa71fd8d5709c4d"></a>
## `plm_audio_set_time`

Set the current internal time in seconds. This is only useful when you manipulate the underlying video buffer and want to enforce a correct timestamps.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_audio_t` | MPEG audio decoder state. † |
| `time` | `double` | New internal decoder timestamp in seconds. † |

```c
void plm_audio_set_time ( plm_audio_t * self , double time )
```

**Native result:** `void`.

**Call shape [`plm_audio_set_time`](../video.lm2#L3196):**

```lm2
video\pl_mpeg\plm_audio_set_time(input_self input_time)
```

**Implementation in header:** [pl_mpeg.h:3937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3937) · [LMX adapter: video.lm2:3188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3188)

Source: [pl_mpeg.h:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-786) · [LMX adapter: video.lm2:3188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3188) · [pl_mpeg.h:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-790) · [LMX adapter: video.lm2:3188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3188)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:790 (pl_mpeg: plm_audio_set_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-790) · [LMX adapter: video.lm2:3188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3188)


<a id="method-capi_a447e25b0efec4e4"></a>
## `plm_buffer_create_for_appending`

Create an empty buffer with an initial capacity. The buffer will grow as needed. Decoded data will *not* be discarded. This can be used when loading a file over the network, without needing to throttle the download. It also allows for seeking in the already loaded data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `initial_capacity` | `size_t` | Initial buffer capacity in bytes before any automatic growth. † |

**LMX result type:** `@plm_buffer_t`.

```c
plm_buffer_t * plm_buffer_create_for_appending ( size_t initial_capacity )
```

**Native result:** `plm_buffer_t *`.

**Call shape [`plm_buffer_create_for_appending`](../video.lm2#L4165):**

```lm2
video\pl_mpeg\plm_buffer_create_for_appending(input_initial_capacity)
```

**Implementation in header:** [pl_mpeg.h:1506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1506) · [LMX adapter: video.lm2:4157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4157)

Source: [pl_mpeg.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-522) · [LMX adapter: video.lm2:4157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4157) · [pl_mpeg.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-527) · [LMX adapter: video.lm2:4157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4157)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:527 (pl_mpeg: plm_buffer_create_for_appending)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-527) · [LMX adapter: video.lm2:4157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4157)


<a id="method-capi_1976bae8d7aa807b"></a>
## `plm_buffer_create_with_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `load_callback` | `plm_buffer_load_callback` | Callback that supplies more encoded bytes when the input buffer needs them. † |
| `seek_callback` | `plm_buffer_seek_callback` | Callback that moves the custom input source to a requested byte position. † |
| `tell_callback` | `plm_buffer_tell_callback` | Callback that reports the custom input source's current byte position. † |
| `length` | `size_t` | Total length in bytes of the custom input source. † |
| `user` | `@` | Application context passed unchanged to the installed callback. † |

**LMX result type:** `@plm_buffer_t`.

```c
plm_buffer_t * plm_buffer_create_with_callbacks ( plm_buffer_load_callback load_callback , plm_buffer_seek_callback seek_callback , plm_buffer_tell_callback tell_callback , size_t length , void * user )
```

**Native result:** `plm_buffer_t *`.

**Call shape [`plm_buffer_create_with_callbacks`](../video.lm2#L3156):**

```lm2
video\pl_mpeg\plm_buffer_create_with_callbacks(input_load_callback input_seek_callback input_tell_callback input_length input_user)
```

**Implementation in header:** [pl_mpeg.h:1465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1465) · [LMX adapter: video.lm2:3140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3140)

Source: [pl_mpeg.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-499) · [LMX adapter: video.lm2:3140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3140)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:499 (pl_mpeg: plm_buffer_create_with_callbacks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-499) · [LMX adapter: video.lm2:3140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3140)


<a id="method-capi_dd657ffc66c42088"></a>
## `plm_buffer_create_with_capacity`

Create an empty buffer with an initial capacity. The buffer will grow as needed. Data that has already been read, will be discarded.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `capacity` | `size_t` | Initial buffer capacity in bytes before any automatic growth. † |

**LMX result type:** `@plm_buffer_t`.

```c
plm_buffer_t * plm_buffer_create_with_capacity ( size_t capacity )
```

**Native result:** `plm_buffer_t *`.

**Call shape [`plm_buffer_create_with_capacity`](../video.lm2#L4153):**

```lm2
video\pl_mpeg\plm_buffer_create_with_capacity(input_capacity)
```

**Implementation in header:** [pl_mpeg.h:1495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1495) · [LMX adapter: video.lm2:4146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4146)

Source: [pl_mpeg.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-516) · [LMX adapter: video.lm2:4146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4146) · [pl_mpeg.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-519) · [LMX adapter: video.lm2:4146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4146)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:519 (pl_mpeg: plm_buffer_create_with_capacity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-519) · [LMX adapter: video.lm2:4146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4146)


<a id="method-capi_b246fecd1b92d4d0"></a>
## `plm_buffer_create_with_file`

Create a buffer instance with a file handle. Pass TRUE to close_when_done to let plmpeg call fclose() on the handle when plm_destroy() is called.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fh` | `@FILE` | C file stream used by the operation. † |
| `close_when_done` | `int` | Nonzero requests closing the supplied file handle when the owning object is destroyed. † |

**LMX result type:** `@plm_buffer_t`.

```c
plm_buffer_t * plm_buffer_create_with_file ( FILE * fh , int close_when_done )
```

**Native result:** `plm_buffer_t *`.

**Call shape [`plm_buffer_create_with_file`](../video.lm2#L3170):**

```lm2
video\pl_mpeg\plm_buffer_create_with_file(input_fh input_close_when_done)
```

**Implementation in header:** [pl_mpeg.h:1446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1446) · [LMX adapter: video.lm2:3161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3161)

Source: [pl_mpeg.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-486) · [LMX adapter: video.lm2:3161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3161) · [pl_mpeg.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-489) · [LMX adapter: video.lm2:3161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3161)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:489 (pl_mpeg: plm_buffer_create_with_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-489) · [LMX adapter: video.lm2:3161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3161)


<a id="method-capi_ad3db3ce5a92323d"></a>
## `plm_buffer_create_with_filename`

Create a buffer instance with a filename. Returns NULL if the file could not be opened.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@plm_buffer_t`.

```c
plm_buffer_t * plm_buffer_create_with_filename ( const char * filename )
```

**Native result:** `plm_buffer_t *`.

**Call shape [`plm_buffer_create_with_filename`](../video.lm2#L3125):**

```lm2
video\pl_mpeg\plm_buffer_create_with_filename(input_filename)
```

**Implementation in header:** [pl_mpeg.h:1438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1438) · [LMX adapter: video.lm2:3119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3119)

Source: [pl_mpeg.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-480) · [LMX adapter: video.lm2:3119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3119) · [pl_mpeg.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-483) · [LMX adapter: video.lm2:3119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3119)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:483 (pl_mpeg: plm_buffer_create_with_filename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-483) · [LMX adapter: video.lm2:3119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3119)


<a id="method-capi_d6c4353762a6f289"></a>
## `plm_buffer_create_with_memory`

Create a buffer instance with a pointer to memory as source. This assumes the whole file is in memory. The bytes are not copied. Pass 1 to free_when_done to let plmpeg call free() on the pointer when plm_destroy() is called.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bytes` | `@uint8_t` | Memory containing the encoded MPEG stream, retained without copying. † |
| `length` | `size_t` | Length of the encoded input stream in bytes. † |
| `free_when_done` | `int` | Nonzero requests freeing the supplied, uncopied memory when the owning object is destroyed. † |

**LMX result type:** `@plm_buffer_t`.

```c
plm_buffer_t * plm_buffer_create_with_memory ( uint8_t * bytes , size_t length , int free_when_done )
```

**Native result:** `plm_buffer_t *`.

**Call shape [`plm_buffer_create_with_memory`](../video.lm2#L3579):**

```lm2
video\pl_mpeg\plm_buffer_create_with_memory(input_bytes input_length input_free_when_done)
```

**Implementation in header:** [pl_mpeg.h:1482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1482) · [LMX adapter: video.lm2:3567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3567)

Source: [pl_mpeg.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-508) · [LMX adapter: video.lm2:3567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3567) · [pl_mpeg.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-513) · [LMX adapter: video.lm2:3567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3567)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:513 (pl_mpeg: plm_buffer_create_with_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-513) · [LMX adapter: video.lm2:3567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3567)


<a id="method-capi_50787de5dbd19a09"></a>
## `plm_buffer_destroy`

Destroy a buffer instance and free all data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_buffer_t` | Input byte buffer for the MPEG decoder or demultiplexer. † |

```c
void plm_buffer_destroy ( plm_buffer_t * self )
```

**Native result:** `void`.

**Call shape [`plm_buffer_destroy`](../video.lm2#L3846):**

```lm2
video\pl_mpeg\plm_buffer_destroy(input_self)
```

**Implementation in header:** [pl_mpeg.h:1513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1513) · [LMX adapter: video.lm2:3841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3841)

Source: [pl_mpeg.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-530) · [LMX adapter: video.lm2:3841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3841) · [pl_mpeg.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-532) · [LMX adapter: video.lm2:3841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3841)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:532 (pl_mpeg: plm_buffer_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-532) · [LMX adapter: video.lm2:3841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3841)


<a id="method-capi_c159a44fbad96ea6"></a>
## `plm_buffer_get_remaining`

Get the number of remaining (yet unread) bytes in the buffer. This can be useful to throttle writing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_buffer_t` | Input byte buffer for the MPEG decoder or demultiplexer. † |

**LMX result type:** `size_t`.

```c
size_t plm_buffer_get_remaining ( plm_buffer_t * self )
```

**Native result:** `size_t`.

**Call shape [`plm_buffer_get_remaining`](../video.lm2#L3830):**

```lm2
video\pl_mpeg\plm_buffer_get_remaining(input_self)
```

**Implementation in header:** [pl_mpeg.h:1531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1531) · [LMX adapter: video.lm2:3824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3824)

Source: [pl_mpeg.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-569) · [LMX adapter: video.lm2:3824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3824) · [pl_mpeg.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-572) · [LMX adapter: video.lm2:3824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3824)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:572 (pl_mpeg: plm_buffer_get_remaining)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-572) · [LMX adapter: video.lm2:3824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3824)


<a id="method-capi_01d9d42dce989a2a"></a>
## `plm_buffer_get_size`

Get the total size. For files, this returns the file size. For all other types it returns the number of bytes currently in the buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_buffer_t` | Input byte buffer for the MPEG decoder or demultiplexer. † |

**LMX result type:** `size_t`.

```c
size_t plm_buffer_get_size ( plm_buffer_t * self )
```

**Native result:** `size_t`.

**Call shape [`plm_buffer_get_size`](../video.lm2#L3837):**

```lm2
video\pl_mpeg\plm_buffer_get_size(input_self)
```

**Implementation in header:** [pl_mpeg.h:1525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1525) · [LMX adapter: video.lm2:3824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3824)

Source: [pl_mpeg.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-563) · [LMX adapter: video.lm2:3824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3824) · [pl_mpeg.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-566) · [LMX adapter: video.lm2:3824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3824)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:566 (pl_mpeg: plm_buffer_get_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-566) · [LMX adapter: video.lm2:3824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3824)


<a id="method-capi_bdce68cb95f8b864"></a>
## `plm_buffer_has_ended`

Get whether the read position of the buffer is at the end and no more data is expected.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_buffer_t` | Input byte buffer for the MPEG decoder or demultiplexer. † |

**LMX result type:** `int`.

```c
int plm_buffer_has_ended ( plm_buffer_t * self )
```

**Native result:** `int`.

**Call shape [`plm_buffer_has_ended`](../video.lm2#L3820):**

```lm2
video\pl_mpeg\plm_buffer_has_ended(input_self)
```

**Implementation in header:** [pl_mpeg.h:1652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1652) · [LMX adapter: video.lm2:3814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3814)

Source: [pl_mpeg.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-575) · [LMX adapter: video.lm2:3814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3814) · [pl_mpeg.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-578) · [LMX adapter: video.lm2:3814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3814)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:578 (pl_mpeg: plm_buffer_has_ended)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-578) · [LMX adapter: video.lm2:3814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3814)


<a id="method-capi_7979f7ce9b96548a"></a>
## `plm_buffer_rewind`

Rewind the buffer back to the beginning. When loading from a file handle, this also seeks to the beginning of the file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_buffer_t` | Input byte buffer for the MPEG decoder or demultiplexer. † |

```c
void plm_buffer_rewind ( plm_buffer_t * self )
```

**Native result:** `void`.

**Call shape [`plm_buffer_rewind`](../video.lm2#L3853):**

```lm2
video\pl_mpeg\plm_buffer_rewind(input_self)
```

**Implementation in header:** [pl_mpeg.h:1577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1577) · [LMX adapter: video.lm2:3841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3841)

Source: [pl_mpeg.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-557) · [LMX adapter: video.lm2:3841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3841) · [pl_mpeg.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-560) · [LMX adapter: video.lm2:3841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3841)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:560 (pl_mpeg: plm_buffer_rewind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-560) · [LMX adapter: video.lm2:3841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3841)


<a id="method-capi_f09a8dfede7ffa01"></a>
## `plm_buffer_set_load_callback`

Set a callback that is called whenever the buffer needs more data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_buffer_t` | Input byte buffer for the MPEG decoder or demultiplexer. † |
| `fp` | `plm_buffer_load_callback` | Callback invoked when more encoded input bytes are required. † |
| `user` | `@` | Application context passed unchanged to the installed callback. † |

```c
void plm_buffer_set_load_callback ( plm_buffer_t * self , plm_buffer_load_callback fp , void * user )
```

**Native result:** `void`.

**Call shape [`plm_buffer_set_load_callback`](../video.lm2#L3267):**

```lm2
video\pl_mpeg\plm_buffer_set_load_callback(input_self input_fp input_user)
```

**Implementation in header:** [pl_mpeg.h:1572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1572) · [LMX adapter: video.lm2:3258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3258)

Source: [pl_mpeg.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-552) · [LMX adapter: video.lm2:3258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3258) · [pl_mpeg.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-554) · [LMX adapter: video.lm2:3258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3258)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:554 (pl_mpeg: plm_buffer_set_load_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-554) · [LMX adapter: video.lm2:3258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3258)


<a id="method-capi_2c9400114d09370b"></a>
## `plm_buffer_signal_end`

Mark the current byte length as the end of this buffer and signal that no more data is expected to be written to it. This function should be called just after the last plm_buffer_write(). For _with_capacity buffers, this is cleared on a plm_buffer_rewind().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_buffer_t` | Input byte buffer for the MPEG decoder or demultiplexer. † |

```c
void plm_buffer_signal_end ( plm_buffer_t * self )
```

**Native result:** `void`.

**Call shape [`plm_buffer_signal_end`](../video.lm2#L3861):**

```lm2
video\pl_mpeg\plm_buffer_signal_end(input_self)
```

**Implementation in header:** [pl_mpeg.h:1568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1568) · [LMX adapter: video.lm2:3841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3841)

Source: [pl_mpeg.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-544) · [LMX adapter: video.lm2:3841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3841) · [pl_mpeg.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-549) · [LMX adapter: video.lm2:3841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3841)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:549 (pl_mpeg: plm_buffer_signal_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-549) · [LMX adapter: video.lm2:3841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3841)


<a id="method-capi_a488ad56c0c1531f"></a>
## `plm_buffer_write`

Copy data into the buffer. If the data to be written is larger than the available space, the buffer will realloc() with a larger capacity. Returns the number of bytes written. This will always be the same as the passed in length, except when the buffer was created _with_memory() for which _write() is forbidden.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_buffer_t` | Input byte buffer for the MPEG decoder or demultiplexer. † |
| `bytes` | `@uint8_t` | Encoded stream bytes to copy into the input buffer. † |
| `length` | `size_t` | Number of encoded bytes to append to the input buffer. † |

**LMX result type:** `size_t`.

```c
size_t plm_buffer_write ( plm_buffer_t * self , uint8_t * bytes , size_t length )
```

**Native result:** `size_t`.

**Call shape [`plm_buffer_write`](../video.lm2#L3284):**

```lm2
video\pl_mpeg\plm_buffer_write(input_self input_bytes input_length)
```

**Implementation in header:** [pl_mpeg.h:1535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1535) · [LMX adapter: video.lm2:3272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3272)

Source: [pl_mpeg.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-535) · [LMX adapter: video.lm2:3272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3272) · [pl_mpeg.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-541) · [LMX adapter: video.lm2:3272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3272)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:541 (pl_mpeg: plm_buffer_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-541) · [LMX adapter: video.lm2:3272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3272)


<a id="method-capi_2c17d8d8fba73a68"></a>
## `plm_create_with_buffer`

Create a plmpeg instance with a plm_buffer as source. Pass TRUE to destroy_when_done to let plmpeg call plm_buffer_destroy() on the buffer when plm_destroy() is called.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@plm_buffer_t` | Input byte buffer for the MPEG decoder or demultiplexer. † |
| `destroy_when_done` | `int` | Nonzero transfers responsibility for destroying the supplied input buffer to the created decoder or demuxer. † |

**LMX result type:** `@plm_t`.

```c
plm_t * plm_create_with_buffer ( plm_buffer_t * buffer , int destroy_when_done )
```

**Native result:** `plm_t *`.

**Call shape [`plm_create_with_buffer`](../video.lm2#L3239):**

```lm2
video\pl_mpeg\plm_create_with_buffer(input_buffer input_destroy_when_done)
```

**Implementation in header:** [pl_mpeg.h:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-907) · [LMX adapter: video.lm2:3229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3229)

Source: [pl_mpeg.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-287) · [LMX adapter: video.lm2:3229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3229) · [pl_mpeg.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-291) · [LMX adapter: video.lm2:3229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3229)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:291 (pl_mpeg: plm_create_with_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-291) · [LMX adapter: video.lm2:3229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3229)


<a id="method-capi_4040ce82df5de804"></a>
## `plm_create_with_file`

Create a plmpeg instance with a file handle. Pass TRUE to close_when_done to let plmpeg call fclose() on the handle when plm_destroy() is called.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fh` | `@FILE` | C file stream used by the operation. † |
| `close_when_done` | `int` | Nonzero requests closing the supplied file handle when the owning object is destroyed. † |

**LMX result type:** `@plm_t`.

```c
plm_t * plm_create_with_file ( FILE * fh , int close_when_done )
```

**Native result:** `plm_t *`.

**Call shape [`plm_create_with_file`](../video.lm2#L3183):**

```lm2
video\pl_mpeg\plm_create_with_file(input_fh input_close_when_done)
```

**Implementation in header:** [pl_mpeg.h:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-895) · [LMX adapter: video.lm2:3174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3174)

Source: [pl_mpeg.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-271) · [LMX adapter: video.lm2:3174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3174) · [pl_mpeg.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-274) · [LMX adapter: video.lm2:3174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3174)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:274 (pl_mpeg: plm_create_with_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-274) · [LMX adapter: video.lm2:3174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3174)


<a id="method-capi_182ac8f25fea5e32"></a>
## `plm_create_with_filename`

Create a plmpeg instance with a filename. Returns NULL if the file could not be opened.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@plm_t`.

```c
plm_t * plm_create_with_filename ( const char * filename )
```

**Native result:** `plm_t *`.

**Call shape [`plm_create_with_filename`](../video.lm2#L3135):**

```lm2
video\pl_mpeg\plm_create_with_filename(input_filename)
```

**Implementation in header:** [pl_mpeg.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-887) · [LMX adapter: video.lm2:3129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3129)

Source: [pl_mpeg.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-265) · [LMX adapter: video.lm2:3129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3129) · [pl_mpeg.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-268) · [LMX adapter: video.lm2:3129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3129)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:268 (pl_mpeg: plm_create_with_filename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-268) · [LMX adapter: video.lm2:3129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3129)


<a id="method-capi_f42e08836ef9cf52"></a>
## `plm_create_with_memory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bytes` | `@uint8_t` | Memory containing the encoded MPEG stream, retained without copying. † |
| `length` | `size_t` | Length of the encoded input stream in bytes. † |
| `free_when_done` | `int` | Nonzero requests freeing the supplied, uncopied memory when the owning object is destroyed. † |

**LMX result type:** `@plm_t`.

```c
plm_t * plm_create_with_memory ( uint8_t * bytes , size_t length , int free_when_done )
```

**Native result:** `plm_t *`.

**Call shape [`plm_create_with_memory`](../video.lm2#L3593):**

```lm2
video\pl_mpeg\plm_create_with_memory(input_bytes input_length input_free_when_done)
```

**Implementation in header:** [pl_mpeg.h:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-902) · [LMX adapter: video.lm2:3583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3583)

Source: [pl_mpeg.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-284) · [LMX adapter: video.lm2:3583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3583)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:284 (pl_mpeg: plm_create_with_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-284) · [LMX adapter: video.lm2:3583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3583)


<a id="method-capi_aa7d79717a64849e"></a>
## `plm_decode`

Advance the internal timer by seconds and decode video/audio up to this time. This will call the video_decode_callback and audio_decode_callback any number of times. A frame-skip is not implemented, i.e. everything up to current time will be decoded.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |
| `seconds` | `double` | Playback-time increment in seconds through which audio and video are decoded. † |

```c
void plm_decode ( plm_t * self , double seconds )
```

**Native result:** `void`.

**Call shape [`plm_decode`](../video.lm2#L3419):**

```lm2
video\pl_mpeg\plm_decode(input_self input_seconds)
```

**Implementation in header:** [pl_mpeg.h:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1132) · [LMX adapter: video.lm2:3410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3410)

Source: [pl_mpeg.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-417) · [LMX adapter: video.lm2:3410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3410) · [pl_mpeg.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-422) · [LMX adapter: video.lm2:3410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3410)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:422 (pl_mpeg: plm_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-422) · [LMX adapter: video.lm2:3410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3410)


<a id="method-capi_1c6c3518f9407bc7"></a>
## `plm_decode_audio`

Decode and return one audio frame. Returns NULL if no frame could be decoded (either because the source ended or data is corrupt). If you only want to decode audio, you should disable video via plm_set_video_enabled(). The returned plm_samples_t is valid until the next call to plm_decode_audio() or until plm_destroy() is called.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |

**LMX result type:** `@plm_samples_t`.

```c
plm_samples_t * plm_decode_audio ( plm_t * self )
```

**Native result:** `plm_samples_t *`.

**Call shape [`plm_decode_audio`](../video.lm2#L4051):**

```lm2
video\pl_mpeg\plm_decode_audio(input_self)
```

**Implementation in header:** [pl_mpeg.h:1210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1210) · [LMX adapter: video.lm2:4043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4043)

Source: [pl_mpeg.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-434) · [LMX adapter: video.lm2:4043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4043) · [pl_mpeg.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-440) · [LMX adapter: video.lm2:4043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4043)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:440 (pl_mpeg: plm_decode_audio)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-440) · [LMX adapter: video.lm2:4043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4043)


<a id="method-capi_f4c6954f369e424b"></a>
## `plm_decode_video`

Decode and return one video frame. Returns NULL if no frame could be decoded (either because the source ended or data is corrupt). If you only want to decode video, you should disable audio via plm_set_audio_enabled(). The returned plm_frame_t is valid until the next call to plm_decode_video() or until plm_destroy() is called.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |

**LMX result type:** `@plm_frame_t`.

```c
plm_frame_t * plm_decode_video ( plm_t * self )
```

**Native result:** `plm_frame_t *`.

**Call shape [`plm_decode_video`](../video.lm2#L4039):**

```lm2
video\pl_mpeg\plm_decode_video(input_self)
```

**Implementation in header:** [pl_mpeg.h:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1191) · [LMX adapter: video.lm2:4031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4031)

Source: [pl_mpeg.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-425) · [LMX adapter: video.lm2:4031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4031) · [pl_mpeg.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-431) · [LMX adapter: video.lm2:4031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4031)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:431 (pl_mpeg: plm_decode_video)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-431) · [LMX adapter: video.lm2:4031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4031)


<a id="method-capi_f5a8a67966f42592"></a>
## `plm_demux_create`

Create a demuxer with a plm_buffer as source. This will also attempt to read the pack and system headers from the buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@plm_buffer_t` | Input byte buffer for the MPEG decoder or demultiplexer. † |
| `destroy_when_done` | `int` | Nonzero transfers responsibility for destroying the supplied input buffer to the created decoder or demuxer. † |

**LMX result type:** `@plm_demux_t`.

```c
plm_demux_t * plm_demux_create ( plm_buffer_t * buffer , int destroy_when_done )
```

**Native result:** `plm_demux_t *`.

**Call shape [`plm_demux_create`](../video.lm2#L3225):**

```lm2
video\pl_mpeg\plm_demux_create(input_buffer input_destroy_when_done)
```

**Implementation in header:** [pl_mpeg.h:1817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1817) · [LMX adapter: video.lm2:3215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3215)

Source: [pl_mpeg.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-597) · [LMX adapter: video.lm2:3215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3215) · [pl_mpeg.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-600) · [LMX adapter: video.lm2:3215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3215)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:600 (pl_mpeg: plm_demux_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-600) · [LMX adapter: video.lm2:3215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3215)


<a id="method-capi_220995e7c0276685"></a>
## `plm_demux_decode`

Decode and return the next packet. The returned packet_t is valid until the next call to plm_demux_decode() or until the demuxer is destroyed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_demux_t` | MPEG program-stream demuxer holding its input buffer, parsed headers and current packet position. † |

**LMX result type:** `@plm_packet_t`.

```c
plm_packet_t * plm_demux_decode ( plm_demux_t * self )
```

**Native result:** `plm_packet_t *`.

**Call shape [`plm_demux_decode`](../video.lm2#L3909):**

```lm2
video\pl_mpeg\plm_demux_decode(input_self)
```

**Implementation in header:** [pl_mpeg.h:2175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2175) · [LMX adapter: video.lm2:3901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3901)

Source: [pl_mpeg.h:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-664) · [LMX adapter: video.lm2:3901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3901) · [pl_mpeg.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-667) · [LMX adapter: video.lm2:3901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3901)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:667 (pl_mpeg: plm_demux_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-667) · [LMX adapter: video.lm2:3901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3901)


<a id="method-capi_d008ad1c504102dc"></a>
## `plm_demux_destroy`

Destroy a demuxer and free all data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_demux_t` | MPEG program-stream demuxer holding its input buffer, parsed headers and current packet position. † |

```c
void plm_demux_destroy ( plm_demux_t * self )
```

**Native result:** `void`.

**Call shape [`plm_demux_destroy`](../video.lm2#L3919):**

```lm2
video\pl_mpeg\plm_demux_destroy(input_self)
```

**Implementation in header:** [pl_mpeg.h:1832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1832) · [LMX adapter: video.lm2:3913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3913)

Source: [pl_mpeg.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-603) · [LMX adapter: video.lm2:3913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3913) · [pl_mpeg.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-605) · [LMX adapter: video.lm2:3913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3913)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:605 (pl_mpeg: plm_demux_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-605) · [LMX adapter: video.lm2:3913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3913)


<a id="method-capi_31e779aa19ca91b9"></a>
## `plm_demux_get_duration`

Get the duration for the specified packet type - i.e. the span between the the first PTS and the last PTS in the data source. This only makes sense when the underlying data source is a file or fixed memory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_demux_t` | MPEG program-stream demuxer holding its input buffer, parsed headers and current packet position. † |
| `type` | `int` | MPEG packet stream identifier selecting the desired audio or video stream. † |

**LMX result type:** `double`.

```c
double plm_demux_get_duration ( plm_demux_t * self , int type )
```

**Native result:** `double`.

**Call shape [`plm_demux_get_duration`](../video.lm2#L3320):**

```lm2
video\pl_mpeg\plm_demux_get_duration(input_self input_type)
```

**Implementation in header:** [pl_mpeg.h:1987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1987) · [LMX adapter: video.lm2:3310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3310)

Source: [pl_mpeg.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-657) · [LMX adapter: video.lm2:3310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3310) · [pl_mpeg.h:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-661) · [LMX adapter: video.lm2:3310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3310)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:661 (pl_mpeg: plm_demux_get_duration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-661) · [LMX adapter: video.lm2:3310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3310)


<a id="method-capi_7c60ca4ad735e4e9"></a>
## `plm_demux_get_num_audio_streams`

Returns the number of audio streams found in the system header. This will attempt to read the system header if non is present yet.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_demux_t` | MPEG program-stream demuxer holding its input buffer, parsed headers and current packet position. † |

**LMX result type:** `int`.

```c
int plm_demux_get_num_audio_streams ( plm_demux_t * self )
```

**Native result:** `int`.

**Call shape [`plm_demux_get_num_audio_streams`](../video.lm2#L3874):**

```lm2
video\pl_mpeg\plm_demux_get_num_audio_streams(input_self)
```

**Implementation in header:** [pl_mpeg.h:1938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1938) · [LMX adapter: video.lm2:3866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3866)

Source: [pl_mpeg.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-626) · [LMX adapter: video.lm2:3866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3866) · [pl_mpeg.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-629) · [LMX adapter: video.lm2:3866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3866)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:629 (pl_mpeg: plm_demux_get_num_audio_streams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-629) · [LMX adapter: video.lm2:3866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3866)


<a id="method-capi_1a5a933363b88348"></a>
## `plm_demux_get_num_video_streams`

Returns the number of video streams found in the system header. This will attempt to read the system header if non is present yet.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_demux_t` | MPEG program-stream demuxer holding its input buffer, parsed headers and current packet position. † |

**LMX result type:** `int`.

```c
int plm_demux_get_num_video_streams ( plm_demux_t * self )
```

**Native result:** `int`.

**Call shape [`plm_demux_get_num_video_streams`](../video.lm2#L3882):**

```lm2
video\pl_mpeg\plm_demux_get_num_video_streams(input_self)
```

**Implementation in header:** [pl_mpeg.h:1932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1932) · [LMX adapter: video.lm2:3866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3866)

Source: [pl_mpeg.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-620) · [LMX adapter: video.lm2:3866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3866) · [pl_mpeg.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-623) · [LMX adapter: video.lm2:3866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3866)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:623 (pl_mpeg: plm_demux_get_num_video_streams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-623) · [LMX adapter: video.lm2:3866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3866)


<a id="method-capi_0daf4d70df4f7909"></a>
## `plm_demux_get_start_time`

Get the PTS of the first packet of this type. Returns PLM_PACKET_INVALID_TS if not packet of this packet type can be found.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_demux_t` | MPEG program-stream demuxer holding its input buffer, parsed headers and current packet position. † |
| `type` | `int` | MPEG packet stream identifier selecting the desired audio or video stream. † |

**LMX result type:** `double`.

```c
double plm_demux_get_start_time ( plm_demux_t * self , int type )
```

**Native result:** `double`.

**Call shape [`plm_demux_get_start_time`](../video.lm2#L3329):**

```lm2
video\pl_mpeg\plm_demux_get_start_time(input_self input_type)
```

**Implementation in header:** [pl_mpeg.h:1962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1962) · [LMX adapter: video.lm2:3310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3310)

Source: [pl_mpeg.h:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-651) · [LMX adapter: video.lm2:3310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3310) · [pl_mpeg.h:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-654) · [LMX adapter: video.lm2:3310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3310)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:654 (pl_mpeg: plm_demux_get_start_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-654) · [LMX adapter: video.lm2:3310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3310)


<a id="method-capi_9c16ce7d8175f533"></a>
## `plm_demux_has_ended`

Get whether the file has ended. This will be cleared on seeking or rewind.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_demux_t` | MPEG program-stream demuxer holding its input buffer, parsed headers and current packet position. † |

**LMX result type:** `int`.

```c
int plm_demux_has_ended ( plm_demux_t * self )
```

**Native result:** `int`.

**Call shape [`plm_demux_has_ended`](../video.lm2#L3889):**

```lm2
video\pl_mpeg\plm_demux_has_ended(input_self)
```

**Implementation in header:** [pl_mpeg.h:1951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1951) · [LMX adapter: video.lm2:3866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3866)

Source: [pl_mpeg.h:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-637) · [LMX adapter: video.lm2:3866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3866) · [pl_mpeg.h:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-639) · [LMX adapter: video.lm2:3866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3866)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:639 (pl_mpeg: plm_demux_has_ended)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-639) · [LMX adapter: video.lm2:3866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3866)


<a id="method-capi_0532dca61ee4c304"></a>
## `plm_demux_has_headers`

Returns TRUE/FALSE whether pack and system headers have been found. This will attempt to read the headers if non are present yet.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_demux_t` | MPEG program-stream demuxer holding its input buffer, parsed headers and current packet position. † |

**LMX result type:** `int`.

```c
int plm_demux_has_headers ( plm_demux_t * self )
```

**Native result:** `int`.

**Call shape [`plm_demux_has_headers`](../video.lm2#L3897):**

```lm2
video\pl_mpeg\plm_demux_has_headers(input_self)
```

**Implementation in header:** [pl_mpeg.h:1839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1839) · [LMX adapter: video.lm2:3866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3866)

Source: [pl_mpeg.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-608) · [LMX adapter: video.lm2:3866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3866) · [pl_mpeg.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-611) · [LMX adapter: video.lm2:3866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3866)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:611 (pl_mpeg: plm_demux_has_headers)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-611) · [LMX adapter: video.lm2:3866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3866)


<a id="method-capi_967b052762243906"></a>
## `plm_demux_probe`

Probe the file for the actual number of video/audio streams. See plm_probe() for the details.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_demux_t` | MPEG program-stream demuxer holding its input buffer, parsed headers and current packet position. † |
| `probesize` | `size_t` | Maximum number of encoded bytes to inspect while discovering audio and video streams. † |

**LMX result type:** `int`.

```c
int plm_demux_probe ( plm_demux_t * self , size_t probesize )
```

**Native result:** `int`.

**Call shape [`plm_demux_probe`](../video.lm2#L3343):**

```lm2
video\pl_mpeg\plm_demux_probe(input_self input_probesize)
```

**Implementation in header:** [pl_mpeg.h:1899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1899) · [LMX adapter: video.lm2:3334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3334)

Source: [pl_mpeg.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-614) · [LMX adapter: video.lm2:3334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3334) · [pl_mpeg.h:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-617) · [LMX adapter: video.lm2:3334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3334)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:617 (pl_mpeg: plm_demux_probe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-617) · [LMX adapter: video.lm2:3334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3334)


<a id="method-capi_0aa69290c982a0b9"></a>
## `plm_demux_rewind`

Rewind the internal buffer. See plm_buffer_rewind().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_demux_t` | MPEG program-stream demuxer holding its input buffer, parsed headers and current packet position. † |

```c
void plm_demux_rewind ( plm_demux_t * self )
```

**Native result:** `void`.

**Call shape [`plm_demux_rewind`](../video.lm2#L3926):**

```lm2
video\pl_mpeg\plm_demux_rewind(input_self)
```

**Implementation in header:** [pl_mpeg.h:1944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1944) · [LMX adapter: video.lm2:3913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3913)

Source: [pl_mpeg.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-632) · [LMX adapter: video.lm2:3913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3913) · [pl_mpeg.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-634) · [LMX adapter: video.lm2:3913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3913)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:634 (pl_mpeg: plm_demux_rewind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-634) · [LMX adapter: video.lm2:3913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3913)


<a id="method-capi_90e1f437cf511582"></a>
## `plm_demux_seek`

Seek to a packet of the specified type with a PTS just before specified time. If force_intra is TRUE, only packets containing an intra frame will be considered - this only makes sense when the type is PLM_DEMUX_PACKET_VIDEO_1. Note that the specified time is considered 0-based, regardless of the first PTS in the data source.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_demux_t` | MPEG program-stream demuxer holding its input buffer, parsed headers and current packet position. † |
| `time` | `double` | Target playback time in seconds relative to the beginning of the stream. † |
| `type` | `int` | MPEG packet stream identifier selecting the desired audio or video stream. † |
| `force_intra` | `int` | Nonzero restricts the search to video packets containing an independently decodable intra frame. † |

**LMX result type:** `@plm_packet_t`.

```c
plm_packet_t * plm_demux_seek ( plm_demux_t * self , double time , int type , int force_intra )
```

**Native result:** `plm_packet_t *`.

**Call shape [`plm_demux_seek`](../video.lm2#L3305):**

```lm2
video\pl_mpeg\plm_demux_seek(input_self input_time input_type input_force_intra)
```

**Implementation in header:** [pl_mpeg.h:2032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2032) · [LMX adapter: video.lm2:3289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3289)

Source: [pl_mpeg.h:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-642) · [LMX adapter: video.lm2:3289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3289) · [pl_mpeg.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-648) · [LMX adapter: video.lm2:3289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3289)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:648 (pl_mpeg: plm_demux_seek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-648) · [LMX adapter: video.lm2:3289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3289)


<a id="method-capi_6922b3d0e9e7665f"></a>
## `plm_destroy`

Destroy a plmpeg instance and free all data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |

```c
void plm_destroy ( plm_t * self )
```

**Native result:** `void`.

**Call shape [`plm_destroy`](../video.lm2#L4060):**

```lm2
video\pl_mpeg\plm_destroy(input_self)
```

**Implementation in header:** [pl_mpeg.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-954) · [LMX adapter: video.lm2:4055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4055)

Source: [pl_mpeg.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-294) · [LMX adapter: video.lm2:4055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4055) · [pl_mpeg.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-296) · [LMX adapter: video.lm2:4055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4055)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:296 (pl_mpeg: plm_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-296) · [LMX adapter: video.lm2:4055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4055)


<a id="method-capi_b1002f651a6d421f"></a>
## `plm_frame_to_abgr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `frame` | `@plm_frame_t` | Decoded video frame containing dimensions and separate Y, Cr and Cb sample planes. † |
| `dest` | `@uint8_t` | Destination for interleaved colour pixels in the channel order named by the conversion. † |
| `stride` | `int` | Byte distance between the starts of consecutive destination image rows. † |

```c
void plm_frame_to_abgr ( plm_frame_t * frame , uint8_t * dest , int stride )
```

**Native result:** `void`.

**Call shape [`plm_frame_to_abgr`](../video.lm2#L3356):**

```lm2
video\pl_mpeg\plm_frame_to_abgr(input_frame input_dest input_stride)
```

**Implementation in header:** [pl_mpeg.h:3646 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3646) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348) · [macro body: pl_mpeg.h:3613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3613) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348)

Source: [pl_mpeg.h:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-752) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:752 (pl_mpeg: plm_frame_to_abgr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-752) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348)


<a id="method-capi_2855ef61a6a164ea"></a>
## `plm_frame_to_argb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `frame` | `@plm_frame_t` | Decoded video frame containing dimensions and separate Y, Cr and Cb sample planes. † |
| `dest` | `@uint8_t` | Destination for interleaved colour pixels in the channel order named by the conversion. † |
| `stride` | `int` | Byte distance between the starts of consecutive destination image rows. † |

```c
void plm_frame_to_argb ( plm_frame_t * frame , uint8_t * dest , int stride )
```

**Native result:** `void`.

**Call shape [`plm_frame_to_argb`](../video.lm2#L3363):**

```lm2
video\pl_mpeg\plm_frame_to_argb(input_frame input_dest input_stride)
```

**Implementation in header:** [pl_mpeg.h:3645 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3645) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348) · [macro body: pl_mpeg.h:3613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3613) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348)

Source: [pl_mpeg.h:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-751) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:751 (pl_mpeg: plm_frame_to_argb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-751) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348)


<a id="method-capi_69a55a427504b5d9"></a>
## `plm_frame_to_bgr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `frame` | `@plm_frame_t` | Decoded video frame containing dimensions and separate Y, Cr and Cb sample planes. † |
| `dest` | `@uint8_t` | Destination for interleaved colour pixels in the channel order named by the conversion. † |
| `stride` | `int` | Byte distance between the starts of consecutive destination image rows. † |

```c
void plm_frame_to_bgr ( plm_frame_t * frame , uint8_t * dest , int stride )
```

**Native result:** `void`.

**Call shape [`plm_frame_to_bgr`](../video.lm2#L3370):**

```lm2
video\pl_mpeg\plm_frame_to_bgr(input_frame input_dest input_stride)
```

**Implementation in header:** [pl_mpeg.h:3642 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3642) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348) · [macro body: pl_mpeg.h:3613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3613) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348)

Source: [pl_mpeg.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-748) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:748 (pl_mpeg: plm_frame_to_bgr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-748) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348)


<a id="method-capi_5008a17da6722f8b"></a>
## `plm_frame_to_bgra`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `frame` | `@plm_frame_t` | Decoded video frame containing dimensions and separate Y, Cr and Cb sample planes. † |
| `dest` | `@uint8_t` | Destination for interleaved colour pixels in the channel order named by the conversion. † |
| `stride` | `int` | Byte distance between the starts of consecutive destination image rows. † |

```c
void plm_frame_to_bgra ( plm_frame_t * frame , uint8_t * dest , int stride )
```

**Native result:** `void`.

**Call shape [`plm_frame_to_bgra`](../video.lm2#L3377):**

```lm2
video\pl_mpeg\plm_frame_to_bgra(input_frame input_dest input_stride)
```

**Implementation in header:** [pl_mpeg.h:3644 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3644) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348) · [macro body: pl_mpeg.h:3613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3613) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348)

Source: [pl_mpeg.h:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-750) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:750 (pl_mpeg: plm_frame_to_bgra)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-750) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348)


<a id="method-capi_28c98a79871b5fe4"></a>
## `plm_frame_to_rgb`

Convert the YCrCb data of a frame into interleaved R G B data. The stride specifies the width in bytes of the destination buffer. I.e. the number of bytes from one line to the next. The stride must be at least (frame->width * bytes_per_pixel). The buffer pointed to by *dest must have a size of at least (stride * frame->height). Note that the alpha component of the dest buffer is always left untouched.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `frame` | `@plm_frame_t` | Decoded video frame containing dimensions and separate Y, Cr and Cb sample planes. † |
| `dest` | `@uint8_t` | Destination for interleaved colour pixels in the channel order named by the conversion. † |
| `stride` | `int` | Byte distance between the starts of consecutive destination image rows. † |

```c
void plm_frame_to_rgb ( plm_frame_t * frame , uint8_t * dest , int stride )
```

**Native result:** `void`.

**Call shape [`plm_frame_to_rgb`](../video.lm2#L3388):**

```lm2
video\pl_mpeg\plm_frame_to_rgb(input_frame input_dest input_stride)
```

**Implementation in header:** [pl_mpeg.h:3641 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3641) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348) · [macro body: pl_mpeg.h:3613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3613) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348)

Source: [pl_mpeg.h:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-740) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348) · [pl_mpeg.h:747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-747) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:747 (pl_mpeg: plm_frame_to_rgb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-747) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348)

<a id="scenario-more_systems_plmpeg_yuv_rgb"></a>
**Convert luma and chroma planes into RGB**

A YCbCr frame stores luma separately from colour differences. Create four neutral pixels with luma levels 16 and 235 and chroma components of 128.

```lm3
include: "../bindings/video.lm2"
include: "../bindings/standard.lm2"

MoreSystemsPlmpegYuvRgb:
    return: int
    run:
        []uchar:
            luma := [16 235 16 235]
            cb := [128]
            cr := [128]
        [12]uchar: rgb
        video\pl_mpeg\plm_frame_t: frame
        Standard\memset(@frame 0 sizeof(frame))
        frame\width := 2
        frame\height := 2
        frame\y\width := 2
        frame\y\height := 2
        frame\y\data := @luma[0]
        frame\cb\width := 1
        frame\cb\height := 1
        frame\cb\data := @cb[0]
        frame\cr\width := 1
        frame\cr\height := 1
        frame\cr\data := @cr[0]
        video\pl_mpeg\plm_frame_to_rgb(@frame @rgb[0] 6)
        int: i := 0
        while: i < 4
            int: expected := 0
            if: i % 2 != 0
                expected := 254
            int: channel := 0
            while: channel < 3
                Standard\assert(rgb[3 * i + channel] = expected)
                channel += 1
            i += 1
        Standard\puts("YCbCr -> RGB: black 0, white 254")
        return: 0
```

Conversion produces black (0, 0, 0) and white (254, 254, 254). The value 254 reflects integer rounding in the conversion.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_plmpeg_yuv_rgb.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_plmpeg_yuv_rgb.lm3&lang=en&ref=main#line-1)


<a id="method-capi_1da46370362eaf4c"></a>
## `plm_frame_to_rgba`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `frame` | `@plm_frame_t` | Decoded video frame containing dimensions and separate Y, Cr and Cb sample planes. † |
| `dest` | `@uint8_t` | Destination for interleaved colour pixels in the channel order named by the conversion. † |
| `stride` | `int` | Byte distance between the starts of consecutive destination image rows. † |

```c
void plm_frame_to_rgba ( plm_frame_t * frame , uint8_t * dest , int stride )
```

**Native result:** `void`.

**Call shape [`plm_frame_to_rgba`](../video.lm2#L3395):**

```lm2
video\pl_mpeg\plm_frame_to_rgba(input_frame input_dest input_stride)
```

**Implementation in header:** [pl_mpeg.h:3643 (macro)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3643) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348) · [macro body: pl_mpeg.h:3613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-3613) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348)

Source: [pl_mpeg.h:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-749) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:749 (pl_mpeg: plm_frame_to_rgba)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-749) · [LMX adapter: video.lm2:3348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3348)


<a id="method-capi_86e01681d18ff23f"></a>
## `plm_get_audio_enabled`

Get or set whether audio decoding is enabled. Default TRUE.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |

**LMX result type:** `int`.

```c
int plm_get_audio_enabled ( plm_t * self )
```

**Native result:** `int`.

**Call shape [`plm_get_audio_enabled`](../video.lm2#L3972):**

```lm2
video\pl_mpeg\plm_get_audio_enabled(input_self)
```

**Implementation in header:** [pl_mpeg.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-966) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)

Source: [pl_mpeg.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-346) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966) · [pl_mpeg.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-348) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:348 (pl_mpeg: plm_get_audio_enabled)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-348) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)


<a id="method-capi_d1cacc8d060b0758"></a>
## `plm_get_audio_lead_time`

Get or set the audio lead time in seconds - the time in which audio samples are decoded in advance (or behind) the video decode time. Typically this should be set to the duration of the buffer of the audio API that you use for output. E.g. for SDL2: (SDL_AudioSpec.samples / samplerate)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |

**LMX result type:** `double`.

```c
double plm_get_audio_lead_time ( plm_t * self )
```

**Native result:** `double`.

**Call shape [`plm_get_audio_lead_time`](../video.lm2#L3939):**

```lm2
video\pl_mpeg\plm_get_audio_lead_time(input_self)
```

**Implementation in header:** [pl_mpeg.h:1080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1080) · [LMX adapter: video.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3931)

Source: [pl_mpeg.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-367) · [LMX adapter: video.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3931) · [pl_mpeg.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-372) · [LMX adapter: video.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3931)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:372 (pl_mpeg: plm_get_audio_lead_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-372) · [LMX adapter: video.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3931)


<a id="method-capi_aee552ab05c45083"></a>
## `plm_get_duration`

Get the video duration of the underlying source in seconds.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |

**LMX result type:** `double`.

```c
double plm_get_duration ( plm_t * self )
```

**Native result:** `double`.

**Call shape [`plm_get_duration`](../video.lm2#L3945):**

```lm2
video\pl_mpeg\plm_get_duration(input_self)
```

**Implementation in header:** [pl_mpeg.h:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1092) · [LMX adapter: video.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3931)

Source: [pl_mpeg.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-381) · [LMX adapter: video.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3931) · [pl_mpeg.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-383) · [LMX adapter: video.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3931)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:383 (pl_mpeg: plm_get_duration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-383) · [LMX adapter: video.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3931)


<a id="method-capi_e102b3d5fc5245b0"></a>
## `plm_get_framerate`

Get the framerate of the video stream in frames per second.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |

**LMX result type:** `double`.

```c
double plm_get_framerate ( plm_t * self )
```

**Native result:** `double`.

**Call shape [`plm_get_framerate`](../video.lm2#L3951):**

```lm2
video\pl_mpeg\plm_get_framerate(input_self)
```

**Implementation in header:** [pl_mpeg.h:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1058) · [LMX adapter: video.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3931)

Source: [pl_mpeg.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-341) · [LMX adapter: video.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3931) · [pl_mpeg.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-343) · [LMX adapter: video.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3931)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:343 (pl_mpeg: plm_get_framerate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-343) · [LMX adapter: video.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3931)


<a id="method-capi_28bb0608cd62b4c5"></a>
## `plm_get_height`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |

**LMX result type:** `int`.

```c
int plm_get_height ( plm_t * self )
```

**Native result:** `int`.

**Call shape [`plm_get_height`](../video.lm2#L3977):**

```lm2
video\pl_mpeg\plm_get_height(input_self)
```

**Implementation in header:** [pl_mpeg.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1052) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)

Source: [pl_mpeg.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-337) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:337 (pl_mpeg: plm_get_height)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-337) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)


<a id="method-capi_86da7d4d60042602"></a>
## `plm_get_loop`

Get or set looping. Default FALSE.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |

**LMX result type:** `int`.

```c
int plm_get_loop ( plm_t * self )
```

**Native result:** `int`.

**Call shape [`plm_get_loop`](../video.lm2#L3983):**

```lm2
video\pl_mpeg\plm_get_loop(input_self)
```

**Implementation in header:** [pl_mpeg.h:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1110) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)

Source: [pl_mpeg.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-391) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966) · [pl_mpeg.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-393) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:393 (pl_mpeg: plm_get_loop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-393) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)


<a id="method-capi_860b1a429f673c19"></a>
## `plm_get_num_audio_streams`

Get the number of audio streams (0--4) reported in the system header.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |

**LMX result type:** `int`.

```c
int plm_get_num_audio_streams ( plm_t * self )
```

**Native result:** `int`.

**Call shape [`plm_get_num_audio_streams`](../video.lm2#L3989):**

```lm2
video\pl_mpeg\plm_get_num_audio_streams(input_self)
```

**Implementation in header:** [pl_mpeg.h:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1070) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)

Source: [pl_mpeg.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-352) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966) · [pl_mpeg.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-354) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:354 (pl_mpeg: plm_get_num_audio_streams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-354) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)


<a id="method-capi_ffb63fc99d8ef8fa"></a>
## `plm_get_num_video_streams`

Get the number of video streams (0--1) reported in the system header.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |

**LMX result type:** `int`.

```c
int plm_get_num_video_streams ( plm_t * self )
```

**Native result:** `int`.

**Call shape [`plm_get_num_video_streams`](../video.lm2#L3995):**

```lm2
video\pl_mpeg\plm_get_num_video_streams(input_self)
```

**Implementation in header:** [pl_mpeg.h:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1042) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)

Source: [pl_mpeg.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-329) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966) · [pl_mpeg.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-331) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:331 (pl_mpeg: plm_get_num_video_streams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-331) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)


<a id="method-capi_90f78347d7f64958"></a>
## `plm_get_pixel_aspect_ratio`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |

**LMX result type:** `double`.

```c
double plm_get_pixel_aspect_ratio ( plm_t * self )
```

**Native result:** `double`.

**Call shape [`plm_get_pixel_aspect_ratio`](../video.lm2#L3956):**

```lm2
video\pl_mpeg\plm_get_pixel_aspect_ratio(input_self)
```

**Implementation in header:** [pl_mpeg.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1064) · [LMX adapter: video.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3931)

Source: [pl_mpeg.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-338) · [LMX adapter: video.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3931)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:338 (pl_mpeg: plm_get_pixel_aspect_ratio)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-338) · [LMX adapter: video.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3931)


<a id="method-capi_785bb36ad875df54"></a>
## `plm_get_samplerate`

Get the samplerate of the audio stream in samples per second.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |

**LMX result type:** `int`.

```c
int plm_get_samplerate ( plm_t * self )
```

**Native result:** `int`.

**Call shape [`plm_get_samplerate`](../video.lm2#L4001):**

```lm2
video\pl_mpeg\plm_get_samplerate(input_self)
```

**Implementation in header:** [pl_mpeg.h:1074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1074) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)

Source: [pl_mpeg.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-362) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966) · [pl_mpeg.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-364) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:364 (pl_mpeg: plm_get_samplerate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-364) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)


<a id="method-capi_872744fe18a24380"></a>
## `plm_get_time`

Get the current internal time in seconds.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |

**LMX result type:** `double`.

```c
double plm_get_time ( plm_t * self )
```

**Native result:** `double`.

**Call shape [`plm_get_time`](../video.lm2#L3962):**

```lm2
video\pl_mpeg\plm_get_time(input_self)
```

**Implementation in header:** [pl_mpeg.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1088) · [LMX adapter: video.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3931)

Source: [pl_mpeg.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-376) · [LMX adapter: video.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3931) · [pl_mpeg.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-378) · [LMX adapter: video.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3931)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:378 (pl_mpeg: plm_get_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-378) · [LMX adapter: video.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3931)


<a id="method-capi_f52200e7db50ceb2"></a>
## `plm_get_video_enabled`

Get or set whether video decoding is enabled. Default TRUE.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |

**LMX result type:** `int`.

```c
int plm_get_video_enabled ( plm_t * self )
```

**Native result:** `int`.

**Call shape [`plm_get_video_enabled`](../video.lm2#L4007):**

```lm2
video\pl_mpeg\plm_get_video_enabled(input_self)
```

**Implementation in header:** [pl_mpeg.h:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1025) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)

Source: [pl_mpeg.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-323) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966) · [pl_mpeg.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-325) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:325 (pl_mpeg: plm_get_video_enabled)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-325) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)


<a id="method-capi_8f743c3fad5bb492"></a>
## `plm_get_width`

Get the display width/height of the video stream.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |

**LMX result type:** `int`.

```c
int plm_get_width ( plm_t * self )
```

**Native result:** `int`.

**Call shape [`plm_get_width`](../video.lm2#L4013):**

```lm2
video\pl_mpeg\plm_get_width(input_self)
```

<a id="worked-capi_8f743c3fad5bb492"></a>
**LMX example · `plm_get_width`**

Compare the result of `plm_get_width` with a threshold of 16, including the boundary.

```lm2
int: measured := video\pl_mpeg\plm_get_width(self), atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**Implementation in header:** [pl_mpeg.h:1046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1046) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)

Source: [pl_mpeg.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-334) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966) · [pl_mpeg.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-336) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:336 (pl_mpeg: plm_get_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-336) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)


<a id="method-capi_e77be6bab6615cb1"></a>
## `plm_has_ended`

Get whether the file has ended. If looping is enabled, this will always return FALSE.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |

**LMX result type:** `int`.

```c
int plm_has_ended ( plm_t * self )
```

**Native result:** `int`.

**Call shape [`plm_has_ended`](../video.lm2#L4019):**

```lm2
video\pl_mpeg\plm_has_ended(input_self)
```

**Implementation in header:** [pl_mpeg.h:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1118) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)

Source: [pl_mpeg.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-397) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966) · [pl_mpeg.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-400) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:400 (pl_mpeg: plm_has_ended)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-400) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)


<a id="method-capi_c1b3a46a4f36eec3"></a>
## `plm_has_headers`

Get whether we have headers on all available streams and we can report the number of video/audio streams, video dimensions, framerate and audio samplerate. This returns FALSE if the file is not an MPEG-PS file or - when not using a file as source - when not enough data is available yet.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |

**LMX result type:** `int`.

```c
int plm_has_headers ( plm_t * self )
```

**Native result:** `int`.

**Call shape [`plm_has_headers`](../video.lm2#L4027):**

```lm2
video\pl_mpeg\plm_has_headers(input_self)
```

**Implementation in header:** [pl_mpeg.h:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-970) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)

Source: [pl_mpeg.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-299) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966) · [pl_mpeg.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-305) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:305 (pl_mpeg: plm_has_headers)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-305) · [LMX adapter: video.lm2:3966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3966)


<a id="method-capi_7bc68a7c90d49306"></a>
## `plm_probe`

Probe the MPEG-PS data to find the actual number of video and audio streams within the buffer. For certain files (e.g. VideoCD) this can be more accurate than just reading the number of streams from the headers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |
| `probesize` | `size_t` | Maximum number of encoded bytes to inspect while discovering audio and video streams. † |

**LMX result type:** `int`.

```c
int plm_probe ( plm_t * self , size_t probesize )
```

**Native result:** `int`.

**Call shape [`plm_probe`](../video.lm2#L3536):**

```lm2
video\pl_mpeg\plm_probe(input_self input_probesize)
```

<details>
<summary>Details from the library documentation</summary>

Probe the MPEG-PS data to find the actual number of video and audio streams within the buffer. For certain files (e.g. VideoCD) this can be more accurate than just reading the number of streams from the headers.

This should only be used when the underlying plm_buffer is seekable, i.e. for files, fixed memory buffers or _for_appending buffers. If used with dynamic memory buffers it will skip decoding the probesize! The necessary probesize is dependent on the files you expect to read.

Usually a few hundred KB should be enough to find all streams. Use plm_get_num_{audio|video}_streams() afterwards to get the number of streams in the file. Returns TRUE if any streams were found within the probesize.

</details>

**Implementation in header:** [pl_mpeg.h:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-989) · [LMX adapter: video.lm2:3525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3525)

Source: [pl_mpeg.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-308) · [LMX adapter: video.lm2:3525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3525) · [pl_mpeg.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-320) · [LMX adapter: video.lm2:3525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3525)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:320 (pl_mpeg: plm_probe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-320) · [LMX adapter: video.lm2:3525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3525)


<a id="method-capi_f1c5281c45eeb337"></a>
## `plm_rewind`

Rewind all buffers back to the beginning.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |

```c
void plm_rewind ( plm_t * self )
```

**Native result:** `void`.

**Call shape [`plm_rewind`](../video.lm2#L4066):**

```lm2
video\pl_mpeg\plm_rewind(input_self)
```

**Implementation in header:** [pl_mpeg.h:1096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1096) · [LMX adapter: video.lm2:4055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4055)

Source: [pl_mpeg.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-386) · [LMX adapter: video.lm2:4055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4055) · [pl_mpeg.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-388) · [LMX adapter: video.lm2:4055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4055)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:388 (pl_mpeg: plm_rewind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-388) · [LMX adapter: video.lm2:4055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4055)


<a id="method-capi_f2ba0036b618aae1"></a>
## `plm_seek`

Seek to the specified time, clamped between 0 -- duration. This can only be used when the underlying plm_buffer is seekable, i.e. for files, fixed memory buffers or _for_appending buffers. If seek_exact is TRUE this will seek to the exact time, otherwise it will seek to the last intra frame just before the desired time.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |
| `time` | `double` | Target playback time in seconds relative to the beginning of the stream. † |
| `seek_exact` | `int` | Nonzero decodes up to the exact target time, while zero selects the preceding intra frame. † |

**LMX result type:** `int`.

```c
int plm_seek ( plm_t * self , double time , int seek_exact )
```

**Native result:** `int`.

**Call shape [`plm_seek`](../video.lm2#L3437):**

```lm2
video\pl_mpeg\plm_seek(input_self input_time input_seek_exact)
```

<details>
<summary>Details from the library documentation</summary>

Seek to the specified time, clamped between 0 -- duration. This can only be used when the underlying plm_buffer is seekable, i.e. for files, fixed memory buffers or _for_appending buffers. If seek_exact is TRUE this will seek to the exact time, otherwise it will seek to the last intra frame just before the desired time.

Exact seeking can be slow, because all frames up to the seeked one have to be decoded on top of the previous intra frame. If seeking succeeds, this function will call the video_decode_callback exactly once with the target frame. If audio is enabled, it will also call the audio_decode_callback any number of times, until the audio_lead_time is satisfied.

Returns TRUE if seeking succeeded or FALSE if no frame could be found.

</details>

**Implementation in header:** [pl_mpeg.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1330) · [LMX adapter: video.lm2:3424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3424)

Source: [pl_mpeg.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-443) · [LMX adapter: video.lm2:3424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3424) · [pl_mpeg.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-456) · [LMX adapter: video.lm2:3424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3424)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:456 (pl_mpeg: plm_seek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-456) · [LMX adapter: video.lm2:3424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3424)


<a id="method-capi_14d9f1531c40c96c"></a>
## `plm_seek_frame`

Similar to plm_seek(), but will not call the video_decode_callback, audio_decode_callback or make any attempts to sync audio. Returns the found frame or NULL if no frame could be found.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |
| `time` | `double` | Target playback time in seconds relative to the beginning of the stream. † |
| `seek_exact` | `int` | Nonzero decodes up to the exact target time, while zero selects the preceding intra frame. † |

**LMX result type:** `@plm_frame_t`.

```c
plm_frame_t * plm_seek_frame ( plm_t * self , double time , int seek_exact )
```

**Native result:** `plm_frame_t *`.

**Call shape [`plm_seek_frame`](../video.lm2#L3452):**

```lm2
video\pl_mpeg\plm_seek_frame(input_self input_time input_seek_exact)
```

**Implementation in header:** [pl_mpeg.h:1275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1275) · [LMX adapter: video.lm2:3441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3441)

Source: [pl_mpeg.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-459) · [LMX adapter: video.lm2:3441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3441) · [pl_mpeg.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-463) · [LMX adapter: video.lm2:3441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3441)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:463 (pl_mpeg: plm_seek_frame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-463) · [LMX adapter: video.lm2:3441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3441)


<a id="method-capi_977bdad319c83b6b"></a>
## `plm_set_audio_decode_callback`

Set the callback for decoded audio samples used with plm_decode(). If no callback is set, audio data will be ignored and not be decoded. The *user Parameter will be passed to your callback.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |
| `fp` | `plm_audio_decode_callback` | Callback receiving decoded PCM sample blocks as playback advances. † |
| `user` | `@` | Application context passed unchanged to the installed callback. † |

```c
void plm_set_audio_decode_callback ( plm_t * self , plm_audio_decode_callback fp , void * user )
```

**Native result:** `void`.

**Call shape [`plm_set_audio_decode_callback`](../video.lm2#L3505):**

```lm2
video\pl_mpeg\plm_set_audio_decode_callback(input_self input_fp input_user)
```

**Implementation in header:** [pl_mpeg.h:1127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1127) · [LMX adapter: video.lm2:3495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3495)

Source: [pl_mpeg.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-410) · [LMX adapter: video.lm2:3495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3495) · [pl_mpeg.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-414) · [LMX adapter: video.lm2:3495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3495)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:414 (pl_mpeg: plm_set_audio_decode_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-414) · [LMX adapter: video.lm2:3495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3495)


<a id="method-capi_1c202554890cedfe"></a>
## `plm_set_audio_enabled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |
| `enabled` | `int` | Nonzero enables audio decoding and zero disables it. † |

```c
void plm_set_audio_enabled ( plm_t * self , int enabled )
```

**Native result:** `void`.

**Call shape [`plm_set_audio_enabled`](../video.lm2#L3463):**

```lm2
video\pl_mpeg\plm_set_audio_enabled(input_self input_enabled)
```

**Implementation in header:** [pl_mpeg.h:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1002) · [LMX adapter: video.lm2:3457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3457)

Source: [pl_mpeg.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-349) · [LMX adapter: video.lm2:3457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3457)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:349 (pl_mpeg: plm_set_audio_enabled)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-349) · [LMX adapter: video.lm2:3457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3457)


<a id="method-capi_e2adb93da36f5a9c"></a>
## `plm_set_audio_lead_time`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |
| `lead_time` | `double` | Number of seconds by which audio decoding leads the playback clock. † |

```c
void plm_set_audio_lead_time ( plm_t * self , double lead_time )
```

**Native result:** `void`.

**Call shape [`plm_set_audio_lead_time`](../video.lm2#L3406):**

```lm2
video\pl_mpeg\plm_set_audio_lead_time(input_self input_lead_time)
```

**Implementation in header:** [pl_mpeg.h:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1084) · [LMX adapter: video.lm2:3400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3400)

Source: [pl_mpeg.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-373) · [LMX adapter: video.lm2:3400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:373 (pl_mpeg: plm_set_audio_lead_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-373) · [LMX adapter: video.lm2:3400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3400)


<a id="method-capi_863a59573d2ce816"></a>
## `plm_set_audio_stream`

Set the desired audio stream (0--3). Default 0.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |
| `stream_index` | `int` | Index from 0 to 3 selecting the audio stream to decode. † |

```c
void plm_set_audio_stream ( plm_t * self , int stream_index )
```

**Native result:** `void`.

**Call shape [`plm_set_audio_stream`](../video.lm2#L3490):**

```lm2
video\pl_mpeg\plm_set_audio_stream(input_self input_stream_index)
```

**Implementation in header:** [pl_mpeg.h:1015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1015) · [LMX adapter: video.lm2:3483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3483)

Source: [pl_mpeg.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-357) · [LMX adapter: video.lm2:3483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3483) · [pl_mpeg.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-359) · [LMX adapter: video.lm2:3483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3483)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:359 (pl_mpeg: plm_set_audio_stream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-359) · [LMX adapter: video.lm2:3483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3483)


<a id="method-capi_6244fb58bb4df129"></a>
## `plm_set_loop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |
| `loop` | `int` | Nonzero restarts playback when the end of the stream is reached. † |

```c
void plm_set_loop ( plm_t * self , int loop )
```

**Native result:** `void`.

**Call shape [`plm_set_loop`](../video.lm2#L3479):**

```lm2
video\pl_mpeg\plm_set_loop(input_self input_loop)
```

**Implementation in header:** [pl_mpeg.h:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1114) · [LMX adapter: video.lm2:3473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3473)

Source: [pl_mpeg.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-394) · [LMX adapter: video.lm2:3473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3473)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:394 (pl_mpeg: plm_set_loop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-394) · [LMX adapter: video.lm2:3473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3473)


<a id="method-capi_f3f3fd7d4a3f17e4"></a>
## `plm_set_video_decode_callback`

Set the callback for decoded video frames used with plm_decode(). If no callback is set, video data will be ignored and not be decoded. The *user Parameter will be passed to your callback.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |
| `fp` | `plm_video_decode_callback` | Callback receiving decoded video frames as playback advances. † |
| `user` | `@` | Application context passed unchanged to the installed callback. † |

```c
void plm_set_video_decode_callback ( plm_t * self , plm_video_decode_callback fp , void * user )
```

**Native result:** `void`.

**Call shape [`plm_set_video_decode_callback`](../video.lm2#L3520):**

```lm2
video\pl_mpeg\plm_set_video_decode_callback(input_self input_fp input_user)
```

**Implementation in header:** [pl_mpeg.h:1122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1122) · [LMX adapter: video.lm2:3510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3510)

Source: [pl_mpeg.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-403) · [LMX adapter: video.lm2:3510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3510) · [pl_mpeg.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-407) · [LMX adapter: video.lm2:3510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3510)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:407 (pl_mpeg: plm_set_video_decode_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-407) · [LMX adapter: video.lm2:3510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3510)


<a id="method-capi_ae210cf1c115cc84"></a>
## `plm_set_video_enabled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_t` | MPEG program-stream decoder combining video and audio decoding. † |
| `enabled` | `int` | Nonzero enables video decoding and zero disables it. † |

```c
void plm_set_video_enabled ( plm_t * self , int enabled )
```

**Native result:** `void`.

**Call shape [`plm_set_video_enabled`](../video.lm2#L3469):**

```lm2
video\pl_mpeg\plm_set_video_enabled(input_self input_enabled)
```

**Implementation in header:** [pl_mpeg.h:1029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-1029) · [LMX adapter: video.lm2:3457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3457)

Source: [pl_mpeg.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-326) · [LMX adapter: video.lm2:3457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3457)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:326 (pl_mpeg: plm_set_video_enabled)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-326) · [LMX adapter: video.lm2:3457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3457)


<a id="method-capi_f49d2556caf8a110"></a>
## `plm_video_create_with_buffer`

----------------------------------------------------------------------------- plm_video public API Decode MPEG1 Video ("mpeg1") data into raw YCrCb frames

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@plm_buffer_t` | Input byte buffer for the MPEG decoder or demultiplexer. † |
| `destroy_when_done` | `int` | Nonzero transfers responsibility for destroying the supplied input buffer to the created decoder or demuxer. † |

**LMX result type:** `@plm_video_t`.

```c
plm_video_t * plm_video_create_with_buffer ( plm_buffer_t * buffer , int destroy_when_done )
```

**Native result:** `plm_video_t *`.

**Call shape [`plm_video_create_with_buffer`](../video.lm2#L3253):**

```lm2
video\pl_mpeg\plm_video_create_with_buffer(input_buffer input_destroy_when_done)
```

<details>
<summary>Details from the library documentation</summary>

Create a video decoder with a plm_buffer as source.

</details>

**Implementation in header:** [pl_mpeg.h:2779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2779) · [LMX adapter: video.lm2:3243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3243)

Source: [pl_mpeg.h:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-671) · [LMX adapter: video.lm2:3243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3243) · [pl_mpeg.h:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-678) · [LMX adapter: video.lm2:3243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3243)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:678 (pl_mpeg: plm_video_create_with_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-678) · [LMX adapter: video.lm2:3243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3243)


<a id="method-capi_290974573333634c"></a>
## `plm_video_decode`

Decode and return one frame of video and advance the internal time by 1/framerate seconds. The returned frame_t is valid until the next call of plm_video_decode() or until the video decoder is destroyed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_video_t` | MPEG video decoder state. † |

**LMX result type:** `@plm_frame_t`.

```c
plm_frame_t * plm_video_decode ( plm_video_t * self )
```

**Native result:** `plm_frame_t *`.

**Call shape [`plm_video_decode`](../video.lm2#L4126):**

```lm2
video\pl_mpeg\plm_video_decode(input_self)
```

**Implementation in header:** [pl_mpeg.h:2855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2855) · [LMX adapter: video.lm2:4119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4119)

Source: [pl_mpeg.h:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-733) · [LMX adapter: video.lm2:4119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4119) · [pl_mpeg.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-737) · [LMX adapter: video.lm2:4119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4119)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:737 (pl_mpeg: plm_video_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-737) · [LMX adapter: video.lm2:4119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4119)


<a id="method-capi_82a6cf1cf026f9fe"></a>
## `plm_video_destroy`

Destroy a video decoder and free all data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_video_t` | MPEG video decoder state. † |

```c
void plm_video_destroy ( plm_video_t * self )
```

**Native result:** `void`.

**Call shape [`plm_video_destroy`](../video.lm2#L4135):**

```lm2
video\pl_mpeg\plm_video_destroy(input_self)
```

**Implementation in header:** [pl_mpeg.h:2794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2794) · [LMX adapter: video.lm2:4130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4130)

Source: [pl_mpeg.h:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-681) · [LMX adapter: video.lm2:4130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4130) · [pl_mpeg.h:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-683) · [LMX adapter: video.lm2:4130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4130)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:683 (pl_mpeg: plm_video_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-683) · [LMX adapter: video.lm2:4130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4130)


<a id="method-capi_750e93cb9e6d0a73"></a>
## `plm_video_get_framerate`

Get the framerate in frames per second.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_video_t` | MPEG video decoder state. † |

**LMX result type:** `double`.

```c
double plm_video_get_framerate ( plm_video_t * self )
```

**Native result:** `double`.

**Call shape [`plm_video_get_framerate`](../video.lm2#L4077):**

```lm2
video\pl_mpeg\plm_video_get_framerate(input_self)
```

**Implementation in header:** [pl_mpeg.h:2806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2806) · [LMX adapter: video.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4071)

Source: [pl_mpeg.h:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-692) · [LMX adapter: video.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4071) · [pl_mpeg.h:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-694) · [LMX adapter: video.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4071)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:694 (pl_mpeg: plm_video_get_framerate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-694) · [LMX adapter: video.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4071)


<a id="method-capi_5b181c63126b1116"></a>
## `plm_video_get_height`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_video_t` | MPEG video decoder state. † |

**LMX result type:** `int`.

```c
int plm_video_get_height ( plm_video_t * self )
```

**Native result:** `int`.

**Call shape [`plm_video_get_height`](../video.lm2#L4097):**

```lm2
video\pl_mpeg\plm_video_get_height(input_self)
```

**Implementation in header:** [pl_mpeg.h:2824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2824) · [LMX adapter: video.lm2:4092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4092)

Source: [pl_mpeg.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-701) · [LMX adapter: video.lm2:4092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4092)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:701 (pl_mpeg: plm_video_get_height)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-701) · [LMX adapter: video.lm2:4092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4092)


<a id="method-capi_11c894d27c3636c3"></a>
## `plm_video_get_pixel_aspect_ratio`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_video_t` | MPEG video decoder state. † |

**LMX result type:** `double`.

```c
double plm_video_get_pixel_aspect_ratio ( plm_video_t * self )
```

**Native result:** `double`.

**Call shape [`plm_video_get_pixel_aspect_ratio`](../video.lm2#L4082):**

```lm2
video\pl_mpeg\plm_video_get_pixel_aspect_ratio(input_self)
```

**Implementation in header:** [pl_mpeg.h:2812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2812) · [LMX adapter: video.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4071)

Source: [pl_mpeg.h:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-695) · [LMX adapter: video.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4071)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:695 (pl_mpeg: plm_video_get_pixel_aspect_ratio)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-695) · [LMX adapter: video.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4071)


<a id="method-capi_c368a65c09b02a93"></a>
## `plm_video_get_time`

Get the current internal time in seconds.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_video_t` | MPEG video decoder state. † |

**LMX result type:** `double`.

```c
double plm_video_get_time ( plm_video_t * self )
```

**Native result:** `double`.

**Call shape [`plm_video_get_time`](../video.lm2#L4088):**

```lm2
video\pl_mpeg\plm_video_get_time(input_self)
```

**Implementation in header:** [pl_mpeg.h:2834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2834) · [LMX adapter: video.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4071)

Source: [pl_mpeg.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-711) · [LMX adapter: video.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4071) · [pl_mpeg.h:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-713) · [LMX adapter: video.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4071)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:713 (pl_mpeg: plm_video_get_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-713) · [LMX adapter: video.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4071)


<a id="method-capi_5e7281fc5dd157e1"></a>
## `plm_video_get_width`

Get the display width/height.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_video_t` | MPEG video decoder state. † |

**LMX result type:** `int`.

```c
int plm_video_get_width ( plm_video_t * self )
```

**Native result:** `int`.

**Call shape [`plm_video_get_width`](../video.lm2#L4103):**

```lm2
video\pl_mpeg\plm_video_get_width(input_self)
```

**Implementation in header:** [pl_mpeg.h:2818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2818) · [LMX adapter: video.lm2:4092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4092)

Source: [pl_mpeg.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-698) · [LMX adapter: video.lm2:4092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4092) · [pl_mpeg.h:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-700) · [LMX adapter: video.lm2:4092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4092)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:700 (pl_mpeg: plm_video_get_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-700) · [LMX adapter: video.lm2:4092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4092)


<a id="method-capi_dd869313f41fc605"></a>
## `plm_video_has_ended`

Get whether the file has ended. This will be cleared on rewind.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_video_t` | MPEG video decoder state. † |

**LMX result type:** `int`.

```c
int plm_video_has_ended ( plm_video_t * self )
```

**Native result:** `int`.

**Call shape [`plm_video_has_ended`](../video.lm2#L4109):**

```lm2
video\pl_mpeg\plm_video_has_ended(input_self)
```

**Implementation in header:** [pl_mpeg.h:2851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2851) · [LMX adapter: video.lm2:4092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4092)

Source: [pl_mpeg.h:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-728) · [LMX adapter: video.lm2:4092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4092) · [pl_mpeg.h:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-730) · [LMX adapter: video.lm2:4092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4092)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:730 (pl_mpeg: plm_video_has_ended)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-730) · [LMX adapter: video.lm2:4092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4092)


<a id="method-capi_2ce0c28e8a03479c"></a>
## `plm_video_has_header`

Get whether a sequence header was found and we can accurately report on dimensions and framerate.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_video_t` | MPEG video decoder state. † |

**LMX result type:** `int`.

```c
int plm_video_has_header ( plm_video_t * self )
```

**Native result:** `int`.

**Call shape [`plm_video_has_header`](../video.lm2#L4115):**

```lm2
video\pl_mpeg\plm_video_has_header(input_self)
```

**Implementation in header:** [pl_mpeg.h:2921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2921) · [LMX adapter: video.lm2:4092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4092)

Source: [pl_mpeg.h:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-686) · [LMX adapter: video.lm2:4092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4092) · [pl_mpeg.h:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-689) · [LMX adapter: video.lm2:4092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4092)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:689 (pl_mpeg: plm_video_has_header)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-689) · [LMX adapter: video.lm2:4092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4092)


<a id="method-capi_42fd88dd5c232240"></a>
## `plm_video_rewind`

Rewind the internal buffer. See plm_buffer_rewind().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_video_t` | MPEG video decoder state. † |

```c
void plm_video_rewind ( plm_video_t * self )
```

**Native result:** `void`.

**Call shape [`plm_video_rewind`](../video.lm2#L4141):**

```lm2
video\pl_mpeg\plm_video_rewind(input_self)
```

**Implementation in header:** [pl_mpeg.h:2843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2843) · [LMX adapter: video.lm2:4130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4130)

Source: [pl_mpeg.h:723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-723) · [LMX adapter: video.lm2:4130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4130) · [pl_mpeg.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-725) · [LMX adapter: video.lm2:4130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4130)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:725 (pl_mpeg: plm_video_rewind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-725) · [LMX adapter: video.lm2:4130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-4130)


<a id="method-capi_ef8a04937f5a9069"></a>
## `plm_video_set_no_delay`

Set "no delay" mode. When enabled, the decoder assumes that the video does *not* contain any B-Frames. This is useful for reducing lag when streaming. The default is FALSE.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_video_t` | MPEG video decoder state. † |
| `no_delay` | `int` | Nonzero enables low-delay decoding under the assumption that the video contains no B frames. † |

```c
void plm_video_set_no_delay ( plm_video_t * self , int no_delay )
```

**Native result:** `void`.

**Call shape [`plm_video_set_no_delay`](../video.lm2#L3562):**

```lm2
video\pl_mpeg\plm_video_set_no_delay(input_self input_no_delay)
```

**Implementation in header:** [pl_mpeg.h:2830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2830) · [LMX adapter: video.lm2:3554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3554)

Source: [pl_mpeg.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-704) · [LMX adapter: video.lm2:3554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3554) · [pl_mpeg.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-708) · [LMX adapter: video.lm2:3554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3554)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:708 (pl_mpeg: plm_video_set_no_delay)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-708) · [LMX adapter: video.lm2:3554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3554)


<a id="method-capi_564dbdba3f98aa0b"></a>
## `plm_video_set_time`

Set the current internal time in seconds. This is only useful when you manipulate the underlying video buffer and want to enforce a correct timestamps.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `self` | `@plm_video_t` | MPEG video decoder state. † |
| `time` | `double` | New internal decoder timestamp in seconds. † |

```c
void plm_video_set_time ( plm_video_t * self , double time )
```

**Native result:** `void`.

**Call shape [`plm_video_set_time`](../video.lm2#L3549):**

```lm2
video\pl_mpeg\plm_video_set_time(input_self input_time)
```

**Implementation in header:** [pl_mpeg.h:2838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-2838) · [LMX adapter: video.lm2:3541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3541)

Source: [pl_mpeg.h:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-716) · [LMX adapter: video.lm2:3541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3541) · [pl_mpeg.h:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-720) · [LMX adapter: video.lm2:3541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3541)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [C source: pl_mpeg.h:720 (pl_mpeg: plm_video_set_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=en#line-720) · [LMX adapter: video.lm2:3541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=en#line-3541)
