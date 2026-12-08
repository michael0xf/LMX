# media:minimp3 — method reference

Pinned source version: `48e3a085f0e1a99446b34614e1e7f17f09dc2e82`. License: CC0-1.0.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_78e4e0e0ed659329"></a>
## `mp3dec_decode_frame`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mp3dec_t` | decoder state, initialized with mp3dec_init |
| `mp3` | `const_uint8_t_ptr` | buffer of compressed MPEG data |
| `mp3_bytes` | `int` | number of bytes available in mp3 |
| `pcm` | `@mp3d_sample_t` | output buffer for PCM samples, or NULL to only inspect the header |
| `info` | `@mp3dec_frame_info_t` | receives frame metadata; info->frame_bytes is always set to the number of consumed (or skippable) bytes, even when 0 is returned |

**LMX result type:** `int`.

```c
int mp3dec_decode_frame ( mp3dec_t * dec , const uint8_t * mp3 , int mp3_bytes , mp3d_sample_t * pcm , mp3dec_frame_info_t * info )
```

Decodes one MPEG frame, first locating the next frame and skipping any leading garbage or ID3v2 tag.

**Result:** number of PCM samples per channel, or 0 on error/EOF

**Call shape [`mp3dec_decode_frame`](../audio.lm2#L56671):**

```lm2
audio\minimp3\mp3dec_decode_frame(input_dec input_mp3 input_mp3_bytes input_pcm input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3.h:1802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-1802)

Source: [minimp3.h:1791](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L1791) · [minimp3.h:36](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L36)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_decode_frame](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L36)


<a id="method-capi_b313b25441d4e1f5"></a>
## `mp3dec_detect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file_name` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `int`.

```c
int mp3dec_detect ( const char * file_name )
```

stdio versions of file detect, load, iterate and stream

**Native result:** `int`.

**Call shape [`mp3dec_detect`](../audio.lm2#L56418):**

```lm2
audio\minimp3\mp3dec_detect(input_file_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3_ex.h:1429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1429)

Source: [minimp3_ex.h:128](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L128) · [minimp3_ex.h:129](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L129)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_detect](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L129)


<a id="method-capi_7e39e65659d399ff"></a>
## `mp3dec_detect_buf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const_uint8_t_ptr` | Input memory containing compressed MPEG audio frames. † |
| `buf_size` | `size_t` | Length or extent of the data referenced by `buf`. † |

**LMX result type:** `int`.

```c
int mp3dec_detect_buf ( const uint8_t * buf , size_t buf_size )
```

detect mp3/mpa format

**Native result:** `int`.

