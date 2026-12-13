# media:minimp3 — method reference

Pinned source version: `48e3a085f0e1a99446b34614e1e7f17f09dc2e82`. License: CC0-1.0.

<a id="example"></a>
## LMX example · `mp3dec_detect_buf`

Probe a buffer of 16 zero bytes to identify its audio format.

```lm2
DetectMp3:
    const: @uint8_t: bytes
    return: int
    run:
        size_t: length := 16
        return: audio\minimp3\mp3dec_detect_buf(bytes length)
```

Result −4 means there is neither an ID3 tag nor an MP3 audio frame. The buffer cannot be accepted as an MP3 start.

[`mp3dec_detect_buf`](#method-capi_7e39e65659d399ff)

## Practical examples

- [Decode a silent MP3 frame](#scenario-more_systems_mp3_silent_frame)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_78e4e0e0ed659329"></a>
## `mp3dec_decode_frame`

Decodes one MPEG frame, first locating the next frame and skipping any leading garbage or ID3v2 tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mp3dec_t` | decoder state, initialized with mp3dec_init |
| `mp3` | `const: @uint8_t` | buffer of compressed MPEG data |
| `mp3_bytes` | `int` | number of bytes available in mp3 |
| `pcm` | `@mp3d_sample_t` | output buffer for PCM samples, or NULL to only inspect the header |
| `info` | `@mp3dec_frame_info_t` | receives frame metadata; info->frame_bytes is always set to the number of consumed (or skippable) bytes, even when 0 is returned |

**LMX result type:** `int`.

```c
int mp3dec_decode_frame ( mp3dec_t * dec , const uint8_t * mp3 , int mp3_bytes , mp3d_sample_t * pcm , mp3dec_frame_info_t * info )
```

**Result:** number of PCM samples per channel, or 0 on error/EOF

**Call shape [`mp3dec_decode_frame`](../audio.lm2#L56528):**

```lm2
audio\minimp3\mp3dec_decode_frame(input_dec input_mp3 input_mp3_bytes input_pcm input_info)
```

**Implementation in header:** [minimp3.h:1802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-1802) · [LMX adapter: audio.lm2:56512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56512)

Source: [minimp3.h:1791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-1791) · [LMX adapter: audio.lm2:56512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56512) · [minimp3.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-36) · [LMX adapter: audio.lm2:56512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56512)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3.h:36 (minimp3: mp3dec_decode_frame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-36) · [LMX adapter: audio.lm2:56512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56512)


<a id="method-capi_b313b25441d4e1f5"></a>
## `mp3dec_detect`

stdio versions of file detect, load, iterate and stream

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file_name` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `int`.

```c
int mp3dec_detect ( const char * file_name )
```

**Native result:** `int`.

**Call shape [`mp3dec_detect`](../audio.lm2#L56253):**

```lm2
audio\minimp3\mp3dec_detect(input_file_name)
```

**Implementation in header:** [minimp3_ex.h:1429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1429) · [LMX adapter: audio.lm2:56247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56247)

Source: [minimp3_ex.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-128) · [LMX adapter: audio.lm2:56247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56247) · [minimp3_ex.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-129) · [LMX adapter: audio.lm2:56247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56247)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:129 (minimp3: mp3dec_detect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-129) · [LMX adapter: audio.lm2:56247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56247)


<a id="method-capi_7e39e65659d399ff"></a>
## `mp3dec_detect_buf`

detect mp3/mpa format

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const: @uint8_t` | Input memory containing compressed MPEG audio frames. † |
| `buf_size` | `size_t` | Length or extent of the data referenced by `buf`. † |

**LMX result type:** `int`.

```c
int mp3dec_detect_buf ( const uint8_t * buf , size_t buf_size )
```

**Native result:** `int`.

**Call shape [`mp3dec_detect_buf`](../audio.lm2#L56304):**

```lm2
audio\minimp3\mp3dec_detect_buf(input_buf input_buf_size)
```

**Implementation in header:** [minimp3_ex.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-285) · [LMX adapter: audio.lm2:56296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56296)

Source: [minimp3_ex.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-111) · [LMX adapter: audio.lm2:56296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56296) · [minimp3_ex.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-112) · [LMX adapter: audio.lm2:56296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56296)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:112 (minimp3: mp3dec_detect_buf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-112) · [LMX adapter: audio.lm2:56296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56296)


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

**Call shape [`mp3dec_detect_cb`](../audio.lm2#L56468):**

```lm2
audio\minimp3\mp3dec_detect_cb(input_io input_buf input_buf_size)
```

**Implementation in header:** [minimp3_ex.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-290) · [LMX adapter: audio.lm2:56459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56459)

Source: [minimp3_ex.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-113) · [LMX adapter: audio.lm2:56459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56459)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:113 (minimp3: mp3dec_detect_cb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-113) · [LMX adapter: audio.lm2:56459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56459)


<a id="method-capi_4dc354e12a705be6"></a>
## `mp3dec_detect_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file_name` | `const: @wchar_t` | Filesystem path of the MPEG audio file as a wide-character string. † |

**LMX result type:** `int`.

```c
int mp3dec_detect_w ( const wchar_t * file_name )
```

**Native result:** `int`.

**Call shape [`mp3dec_detect_w`](../audio.lm2#L56263):**

```lm2
audio\minimp3\mp3dec_detect_w(input_file_name)
```

**Implementation in header:** [minimp3_ex.h:1483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1483) · [LMX adapter: audio.lm2:56258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56258)

Source: [minimp3_ex.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-134) · [LMX adapter: audio.lm2:56258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56258)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:134 (minimp3: mp3dec_detect_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-134) · [LMX adapter: audio.lm2:56258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56258)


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

**Call shape [`mp3dec_ex_close`](../audio.lm2#L56665):**

```lm2
audio\minimp3\mp3dec_ex_close(input_dec)
```

**Implementation in header — source variants:** [minimp3_ex.h:1466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1466) · [LMX adapter: audio.lm2:56660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56660) · [minimp3_ex.h:1519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1519) · [LMX adapter: audio.lm2:56660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56660)

Source: [minimp3_ex.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-123) · [LMX adapter: audio.lm2:56660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56660)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:123 (minimp3: mp3dec_ex_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-123) · [LMX adapter: audio.lm2:56660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56660)


<a id="method-capi_52d2135103a491db"></a>
## `mp3dec_ex_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mp3dec_ex_t` | Streaming MP3 decoder with its input source, seek index, sample positions and buffered PCM output. † |
| `file_name` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `flags` | `int` | Decoder option mask selecting byte-based or sample-based seeking and whether the initial duration scan is skipped. † |

**LMX result type:** `int`.

```c
int mp3dec_ex_open ( mp3dec_ex_t * dec , const char * file_name , int flags )
```

**Native result:** `int`.

**Call shape [`mp3dec_ex_open`](../audio.lm2#L56353):**

```lm2
audio\minimp3\mp3dec_ex_open(input_dec input_file_name input_flags)
```

**Implementation in header:** [minimp3_ex.h:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1456) · [LMX adapter: audio.lm2:56342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56342)

Source: [minimp3_ex.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-132) · [LMX adapter: audio.lm2:56342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56342)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:132 (minimp3: mp3dec_ex_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-132) · [LMX adapter: audio.lm2:56342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56342)


<a id="method-capi_bbb82ed76de042e8"></a>
## `mp3dec_ex_open_buf`

streaming decoder with seeking capability

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mp3dec_ex_t` | Streaming MP3 decoder with its input source, seek index, sample positions and buffered PCM output. † |
| `buf` | `const: @uint8_t` | Input memory containing compressed MPEG audio frames. † |
| `buf_size` | `size_t` | Length or extent of the data referenced by `buf`. † |
| `flags` | `int` | Decoder option mask selecting byte-based or sample-based seeking and whether the initial duration scan is skipped. † |

**LMX result type:** `int`.

```c
int mp3dec_ex_open_buf ( mp3dec_ex_t * dec , const uint8_t * buf , size_t buf_size , int flags )
```

**Native result:** `int`.

**Call shape [`mp3dec_ex_open_buf`](../audio.lm2#L56372):**

```lm2
audio\minimp3\mp3dec_ex_open_buf(input_dec input_buf input_buf_size input_flags)
```

**Implementation in header:** [minimp3_ex.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-737) · [LMX adapter: audio.lm2:56358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56358)

Source: [minimp3_ex.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-120) · [LMX adapter: audio.lm2:56358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56358) · [minimp3_ex.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-121) · [LMX adapter: audio.lm2:56358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56358)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:121 (minimp3: mp3dec_ex_open_buf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-121) · [LMX adapter: audio.lm2:56358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56358)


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

**Call shape [`mp3dec_ex_open_cb`](../audio.lm2#L56420):**

```lm2
audio\minimp3\mp3dec_ex_open_cb(input_dec input_io input_flags)
```

**Implementation in header:** [minimp3_ex.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1064) · [LMX adapter: audio.lm2:56409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56409)

Source: [minimp3_ex.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-122) · [LMX adapter: audio.lm2:56409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56409)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:122 (minimp3: mp3dec_ex_open_cb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-122) · [LMX adapter: audio.lm2:56409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56409)


<a id="method-capi_9bc6cfce8e6365db"></a>
## `mp3dec_ex_open_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mp3dec_ex_t` | Streaming MP3 decoder with its input source, seek index, sample positions and buffered PCM output. † |
| `file_name` | `const: @wchar_t` | Filesystem path of the MPEG audio file as a wide-character string. † |
| `flags` | `int` | Decoder option mask selecting byte-based or sample-based seeking and whether the initial duration scan is skipped. † |

**LMX result type:** `int`.

```c
int mp3dec_ex_open_w ( mp3dec_ex_t * dec , const wchar_t * file_name , int flags )
```

**Native result:** `int`.

**Call shape [`mp3dec_ex_open_w`](../audio.lm2#L56388):**

```lm2
audio\minimp3\mp3dec_ex_open_w(input_dec input_file_name input_flags)
```

**Implementation in header:** [minimp3_ex.h:1510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1510) · [LMX adapter: audio.lm2:56377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56377)

Source: [minimp3_ex.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-137) · [LMX adapter: audio.lm2:56377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56377)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:137 (minimp3: mp3dec_ex_open_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-137) · [LMX adapter: audio.lm2:56377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56377)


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

**Call shape [`mp3dec_ex_read`](../audio.lm2#L56404):**

```lm2
audio\minimp3\mp3dec_ex_read(input_dec input_buf input_samples)
```

**Implementation in header:** [minimp3_ex.h:1037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1037) · [LMX adapter: audio.lm2:56393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56393)

Source: [minimp3_ex.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-126) · [LMX adapter: audio.lm2:56393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56393)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:126 (minimp3: mp3dec_ex_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-126) · [LMX adapter: audio.lm2:56393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56393)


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

**Call shape [`mp3dec_ex_read_frame`](../audio.lm2#L56440):**

```lm2
audio\minimp3\mp3dec_ex_read_frame(input_dec input_buf input_frame_info input_max_samples)
```

**Implementation in header:** [minimp3_ex.h:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-937) · [LMX adapter: audio.lm2:56425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56425)

Source: [minimp3_ex.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-125) · [LMX adapter: audio.lm2:56425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56425)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:125 (minimp3: mp3dec_ex_read_frame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-125) · [LMX adapter: audio.lm2:56425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56425)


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

**Call shape [`mp3dec_ex_seek`](../audio.lm2#L56454):**

```lm2
audio\minimp3\mp3dec_ex_seek(input_dec input_position)
```

**Implementation in header:** [minimp3_ex.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-781) · [LMX adapter: audio.lm2:56445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56445)

Source: [minimp3_ex.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-124) · [LMX adapter: audio.lm2:56445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56445)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:124 (minimp3: mp3dec_ex_seek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-124) · [LMX adapter: audio.lm2:56445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56445)


<a id="method-capi_688dd86b048a6b71"></a>
## `mp3dec_f32_to_s16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `const: @float` | Input floating-point audio samples. † |
| `out` | `@int16_t` | Destination signed 16-bit PCM sample array. † |
| `num_samples` | `int` | Number of individual samples to convert. † |

```c
void mp3dec_f32_to_s16 ( const float * in , int16_t * out , int num_samples )
```

**Native result:** `void`.

**Call shape [`mp3dec_f32_to_s16`](../audio.lm2#L56291):**

```lm2
audio\minimp3\mp3dec_f32_to_s16(input_in input_out input_num_samples)
```

**Implementation in header:** [minimp3.h:1899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-1899) · [LMX adapter: audio.lm2:56283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56283)

Source: [minimp3.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-34) · [LMX adapter: audio.lm2:56283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56283)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Pulse-code modulation](https://en.wikipedia.org/wiki/Pulse-code_modulation) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3.h:34 (minimp3: mp3dec_f32_to_s16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-34) · [LMX adapter: audio.lm2:56283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56283)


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

**Call shape [`mp3dec_init`](../audio.lm2#L56674):**

```lm2
audio\minimp3\mp3dec_init(input_dec)
```

**Implementation in header:** [minimp3.h:1786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-1786) · [LMX adapter: audio.lm2:56670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56670)

Source: [minimp3.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-29) · [LMX adapter: audio.lm2:56670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56670)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3.h:29 (minimp3: mp3dec_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=en#line-29) · [LMX adapter: audio.lm2:56670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56670)

<a id="scenario-more_systems_mp3_silent_frame"></a>
**Decode a silent MP3 frame**

Construct an MPEG-1 Layer III frame at 44.1 kHz with zero audio data. Give the decoder one complete 417-byte frame.

```lm3
include: "../bindings/audio.lm2"
include: "../bindings/standard.lm2"

MoreSystemsMp3SilentFrame:
    return: int
    run:
        [417]uchar: frame
        Standard\memset(@frame[0] 0 417)
        frame[0] := 0xff
        frame[1] := 0xfb
        frame[2] := 0x90
        audio\minimp3\mp3dec_t: decoder
        audio\minimp3\mp3dec_frame_info_t: info
        [2304]short: pcm
        audio\minimp3\mp3dec_init(@decoder)
        int: samples := audio\minimp3\mp3dec_decode_frame(@decoder @frame[0] 417 @pcm[0] @info)
        Standard\assert(samples = 1152 && info\channels = 2 && info\hz = 44100)
        Standard\assert(info\frame_bytes = 417)
        int: i := 0
        while: i < samples * info\channels
            Standard\assert(pcm[i] = 0)
            i += 1
        Standard\puts("MP3: 1152 silent stereo samples at 44100 Hz")
        return: 0
```

It returns 1152 samples per channel, all zero in PCM. The frame metadata reports two channels and a 44100 Hz sample rate.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_silent_frame.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_silent_frame.lm3&lang=en&ref=main#line-1)


<a id="method-capi_48960870eab676e3"></a>
## `mp3dec_iterate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file_name` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `callback` | `MP3D_ITERATE_CB` | Callback receiving each encoded frame, its byte offset and size, and parsed MPEG audio format information. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `int`.

```c
int mp3dec_iterate ( const char * file_name , MP3D_ITERATE_CB callback , void * user_data )
```

**Native result:** `int`.

**Call shape [`mp3dec_iterate`](../audio.lm2#L56278):**

```lm2
audio\minimp3\mp3dec_iterate(input_file_name input_callback input_user_data)
```

**Implementation in header:** [minimp3_ex.h:1447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1447) · [LMX adapter: audio.lm2:56268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56268)

Source: [minimp3_ex.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-131) · [LMX adapter: audio.lm2:56268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56268)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:131 (minimp3: mp3dec_iterate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-131) · [LMX adapter: audio.lm2:56268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56268)


<a id="method-capi_5c23372f0261e08c"></a>
## `mp3dec_iterate_buf`

iterate through frames

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const: @uint8_t` | Input memory containing compressed MPEG audio frames. † |
| `buf_size` | `size_t` | Length or extent of the data referenced by `buf`. † |
| `callback` | `MP3D_ITERATE_CB` | Callback receiving each encoded frame, its byte offset and size, and parsed MPEG audio format information. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `int`.

```c
int mp3dec_iterate_buf ( const uint8_t * buf , size_t buf_size , MP3D_ITERATE_CB callback , void * user_data )
```

**Native result:** `int`.

**Call shape [`mp3dec_iterate_buf`](../audio.lm2#L56322):**

```lm2
audio\minimp3\mp3dec_iterate_buf(input_buf input_buf_size input_callback input_user_data)
```

**Implementation in header:** [minimp3_ex.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-557) · [LMX adapter: audio.lm2:56309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56309)

Source: [minimp3_ex.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-117) · [LMX adapter: audio.lm2:56309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56309) · [minimp3_ex.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-118) · [LMX adapter: audio.lm2:56309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56309)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:118 (minimp3: mp3dec_iterate_buf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-118) · [LMX adapter: audio.lm2:56309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56309)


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

**Call shape [`mp3dec_iterate_cb`](../audio.lm2#L56487):**

```lm2
audio\minimp3\mp3dec_iterate_cb(input_io input_buf input_buf_size input_callback input_user_data)
```

**Implementation in header:** [minimp3_ex.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-597) · [LMX adapter: audio.lm2:56473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56473)

Source: [minimp3_ex.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-119) · [LMX adapter: audio.lm2:56473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56473)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:119 (minimp3: mp3dec_iterate_cb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-119) · [LMX adapter: audio.lm2:56473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56473)


<a id="method-capi_49daa7512a1cc6a1"></a>
## `mp3dec_iterate_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file_name` | `const: @wchar_t` | Filesystem path of the MPEG audio file as a wide-character string. † |
| `callback` | `MP3D_ITERATE_CB` | Callback receiving each encoded frame, its byte offset and size, and parsed MPEG audio format information. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `int`.

```c
int mp3dec_iterate_w ( const wchar_t * file_name , MP3D_ITERATE_CB callback , void * user_data )
```

**Native result:** `int`.

**Call shape [`mp3dec_iterate_w`](../audio.lm2#L56337):**

```lm2
audio\minimp3\mp3dec_iterate_w(input_file_name input_callback input_user_data)
```

**Implementation in header:** [minimp3_ex.h:1501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1501) · [LMX adapter: audio.lm2:56327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56327)

Source: [minimp3_ex.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-136) · [LMX adapter: audio.lm2:56327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56327)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:136 (minimp3: mp3dec_iterate_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-136) · [LMX adapter: audio.lm2:56327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56327)


<a id="method-capi_412788c6a4131acd"></a>
## `mp3dec_load`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mp3dec_t` | MP3 synthesis state containing the sample-history filters and compressed-data reservoir. † |
| `file_name` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `info` | `@mp3dec_file_info_t` | Receives the allocated decoded sample buffer, total sample count including channels, and audio format information. † |
| `progress_cb` | `MP3D_PROGRESS_CB` | Progress callback receiving the input size, current byte offset and frame format information. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `int`.

```c
int mp3dec_load ( mp3dec_t * dec , const char * file_name , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

**Native result:** `int`.

**Call shape [`mp3dec_load`](../audio.lm2#L56507):**

```lm2
audio\minimp3\mp3dec_load(input_dec input_file_name input_info input_progress_cb input_user_data)
```

**Implementation in header:** [minimp3_ex.h:1438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1438) · [LMX adapter: audio.lm2:56492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56492)

Source: [minimp3_ex.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-130) · [LMX adapter: audio.lm2:56492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56492)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:130 (minimp3: mp3dec_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-130) · [LMX adapter: audio.lm2:56492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56492)


<a id="method-capi_d1c3fc89c8031670"></a>
## `mp3dec_load_buf`

decode whole buffer block

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mp3dec_t` | MP3 synthesis state containing the sample-history filters and compressed-data reservoir. † |
| `buf` | `const: @uint8_t` | Input memory containing compressed MPEG audio frames. † |
| `buf_size` | `size_t` | Length or extent of the data referenced by `buf`. † |
| `info` | `@mp3dec_file_info_t` | Receives the allocated decoded sample buffer, total sample count including channels, and audio format information. † |
| `progress_cb` | `MP3D_PROGRESS_CB` | Progress callback receiving the input size, current byte offset and frame format information. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `int`.

```c
int mp3dec_load_buf ( mp3dec_t * dec , const uint8_t * buf , size_t buf_size , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

**Native result:** `int`.

**Call shape [`mp3dec_load_buf`](../audio.lm2#L56551):**

```lm2
audio\minimp3\mp3dec_load_buf(input_dec input_buf input_buf_size input_info input_progress_cb input_user_data)
```

**Implementation in header:** [minimp3_ex.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-329) · [LMX adapter: audio.lm2:56533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56533)

Source: [minimp3_ex.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-114) · [LMX adapter: audio.lm2:56533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56533) · [minimp3_ex.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-115) · [LMX adapter: audio.lm2:56533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56533)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:115 (minimp3: mp3dec_load_buf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-115) · [LMX adapter: audio.lm2:56533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56533)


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

**Call shape [`mp3dec_load_cb`](../audio.lm2#L56595):**

```lm2
audio\minimp3\mp3dec_load_cb(input_dec input_io input_buf input_buf_size input_info input_progress_cb input_user_data)
```

**Implementation in header:** [minimp3_ex.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-334) · [LMX adapter: audio.lm2:56576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56576)

Source: [minimp3_ex.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-116) · [LMX adapter: audio.lm2:56576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56576)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:116 (minimp3: mp3dec_load_cb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-116) · [LMX adapter: audio.lm2:56576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56576)


<a id="method-capi_09ef368158620a73"></a>
## `mp3dec_load_w`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mp3dec_t` | MP3 synthesis state containing the sample-history filters and compressed-data reservoir. † |
| `file_name` | `const: @wchar_t` | Filesystem path of the MPEG audio file as a wide-character string. † |
| `info` | `@mp3dec_file_info_t` | Receives the allocated decoded sample buffer, total sample count including channels, and audio format information. † |
| `progress_cb` | `MP3D_PROGRESS_CB` | Progress callback receiving the input size, current byte offset and frame format information. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `int`.

```c
int mp3dec_load_w ( mp3dec_t * dec , const wchar_t * file_name , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

**Native result:** `int`.

**Call shape [`mp3dec_load_w`](../audio.lm2#L56571):**

```lm2
audio\minimp3\mp3dec_load_w(input_dec input_file_name input_info input_progress_cb input_user_data)
```

**Implementation in header:** [minimp3_ex.h:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-1492) · [LMX adapter: audio.lm2:56556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56556)

Source: [minimp3_ex.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-135) · [LMX adapter: audio.lm2:56556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56556)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MP3](https://en.wikipedia.org/wiki/MP3) · [C source: minimp3_ex.h:135 (minimp3: mp3dec_load_w)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=en#line-135) · [LMX adapter: audio.lm2:56556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-56556)
