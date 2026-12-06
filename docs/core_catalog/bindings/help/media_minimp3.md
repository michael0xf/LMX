# media:minimp3 — method reference

Pinned source version: `48e3a085f0e1a99446b34614e1e7f17f09dc2e82`. License: CC0-1.0.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_78e4e0e0ed659329"></a>
## `mp3dec_decode_frame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `mp3dec_t *` | decoder state, initialized with mp3dec_init |
| `mp3` | `const uint8_t *` | buffer of compressed MPEG data |
| `mp3_bytes` | `int` | number of bytes available in mp3 |
| `pcm` | `mp3d_sample_t *` | output buffer for PCM samples, or NULL to only inspect the header |
| `info` | `mp3dec_frame_info_t *` | receives frame metadata; info->frame_bytes is always set to the number of consumed (or skippable) bytes, even when 0 is returned |

```c
int mp3dec_decode_frame ( mp3dec_t * dec , const uint8_t * mp3 , int mp3_bytes , mp3d_sample_t * pcm , mp3dec_frame_info_t * info )
```

Decodes one MPEG frame, first locating the next frame and skipping any leading garbage or ID3v2 tag.

**Result:** number of PCM samples per channel, or 0 on error/EOF

**Call shape:**

```lm2
audio\minimp3\mp3dec_decode_frame(dec := input_dec; mp3 := input_mp3; mp3_bytes := input_mp3_bytes; pcm := input_pcm; info := input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3.h:1791](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L1791) · [minimp3.h:36](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L36)


<a id="method-capi_b313b25441d4e1f5"></a>
## `mp3dec_detect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file_name` | `const char *` | Parameter of the source C declaration. |

```c
int mp3dec_detect ( const char * file_name )
```

stdio versions of file detect, load, iterate and stream

**Native result:** `int`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_detect(file_name := input_file_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3_ex.h:128](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L128) · [minimp3_ex.h:129](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L129)


<a id="method-capi_7e39e65659d399ff"></a>
## `mp3dec_detect_buf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `const uint8_t *` | Parameter of the source C declaration. |
| `buf_size` | `size_t` | Parameter of the source C declaration. |

```c
int mp3dec_detect_buf ( const uint8_t * buf , size_t buf_size )
```

detect mp3/mpa format

**Native result:** `int`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_detect_buf(buf := input_buf; buf_size := input_buf_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3_ex.h:111](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L111) · [minimp3_ex.h:112](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L112)


<a id="method-capi_b5821f136a1da6ac"></a>
## `mp3dec_detect_cb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `io` | `mp3dec_io_t *` | Parameter of the source C declaration. |
| `buf` | `uint8_t *` | Parameter of the source C declaration. |
| `buf_size` | `size_t` | Parameter of the source C declaration. |

```c
int mp3dec_detect_cb ( mp3dec_io_t * io , uint8_t * buf , size_t buf_size )
```

**Native result:** `int`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_detect_cb(io := input_io; buf := input_buf; buf_size := input_buf_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3_ex.h:113](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L113)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4dc354e12a705be6"></a>
## `mp3dec_detect_w`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file_name` | `const wchar_t *` | Parameter of the source C declaration. |

```c
int mp3dec_detect_w ( const wchar_t * file_name )
```

**Native result:** `int`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_detect_w(file_name := input_file_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3_ex.h:134](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L134)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e09c6536df236407"></a>
## `mp3dec_ex_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `mp3dec_ex_t *` | Parameter of the source C declaration. |

```c
void mp3dec_ex_close ( mp3dec_ex_t * dec )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_ex_close(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3_ex.h:123](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L123)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_52d2135103a491db"></a>
## `mp3dec_ex_open`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `mp3dec_ex_t *` | Parameter of the source C declaration. |
| `file_name` | `const char *` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

```c
int mp3dec_ex_open ( mp3dec_ex_t * dec , const char * file_name , int flags )
```

**Native result:** `int`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_ex_open(dec := input_dec; file_name := input_file_name; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3_ex.h:132](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L132)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bbb82ed76de042e8"></a>
## `mp3dec_ex_open_buf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `mp3dec_ex_t *` | Parameter of the source C declaration. |
| `buf` | `const uint8_t *` | Parameter of the source C declaration. |
| `buf_size` | `size_t` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

```c
int mp3dec_ex_open_buf ( mp3dec_ex_t * dec , const uint8_t * buf , size_t buf_size , int flags )
```

streaming decoder with seeking capability