**Call shape [`mp3dec_detect_buf`](../audio.lm2#L56468):**

```lm2
audio\minimp3\mp3dec_detect_buf(input_buf input_buf_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3_ex.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-285)

Source: [minimp3_ex.h:111](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L111) · [minimp3_ex.h:112](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L112)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_detect_buf](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L112)


<a id="method-capi_b5821f136a1da6ac"></a>
## `mp3dec_detect_cb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `io` | `@mp3dec_io_t` | Read and seek callbacks, with separate application contexts for each callback. † |
| `buf` | `@uint8_t` | Working input buffer filled with compressed bytes read through the I/O callbacks. † |
| `buf_size` | `size_t` | Length or extent of the data referenced by `buf`. † |

**LMX result type:** `int`.

```c
int mp3dec_detect_cb ( mp3dec_io_t * io , uint8_t * buf , size_t buf_size )
```

**Native result:** `int`.

**Call shape [`mp3dec_detect_cb`](../audio.lm2#L56614):**

```lm2
audio\minimp3\mp3dec_detect_cb(input_io input_buf input_buf_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3_ex.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-290)

Source: [minimp3_ex.h:113](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L113)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_detect_cb](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L113)


<a id="method-capi_4dc354e12a705be6"></a>
## `mp3dec_detect_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file_name` | `const_wchar_t_ptr` | Filesystem path of the MPEG audio file as a wide-character string. † |

**LMX result type:** `int`.

```c
int mp3dec_detect_w ( const wchar_t * file_name )
```

**Native result:** `int`.

**Call shape [`mp3dec_detect_w`](../audio.lm2#L56428):**

```lm2
audio\minimp3\mp3dec_detect_w(input_file_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3_ex.h:1483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1483)

Source: [minimp3_ex.h:134](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L134)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_detect_w](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L134)


<a id="method-capi_e09c6536df236407"></a>
## `mp3dec_ex_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mp3dec_ex_t` | Streaming MP3 decoder with its input source, seek index, sample positions and buffered PCM output. † |

```c
void mp3dec_ex_close ( mp3dec_ex_t * dec )
```

**Native result:** `void`.

**Call shape [`mp3dec_ex_close`](../audio.lm2#L56801):**

```lm2
audio\minimp3\mp3dec_ex_close(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [minimp3_ex.h:1466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1466) · [minimp3_ex.h:1519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1519)

Source: [minimp3_ex.h:123](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L123)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_ex_close](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L123)


<a id="method-capi_52d2135103a491db"></a>
## `mp3dec_ex_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mp3dec_ex_t` | Streaming MP3 decoder with its input source, seek index, sample positions and buffered PCM output. † |
| `file_name` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `flags` | `int` | Decoder option mask selecting byte-based or sample-based seeking and whether the initial duration scan is skipped. † |

**LMX result type:** `int`.

```c
int mp3dec_ex_open ( mp3dec_ex_t * dec , const char * file_name , int flags )
```

**Native result:** `int`.

**Call shape [`mp3dec_ex_open`](../audio.lm2#L56513):**

```lm2
audio\minimp3\mp3dec_ex_open(input_dec input_file_name input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3_ex.h:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1456)

Source: [minimp3_ex.h:132](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L132)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_ex_open](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L132)


<a id="method-capi_bbb82ed76de042e8"></a>
## `mp3dec_ex_open_buf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mp3dec_ex_t` | Streaming MP3 decoder with its input source, seek index, sample positions and buffered PCM output. † |
| `buf` | `const_uint8_t_ptr` | Input memory containing compressed MPEG audio frames. † |
| `buf_size` | `size_t` | Length or extent of the data referenced by `buf`. † |
| `flags` | `int` | Decoder option mask selecting byte-based or sample-based seeking and whether the initial duration scan is skipped. † |

**LMX result type:** `int`.

```c
int mp3dec_ex_open_buf ( mp3dec_ex_t * dec , const uint8_t * buf , size_t buf_size , int flags )
```

streaming decoder with seeking capability

**Native result:** `int`.

**Call shape [`mp3dec_ex_open_buf`](../audio.lm2#L56530):**

```lm2
audio\minimp3\mp3dec_ex_open_buf(input_dec input_buf input_buf_size input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3_ex.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-737)

Source: [minimp3_ex.h:120](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L120) · [minimp3_ex.h:121](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L121)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_ex_open_buf](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L121)


<a id="method-capi_56c1d346c362e5a7"></a>
## `mp3dec_ex_open_cb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mp3dec_ex_t` | Streaming MP3 decoder with its input source, seek index, sample positions and buffered PCM output. † |
| `io` | `@mp3dec_io_t` | Read and seek callbacks, with separate application contexts for each callback. † |
| `flags` | `int` | Decoder option mask selecting byte-based or sample-based seeking and whether the initial duration scan is skipped. † |

**LMX result type:** `int`.

```c
int mp3dec_ex_open_cb ( mp3dec_ex_t * dec , mp3dec_io_t * io , int flags )
```

**Native result:** `int`.

**Call shape [`mp3dec_ex_open_cb`](../audio.lm2#L56572):**

```lm2
audio\minimp3\mp3dec_ex_open_cb(input_dec input_io input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3_ex.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1064)

Source: [minimp3_ex.h:122](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L122)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_ex_open_cb](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L122)


<a id="method-capi_9bc6cfce8e6365db"></a>
## `mp3dec_ex_open_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mp3dec_ex_t` | Streaming MP3 decoder with its input source, seek index, sample positions and buffered PCM output. † |
| `file_name` | `const_wchar_t_ptr` | Filesystem path of the MPEG audio file as a wide-character string. † |
| `flags` | `int` | Decoder option mask selecting byte-based or sample-based seeking and whether the initial duration scan is skipped. † |

**LMX result type:** `int`.

```c
int mp3dec_ex_open_w ( mp3dec_ex_t * dec , const wchar_t * file_name , int flags )
```

**Native result:** `int`.

**Call shape [`mp3dec_ex_open_w`](../audio.lm2#L56544):**

```lm2
audio\minimp3\mp3dec_ex_open_w(input_dec input_file_name input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3_ex.h:1510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1510)

Source: [minimp3_ex.h:137](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L137)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_ex_open_w](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L137)


<a id="method-capi_d90207d202d0351e"></a>
## `mp3dec_ex_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mp3dec_ex_t` | Streaming MP3 decoder with its input source, seek index, sample positions and buffered PCM output. † |
| `buf` | `@mp3d_sample_t` | Destination array for decoded PCM samples, with capacity for the requested sample count. † |
| `samples` | `size_t` | Requested number of individual PCM samples, including the samples of all channels. † |

**LMX result type:** `size_t`.

```c
size_t mp3dec_ex_read ( mp3dec_ex_t * dec , mp3d_sample_t * buf , size_t samples )
```

**Native result:** `size_t`.

**Call shape [`mp3dec_ex_read`](../audio.lm2#L56558):**

```lm2
audio\minimp3\mp3dec_ex_read(input_dec input_buf input_samples)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3_ex.h:1037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1037)

Source: [minimp3_ex.h:126](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L126)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_ex_read](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L126)


<a id="method-capi_b27b07194f0c01b3"></a>
## `mp3dec_ex_read_frame`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mp3dec_ex_t` | Streaming MP3 decoder with its input source, seek index, sample positions and buffered PCM output. † |
| `buf` | `@@mp3d_sample_t` | Receives a pointer to the decoder's available PCM sample segment for the current frame. † |
| `frame_info` | `@mp3dec_frame_info_t` | Receives the frame byte span, channels, sample rate, MPEG layer and bitrate. † |
| `max_samples` | `size_t` | Maximum number of individual PCM samples to expose from this frame, including all channels. † |

**LMX result type:** `size_t`.

```c
size_t mp3dec_ex_read_frame ( mp3dec_ex_t * dec , mp3d_sample_t * * buf , mp3dec_frame_info_t * frame_info , size_t max_samples )
```

**Native result:** `size_t`.

**Call shape [`mp3dec_ex_read_frame`](../audio.lm2#L56588):**

```lm2
audio\minimp3\mp3dec_ex_read_frame(input_dec input_buf input_frame_info input_max_samples)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3_ex.h:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-937)

Source: [minimp3_ex.h:125](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L125)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_ex_read_frame](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L125)


<a id="method-capi_006e1e36ac88decf"></a>
## `mp3dec_ex_seek`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mp3dec_ex_t` | Streaming MP3 decoder with its input source, seek index, sample positions and buffered PCM output. † |
| `position` | `uint64_t` | Target stream byte offset or decoded-sample index, according to the seek mode selected when the decoder was opened. † |

**LMX result type:** `int`.

```c
int mp3dec_ex_seek ( mp3dec_ex_t * dec , uint64_t position )
```

**Native result:** `int`.

**Call shape [`mp3dec_ex_seek`](../audio.lm2#L56600):**

```lm2
audio\minimp3\mp3dec_ex_seek(input_dec input_position)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3_ex.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-781)

Source: [minimp3_ex.h:124](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L124)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_ex_seek](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L124)


<a id="method-capi_688dd86b048a6b71"></a>
## `mp3dec_f32_to_s16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `const_float_ptr` | Input floating-point audio samples. † |
| `out` | `@int16_t` | Destination signed 16-bit PCM sample array. † |
| `num_samples` | `int` | Number of individual samples to convert. † |

```c
void mp3dec_f32_to_s16 ( const float * in , int16_t * out , int num_samples )
```

**Native result:** `void`.

**Call shape [`mp3dec_f32_to_s16`](../audio.lm2#L56455):**

```lm2
audio\minimp3\mp3dec_f32_to_s16(input_in input_out input_num_samples)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3.h:1899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-1899)

Source: [minimp3.h:34](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L34)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_f32_to_s16](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L34)


<a id="method-capi_826d8c880af3e96c"></a>
## `mp3dec_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mp3dec_t` | MP3 synthesis state containing the sample-history filters and compressed-data reservoir. † |

```c
void mp3dec_init ( mp3dec_t * dec )
```

**Native result:** `void`.

**Call shape [`mp3dec_init`](../audio.lm2#L56810):**

```lm2
audio\minimp3\mp3dec_init(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3.h:1786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-1786)

Source: [minimp3.h:29](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L29)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_init](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L29)


<a id="method-capi_48960870eab676e3"></a>
## `mp3dec_iterate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file_name` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `callback` | `MP3D_ITERATE_CB` | Callback receiving each encoded frame, its byte offset and size, and parsed MPEG audio format information. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `int`.

```c
int mp3dec_iterate ( const char * file_name , MP3D_ITERATE_CB callback , void * user_data )
```

**Native result:** `int`.

**Call shape [`mp3dec_iterate`](../audio.lm2#L56442):**

```lm2
audio\minimp3\mp3dec_iterate(input_file_name input_callback input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3_ex.h:1447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1447)

Source: [minimp3_ex.h:131](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L131)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_iterate](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L131)


<a id="method-capi_5c23372f0261e08c"></a>
## `mp3dec_iterate_buf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const_uint8_t_ptr` | Input memory containing compressed MPEG audio frames. † |
| `buf_size` | `size_t` | Length or extent of the data referenced by `buf`. † |
| `callback` | `MP3D_ITERATE_CB` | Callback receiving each encoded frame, its byte offset and size, and parsed MPEG audio format information. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `int`.

```c
int mp3dec_iterate_buf ( const uint8_t * buf , size_t buf_size , MP3D_ITERATE_CB callback , void * user_data )
```

iterate through frames

**Native result:** `int`.

**Call shape [`mp3dec_iterate_buf`](../audio.lm2#L56485):**

```lm2
audio\minimp3\mp3dec_iterate_buf(input_buf input_buf_size input_callback input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3_ex.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-557)

Source: [minimp3_ex.h:117](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L117) · [minimp3_ex.h:118](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L118)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_iterate_buf](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L118)


<a id="method-capi_e2a7abe504114a0c"></a>
## `mp3dec_iterate_cb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `io` | `@mp3dec_io_t` | Read and seek callbacks, with separate application contexts for each callback. † |
| `buf` | `@uint8_t` | Working input buffer filled with compressed bytes read through the I/O callbacks. † |
| `buf_size` | `size_t` | Length or extent of the data referenced by `buf`. † |
| `callback` | `MP3D_ITERATE_CB` | Callback receiving each encoded frame, its byte offset and size, and parsed MPEG audio format information. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `int`.

```c
int mp3dec_iterate_cb ( mp3dec_io_t * io , uint8_t * buf , size_t buf_size , MP3D_ITERATE_CB callback , void * user_data )
```

**Native result:** `int`.

**Call shape [`mp3dec_iterate_cb`](../audio.lm2#L56632):**

```lm2
audio\minimp3\mp3dec_iterate_cb(input_io input_buf input_buf_size input_callback input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3_ex.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-597)

Source: [minimp3_ex.h:119](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L119)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_iterate_cb](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L119)


<a id="method-capi_49daa7512a1cc6a1"></a>
## `mp3dec_iterate_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file_name` | `const_wchar_t_ptr` | Filesystem path of the MPEG audio file as a wide-character string. † |
| `callback` | `MP3D_ITERATE_CB` | Callback receiving each encoded frame, its byte offset and size, and parsed MPEG audio format information. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `int`.

```c
int mp3dec_iterate_w ( const wchar_t * file_name , MP3D_ITERATE_CB callback , void * user_data )
```

**Native result:** `int`.

**Call shape [`mp3dec_iterate_w`](../audio.lm2#L56499):**

```lm2
audio\minimp3\mp3dec_iterate_w(input_file_name input_callback input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3_ex.h:1501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1501)

Source: [minimp3_ex.h:136](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L136)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_iterate_w](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L136)


<a id="method-capi_412788c6a4131acd"></a>
## `mp3dec_load`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mp3dec_t` | MP3 synthesis state containing the sample-history filters and compressed-data reservoir. † |
| `file_name` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `info` | `@mp3dec_file_info_t` | Receives the allocated decoded sample buffer, total sample count including channels, and audio format information. † |
| `progress_cb` | `MP3D_PROGRESS_CB` | Progress callback receiving the input size, current byte offset and frame format information. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `int`.

```c
int mp3dec_load ( mp3dec_t * dec , const char * file_name , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

**Native result:** `int`.

**Call shape [`mp3dec_load`](../audio.lm2#L56650):**

```lm2
audio\minimp3\mp3dec_load(input_dec input_file_name input_info input_progress_cb input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3_ex.h:1438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1438)

Source: [minimp3_ex.h:130](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L130)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_load](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L130)


<a id="method-capi_d1c3fc89c8031670"></a>
## `mp3dec_load_buf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mp3dec_t` | MP3 synthesis state containing the sample-history filters and compressed-data reservoir. † |
| `buf` | `const_uint8_t_ptr` | Input memory containing compressed MPEG audio frames. † |
| `buf_size` | `size_t` | Length or extent of the data referenced by `buf`. † |
| `info` | `@mp3dec_file_info_t` | Receives the allocated decoded sample buffer, total sample count including channels, and audio format information. † |
| `progress_cb` | `MP3D_PROGRESS_CB` | Progress callback receiving the input size, current byte offset and frame format information. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `int`.

```c
int mp3dec_load_buf ( mp3dec_t * dec , const uint8_t * buf , size_t buf_size , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

decode whole buffer block

**Native result:** `int`.

**Call shape [`mp3dec_load_buf`](../audio.lm2#L56692):**

```lm2
audio\minimp3\mp3dec_load_buf(input_dec input_buf input_buf_size input_info input_progress_cb input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3_ex.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-329)

Source: [minimp3_ex.h:114](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L114) · [minimp3_ex.h:115](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L115)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_load_buf](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L115)