**Native result:** `int`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_ex_open_buf(dec := input_dec; buf := input_buf; buf_size := input_buf_size; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3_ex.h:120](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L120) · [minimp3_ex.h:121](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L121)


<a id="method-capi_56c1d346c362e5a7"></a>
## `mp3dec_ex_open_cb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `mp3dec_ex_t *` | Parameter of the source C declaration. |
| `io` | `mp3dec_io_t *` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

```c
int mp3dec_ex_open_cb ( mp3dec_ex_t * dec , mp3dec_io_t * io , int flags )
```

**Native result:** `int`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_ex_open_cb(dec := input_dec; io := input_io; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3_ex.h:122](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L122)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9bc6cfce8e6365db"></a>
## `mp3dec_ex_open_w`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `mp3dec_ex_t *` | Parameter of the source C declaration. |
| `file_name` | `const wchar_t *` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

```c
int mp3dec_ex_open_w ( mp3dec_ex_t * dec , const wchar_t * file_name , int flags )
```

**Native result:** `int`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_ex_open_w(dec := input_dec; file_name := input_file_name; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3_ex.h:137](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L137)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d90207d202d0351e"></a>
## `mp3dec_ex_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `mp3dec_ex_t *` | Parameter of the source C declaration. |
| `buf` | `mp3d_sample_t *` | Parameter of the source C declaration. |
| `samples` | `size_t` | Parameter of the source C declaration. |

```c
size_t mp3dec_ex_read ( mp3dec_ex_t * dec , mp3d_sample_t * buf , size_t samples )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_ex_read(dec := input_dec; buf := input_buf; samples := input_samples)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3_ex.h:126](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L126)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b27b07194f0c01b3"></a>
## `mp3dec_ex_read_frame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `mp3dec_ex_t *` | Parameter of the source C declaration. |
| `buf` | `mp3d_sample_t * *` | Parameter of the source C declaration. |
| `frame_info` | `mp3dec_frame_info_t *` | Parameter of the source C declaration. |
| `max_samples` | `size_t` | Parameter of the source C declaration. |

```c
size_t mp3dec_ex_read_frame ( mp3dec_ex_t * dec , mp3d_sample_t * * buf , mp3dec_frame_info_t * frame_info , size_t max_samples )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_ex_read_frame(dec := input_dec; buf := input_buf; frame_info := input_frame_info; max_samples := input_max_samples)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3_ex.h:125](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L125)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_006e1e36ac88decf"></a>
## `mp3dec_ex_seek`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `mp3dec_ex_t *` | Parameter of the source C declaration. |
| `position` | `uint64_t` | Parameter of the source C declaration. |

```c
int mp3dec_ex_seek ( mp3dec_ex_t * dec , uint64_t position )
```

**Native result:** `int`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_ex_seek(dec := input_dec; position := input_position)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3_ex.h:124](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L124)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_688dd86b048a6b71"></a>
## `mp3dec_f32_to_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `in` | `const float *` | Parameter of the source C declaration. |
| `out` | `int16_t *` | Parameter of the source C declaration. |
| `num_samples` | `int` | Parameter of the source C declaration. |

```c
void mp3dec_f32_to_s16 ( const float * in , int16_t * out , int num_samples )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_f32_to_s16(in := input_in; out := input_out; num_samples := input_num_samples)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3.h:34](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L34)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_826d8c880af3e96c"></a>
## `mp3dec_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `mp3dec_t *` | Parameter of the source C declaration. |

```c
void mp3dec_init ( mp3dec_t * dec )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_init(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3.h:29](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_48960870eab676e3"></a>
## `mp3dec_iterate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file_name` | `const char *` | Parameter of the source C declaration. |
| `callback` | `MP3D_ITERATE_CB` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
int mp3dec_iterate ( const char * file_name , MP3D_ITERATE_CB callback , void * user_data )
```