<a id="method-capi_b387f78a758f511f"></a>
## `mp3dec_load_cb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mp3dec_t` | MP3 synthesis state containing the sample-history filters and compressed-data reservoir. † |
| `io` | `@mp3dec_io_t` | Read and seek callbacks, with separate application contexts for each callback. † |
| `buf` | `@uint8_t` | Working input buffer filled with compressed bytes read through the I/O callbacks. † |
| `buf_size` | `size_t` | Length or extent of the data referenced by `buf`. † |
| `info` | `@mp3dec_file_info_t` | Receives the allocated decoded sample buffer, total sample count including channels, and audio format information. † |
| `progress_cb` | `MP3D_PROGRESS_CB` | Progress callback receiving the input size, current byte offset and frame format information. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `int`.

```c
int mp3dec_load_cb ( mp3dec_t * dec , mp3dec_io_t * io , uint8_t * buf , size_t buf_size , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

**Native result:** `int`.

**Call shape [`mp3dec_load_cb`](../audio.lm2#L56732):**

```lm2
audio\minimp3\mp3dec_load_cb(input_dec input_io input_buf input_buf_size input_info input_progress_cb input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3_ex.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-334)

Source: [minimp3_ex.h:116](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L116)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_load_cb](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L116)


<a id="method-capi_09ef368158620a73"></a>
## `mp3dec_load_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mp3dec_t` | MP3 synthesis state containing the sample-history filters and compressed-data reservoir. † |
| `file_name` | `const_wchar_t_ptr` | Filesystem path of the MPEG audio file as a wide-character string. † |
| `info` | `@mp3dec_file_info_t` | Receives the allocated decoded sample buffer, total sample count including channels, and audio format information. † |
| `progress_cb` | `MP3D_PROGRESS_CB` | Progress callback receiving the input size, current byte offset and frame format information. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `int`.

```c
int mp3dec_load_w ( mp3dec_t * dec , const wchar_t * file_name , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

**Native result:** `int`.

**Call shape [`mp3dec_load_w`](../audio.lm2#L56710):**

```lm2
audio\minimp3\mp3dec_load_w(input_dec input_file_name input_info input_progress_cb input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minimp3_ex.h:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1492)

Source: [minimp3_ex.h:135](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L135)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [Repository: minimp3: mp3dec_load_w](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L135)