**Native result:** `int`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_iterate(file_name := input_file_name; callback := input_callback; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3_ex.h:131](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L131)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5c23372f0261e08c"></a>
## `mp3dec_iterate_buf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `const uint8_t *` | Parameter of the source C declaration. |
| `buf_size` | `size_t` | Parameter of the source C declaration. |
| `callback` | `MP3D_ITERATE_CB` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
int mp3dec_iterate_buf ( const uint8_t * buf , size_t buf_size , MP3D_ITERATE_CB callback , void * user_data )
```

iterate through frames

**Native result:** `int`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_iterate_buf(buf := input_buf; buf_size := input_buf_size; callback := input_callback; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3_ex.h:117](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L117) · [minimp3_ex.h:118](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L118)


<a id="method-capi_e2a7abe504114a0c"></a>
## `mp3dec_iterate_cb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `io` | `mp3dec_io_t *` | Parameter of the source C declaration. |
| `buf` | `uint8_t *` | Parameter of the source C declaration. |
| `buf_size` | `size_t` | Parameter of the source C declaration. |
| `callback` | `MP3D_ITERATE_CB` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
int mp3dec_iterate_cb ( mp3dec_io_t * io , uint8_t * buf , size_t buf_size , MP3D_ITERATE_CB callback , void * user_data )
```

**Native result:** `int`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_iterate_cb(io := input_io; buf := input_buf; buf_size := input_buf_size; callback := input_callback; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3_ex.h:119](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L119)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_49daa7512a1cc6a1"></a>
## `mp3dec_iterate_w`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file_name` | `const wchar_t *` | Parameter of the source C declaration. |
| `callback` | `MP3D_ITERATE_CB` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
int mp3dec_iterate_w ( const wchar_t * file_name , MP3D_ITERATE_CB callback , void * user_data )
```

**Native result:** `int`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_iterate_w(file_name := input_file_name; callback := input_callback; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3_ex.h:136](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L136)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_412788c6a4131acd"></a>
## `mp3dec_load`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `mp3dec_t *` | Parameter of the source C declaration. |
| `file_name` | `const char *` | Parameter of the source C declaration. |
| `info` | `mp3dec_file_info_t *` | Parameter of the source C declaration. |
| `progress_cb` | `MP3D_PROGRESS_CB` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
int mp3dec_load ( mp3dec_t * dec , const char * file_name , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

**Native result:** `int`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_load(dec := input_dec; file_name := input_file_name; info := input_info; progress_cb := input_progress_cb; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3_ex.h:130](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L130)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d1c3fc89c8031670"></a>
## `mp3dec_load_buf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `mp3dec_t *` | Parameter of the source C declaration. |
| `buf` | `const uint8_t *` | Parameter of the source C declaration. |
| `buf_size` | `size_t` | Parameter of the source C declaration. |
| `info` | `mp3dec_file_info_t *` | Parameter of the source C declaration. |
| `progress_cb` | `MP3D_PROGRESS_CB` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
int mp3dec_load_buf ( mp3dec_t * dec , const uint8_t * buf , size_t buf_size , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

decode whole buffer block

**Native result:** `int`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_load_buf(dec := input_dec; buf := input_buf; buf_size := input_buf_size; info := input_info; progress_cb := input_progress_cb; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3_ex.h:114](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L114) · [minimp3_ex.h:115](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L115)


<a id="method-capi_b387f78a758f511f"></a>
## `mp3dec_load_cb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `mp3dec_t *` | Parameter of the source C declaration. |
| `io` | `mp3dec_io_t *` | Parameter of the source C declaration. |
| `buf` | `uint8_t *` | Parameter of the source C declaration. |
| `buf_size` | `size_t` | Parameter of the source C declaration. |
| `info` | `mp3dec_file_info_t *` | Parameter of the source C declaration. |
| `progress_cb` | `MP3D_PROGRESS_CB` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
int mp3dec_load_cb ( mp3dec_t * dec , mp3dec_io_t * io , uint8_t * buf , size_t buf_size , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

**Native result:** `int`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_load_cb(dec := input_dec; io := input_io; buf := input_buf; buf_size := input_buf_size; info := input_info; progress_cb := input_progress_cb; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3_ex.h:116](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L116)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_09ef368158620a73"></a>
## `mp3dec_load_w`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `mp3dec_t *` | Parameter of the source C declaration. |
| `file_name` | `const wchar_t *` | Parameter of the source C declaration. |
| `info` | `mp3dec_file_info_t *` | Parameter of the source C declaration. |
| `progress_cb` | `MP3D_PROGRESS_CB` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
int mp3dec_load_w ( mp3dec_t * dec , const wchar_t * file_name , mp3dec_file_info_t * info , MP3D_PROGRESS_CB progress_cb , void * user_data )
```

**Native result:** `int`.

**Call shape:**

```lm2
audio\minimp3\mp3dec_load_w(dec := input_dec; file_name := input_file_name; info := input_info; progress_cb := input_progress_cb; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minimp3_ex.h:135](https://github.com/lieff/minimp3/blob/48e3a085f0e1a99446b34614e1e7f17f09dc2e82/minimp3_ex.h#L135)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
