# media:pl_mpeg — method reference

Pinned source version: `c871f2be022ece7ef4f64230b4fb8e1fb9eb6023`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_069b75a031c88c74"></a>
## `plm_audio_create_with_buffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `plm_buffer_t *` | Parameter of the source C declaration. |
| `destroy_when_done` | `int` | Parameter of the source C declaration. |

```c
plm_audio_t * plm_audio_create_with_buffer ( plm_buffer_t * buffer , int destroy_when_done )
```

----------------------------------------------------------------------------- plm_audio public API Decode MPEG-1 Audio Layer II ("mp2") data into raw samples

Create an audio decoder with a plm_buffer as source.

**Native result:** `plm_audio_t *`.

**Call shape:**

```lm2
video\pl_mpeg\plm_audio_create_with_buffer(buffer := input_buffer; destroy_when_done := input_destroy_when_done)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:755](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L755) · [pl_mpeg.h:762](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L762)


<a id="method-capi_95a5e52f740a3bf3"></a>
## `plm_audio_decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_audio_t *` | Parameter of the source C declaration. |

```c
plm_samples_t * plm_audio_decode ( plm_audio_t * self )
```

Decode and return one "frame" of audio and advance the internal time by (PLM_AUDIO_SAMPLES_PER_FRAME/samplerate) seconds. The returned samples_t is valid until the next call of plm_audio_decode() or until the audio decoder is destroyed.

**Native result:** `plm_samples_t *`.

**Call shape:**

```lm2
video\pl_mpeg\plm_audio_decode(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:803](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L803) · [pl_mpeg.h:808](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L808)


<a id="method-capi_053deaeba3faa106"></a>
## `plm_audio_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_audio_t *` | Parameter of the source C declaration. |

```c
void plm_audio_destroy ( plm_audio_t * self )
```

Destroy an audio decoder and free all data.

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_audio_destroy(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:765](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L765) · [pl_mpeg.h:767](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L767)


<a id="method-capi_11ef164780a01045"></a>
## `plm_audio_get_samplerate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_audio_t *` | Parameter of the source C declaration. |

```c
int plm_audio_get_samplerate ( plm_audio_t * self )
```

Get the samplerate in samples per second.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_audio_get_samplerate(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:776](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L776) · [pl_mpeg.h:778](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L778)


<a id="method-capi_cb99f7a37620782f"></a>
## `plm_audio_get_time`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_audio_t *` | Parameter of the source C declaration. |

```c
double plm_audio_get_time ( plm_audio_t * self )
```

Get the current internal time in seconds.

**Native result:** `double`.

**Call shape:**

```lm2
video\pl_mpeg\plm_audio_get_time(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:781](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L781) · [pl_mpeg.h:783](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L783)


<a id="method-capi_a3e0510b7b0e4cde"></a>
## `plm_audio_has_ended`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_audio_t *` | Parameter of the source C declaration. |

```c
int plm_audio_has_ended ( plm_audio_t * self )
```

Get whether the file has ended. This will be cleared on rewind.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_audio_has_ended(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:798](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L798) · [pl_mpeg.h:800](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L800)


<a id="method-capi_a3277ed03bad6044"></a>
## `plm_audio_has_header`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_audio_t *` | Parameter of the source C declaration. |

```c
int plm_audio_has_header ( plm_audio_t * self )
```

Get whether a frame header was found and we can accurately report on samplerate.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_audio_has_header(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:770](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L770) · [pl_mpeg.h:773](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L773)


<a id="method-capi_10533d82417182c9"></a>
## `plm_audio_rewind`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_audio_t *` | Parameter of the source C declaration. |

```c
void plm_audio_rewind ( plm_audio_t * self )
```

Rewind the internal buffer. See plm_buffer_rewind().

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_audio_rewind(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:793](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L793) · [pl_mpeg.h:795](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L795)


<a id="method-capi_0fa71fd8d5709c4d"></a>
## `plm_audio_set_time`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_audio_t *` | Parameter of the source C declaration. |
| `time` | `double` | Parameter of the source C declaration. |

```c
void plm_audio_set_time ( plm_audio_t * self , double time )
```

Set the current internal time in seconds. This is only useful when you manipulate the underlying video buffer and want to enforce a correct timestamps.

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_audio_set_time(self := input_self; time := input_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:786](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L786) · [pl_mpeg.h:790](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L790)


<a id="method-capi_a447e25b0efec4e4"></a>
## `plm_buffer_create_for_appending`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `initial_capacity` | `size_t` | Parameter of the source C declaration. |

```c
plm_buffer_t * plm_buffer_create_for_appending ( size_t initial_capacity )
```

Create an empty buffer with an initial capacity. The buffer will grow as needed. Decoded data will *not* be discarded. This can be used when loading a file over the network, without needing to throttle the download. It also allows for seeking in the already loaded data.

**Native result:** `plm_buffer_t *`.

**Call shape:**

```lm2
video\pl_mpeg\plm_buffer_create_for_appending(initial_capacity := input_initial_capacity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:522](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L522) · [pl_mpeg.h:527](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L527)


<a id="method-capi_1976bae8d7aa807b"></a>
## `plm_buffer_create_with_callbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `load_callback` | `plm_buffer_load_callback` | Parameter of the source C declaration. |
| `seek_callback` | `plm_buffer_seek_callback` | Parameter of the source C declaration. |
| `tell_callback` | `plm_buffer_tell_callback` | Parameter of the source C declaration. |
| `length` | `size_t` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
plm_buffer_t * plm_buffer_create_with_callbacks ( plm_buffer_load_callback load_callback , plm_buffer_seek_callback seek_callback , plm_buffer_tell_callback tell_callback , size_t length , void * user )
```

**Native result:** `plm_buffer_t *`.

**Call shape:**

```lm2
video\pl_mpeg\plm_buffer_create_with_callbacks(load_callback := input_load_callback; seek_callback := input_seek_callback; tell_callback := input_tell_callback; length := input_length; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:499](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L499)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dd657ffc66c42088"></a>
## `plm_buffer_create_with_capacity`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `capacity` | `size_t` | Parameter of the source C declaration. |

```c
plm_buffer_t * plm_buffer_create_with_capacity ( size_t capacity )
```

Create an empty buffer with an initial capacity. The buffer will grow as needed. Data that has already been read, will be discarded.

**Native result:** `plm_buffer_t *`.

**Call shape:**

```lm2
video\pl_mpeg\plm_buffer_create_with_capacity(capacity := input_capacity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:516](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L516) · [pl_mpeg.h:519](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L519)


<a id="method-capi_b246fecd1b92d4d0"></a>
## `plm_buffer_create_with_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fh` | `FILE *` | Parameter of the source C declaration. |
| `close_when_done` | `int` | Parameter of the source C declaration. |

```c
plm_buffer_t * plm_buffer_create_with_file ( FILE * fh , int close_when_done )
```

Create a buffer instance with a file handle. Pass TRUE to close_when_done to let plmpeg call fclose() on the handle when plm_destroy() is called.

**Native result:** `plm_buffer_t *`.

**Call shape:**

```lm2
video\pl_mpeg\plm_buffer_create_with_file(fh := input_fh; close_when_done := input_close_when_done)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:486](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L486) · [pl_mpeg.h:489](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L489)


<a id="method-capi_ad3db3ce5a92323d"></a>
## `plm_buffer_create_with_filename`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `const char *` | Parameter of the source C declaration. |

```c
plm_buffer_t * plm_buffer_create_with_filename ( const char * filename )
```

Create a buffer instance with a filename. Returns NULL if the file could not be opened.

**Native result:** `plm_buffer_t *`.

**Call shape:**

```lm2
video\pl_mpeg\plm_buffer_create_with_filename(filename := input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:480](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L480) · [pl_mpeg.h:483](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L483)


<a id="method-capi_d6c4353762a6f289"></a>
## `plm_buffer_create_with_memory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bytes` | `uint8_t *` | Parameter of the source C declaration. |
| `length` | `size_t` | Parameter of the source C declaration. |
| `free_when_done` | `int` | Parameter of the source C declaration. |

```c
plm_buffer_t * plm_buffer_create_with_memory ( uint8_t * bytes , size_t length , int free_when_done )
```

Create a buffer instance with a pointer to memory as source. This assumes the whole file is in memory. The bytes are not copied. Pass 1 to free_when_done to let plmpeg call free() on the pointer when plm_destroy() is called.

**Native result:** `plm_buffer_t *`.

**Call shape:**

```lm2
video\pl_mpeg\plm_buffer_create_with_memory(bytes := input_bytes; length := input_length; free_when_done := input_free_when_done)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:508](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L508) · [pl_mpeg.h:513](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L513)


<a id="method-capi_50787de5dbd19a09"></a>
## `plm_buffer_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_buffer_t *` | Parameter of the source C declaration. |

```c
void plm_buffer_destroy ( plm_buffer_t * self )
```

Destroy a buffer instance and free all data

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_buffer_destroy(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:530](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L530) · [pl_mpeg.h:532](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L532)


<a id="method-capi_c159a44fbad96ea6"></a>
## `plm_buffer_get_remaining`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_buffer_t *` | Parameter of the source C declaration. |

```c
size_t plm_buffer_get_remaining ( plm_buffer_t * self )
```

Get the number of remaining (yet unread) bytes in the buffer. This can be useful to throttle writing.

**Native result:** `size_t`.

**Call shape:**

```lm2
video\pl_mpeg\plm_buffer_get_remaining(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:569](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L569) · [pl_mpeg.h:572](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L572)


<a id="method-capi_01d9d42dce989a2a"></a>
## `plm_buffer_get_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_buffer_t *` | Parameter of the source C declaration. |

```c
size_t plm_buffer_get_size ( plm_buffer_t * self )
```

Get the total size. For files, this returns the file size. For all other types it returns the number of bytes currently in the buffer.

**Native result:** `size_t`.

**Call shape:**

```lm2
video\pl_mpeg\plm_buffer_get_size(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:563](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L563) · [pl_mpeg.h:566](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L566)


<a id="method-capi_bdce68cb95f8b864"></a>
## `plm_buffer_has_ended`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_buffer_t *` | Parameter of the source C declaration. |

```c
int plm_buffer_has_ended ( plm_buffer_t * self )
```

Get whether the read position of the buffer is at the end and no more data is expected.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_buffer_has_ended(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:575](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L575) · [pl_mpeg.h:578](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L578)


<a id="method-capi_7979f7ce9b96548a"></a>
## `plm_buffer_rewind`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_buffer_t *` | Parameter of the source C declaration. |

```c
void plm_buffer_rewind ( plm_buffer_t * self )
```

Rewind the buffer back to the beginning. When loading from a file handle, this also seeks to the beginning of the file.

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_buffer_rewind(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:557](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L557) · [pl_mpeg.h:560](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L560)


<a id="method-capi_f09a8dfede7ffa01"></a>
## `plm_buffer_set_load_callback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_buffer_t *` | Parameter of the source C declaration. |
| `fp` | `plm_buffer_load_callback` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
void plm_buffer_set_load_callback ( plm_buffer_t * self , plm_buffer_load_callback fp , void * user )
```

Set a callback that is called whenever the buffer needs more data

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_buffer_set_load_callback(self := input_self; fp := input_fp; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:552](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L552) · [pl_mpeg.h:554](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L554)


<a id="method-capi_2c9400114d09370b"></a>
## `plm_buffer_signal_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_buffer_t *` | Parameter of the source C declaration. |

```c
void plm_buffer_signal_end ( plm_buffer_t * self )
```

Mark the current byte length as the end of this buffer and signal that no more data is expected to be written to it. This function should be called just after the last plm_buffer_write(). For _with_capacity buffers, this is cleared on a plm_buffer_rewind().

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_buffer_signal_end(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:544](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L544) · [pl_mpeg.h:549](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L549)


<a id="method-capi_a488ad56c0c1531f"></a>
## `plm_buffer_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_buffer_t *` | Parameter of the source C declaration. |
| `bytes` | `uint8_t *` | Parameter of the source C declaration. |
| `length` | `size_t` | Parameter of the source C declaration. |

```c
size_t plm_buffer_write ( plm_buffer_t * self , uint8_t * bytes , size_t length )
```

Copy data into the buffer. If the data to be written is larger than the available space, the buffer will realloc() with a larger capacity. Returns the number of bytes written. This will always be the same as the passed in length, except when the buffer was created _with_memory() for which _write() is forbidden.

**Native result:** `size_t`.

**Call shape:**

```lm2
video\pl_mpeg\plm_buffer_write(self := input_self; bytes := input_bytes; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:535](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L535) · [pl_mpeg.h:541](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L541)


<a id="method-capi_2c17d8d8fba73a68"></a>
## `plm_create_with_buffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `plm_buffer_t *` | Parameter of the source C declaration. |
| `destroy_when_done` | `int` | Parameter of the source C declaration. |

```c
plm_t * plm_create_with_buffer ( plm_buffer_t * buffer , int destroy_when_done )
```

Create a plmpeg instance with a plm_buffer as source. Pass TRUE to destroy_when_done to let plmpeg call plm_buffer_destroy() on the buffer when plm_destroy() is called.

**Native result:** `plm_t *`.

**Call shape:**

```lm2
video\pl_mpeg\plm_create_with_buffer(buffer := input_buffer; destroy_when_done := input_destroy_when_done)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:287](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L287) · [pl_mpeg.h:291](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L291)


<a id="method-capi_4040ce82df5de804"></a>
## `plm_create_with_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fh` | `FILE *` | Parameter of the source C declaration. |
| `close_when_done` | `int` | Parameter of the source C declaration. |

```c
plm_t * plm_create_with_file ( FILE * fh , int close_when_done )
```

Create a plmpeg instance with a file handle. Pass TRUE to close_when_done to let plmpeg call fclose() on the handle when plm_destroy() is called.

**Native result:** `plm_t *`.

**Call shape:**

```lm2
video\pl_mpeg\plm_create_with_file(fh := input_fh; close_when_done := input_close_when_done)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:271](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L271) · [pl_mpeg.h:274](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L274)


<a id="method-capi_182ac8f25fea5e32"></a>
## `plm_create_with_filename`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `const char *` | Parameter of the source C declaration. |

```c
plm_t * plm_create_with_filename ( const char * filename )
```

Create a plmpeg instance with a filename. Returns NULL if the file could not be opened.

**Native result:** `plm_t *`.

**Call shape:**

```lm2
video\pl_mpeg\plm_create_with_filename(filename := input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:265](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L265) · [pl_mpeg.h:268](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L268)


<a id="method-capi_f42e08836ef9cf52"></a>
## `plm_create_with_memory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `bytes` | `uint8_t *` | Parameter of the source C declaration. |
| `length` | `size_t` | Parameter of the source C declaration. |
| `free_when_done` | `int` | Parameter of the source C declaration. |

```c
plm_t * plm_create_with_memory ( uint8_t * bytes , size_t length , int free_when_done )
```

**Native result:** `plm_t *`.

**Call shape:**

```lm2
video\pl_mpeg\plm_create_with_memory(bytes := input_bytes; length := input_length; free_when_done := input_free_when_done)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:284](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L284)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aa7d79717a64849e"></a>
## `plm_decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |
| `seconds` | `double` | Parameter of the source C declaration. |

```c
void plm_decode ( plm_t * self , double seconds )
```

Advance the internal timer by seconds and decode video/audio up to this time. This will call the video_decode_callback and audio_decode_callback any number of times. A frame-skip is not implemented, i.e. everything up to current time will be decoded.

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_decode(self := input_self; seconds := input_seconds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:417](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L417) · [pl_mpeg.h:422](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L422)


<a id="method-capi_1c6c3518f9407bc7"></a>
## `plm_decode_audio`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |

```c
plm_samples_t * plm_decode_audio ( plm_t * self )
```

Decode and return one audio frame. Returns NULL if no frame could be decoded (either because the source ended or data is corrupt). If you only want to decode audio, you should disable video via plm_set_video_enabled(). The returned plm_samples_t is valid until the next call to plm_decode_audio() or until plm_destroy() is called.

**Native result:** `plm_samples_t *`.

**Call shape:**

```lm2
video\pl_mpeg\plm_decode_audio(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:434](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L434) · [pl_mpeg.h:440](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L440)


<a id="method-capi_f4c6954f369e424b"></a>
## `plm_decode_video`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |

```c
plm_frame_t * plm_decode_video ( plm_t * self )
```

Decode and return one video frame. Returns NULL if no frame could be decoded (either because the source ended or data is corrupt). If you only want to decode video, you should disable audio via plm_set_audio_enabled(). The returned plm_frame_t is valid until the next call to plm_decode_video() or until plm_destroy() is called.

**Native result:** `plm_frame_t *`.

**Call shape:**

```lm2
video\pl_mpeg\plm_decode_video(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:425](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L425) · [pl_mpeg.h:431](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L431)


<a id="method-capi_f5a8a67966f42592"></a>
## `plm_demux_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `plm_buffer_t *` | Parameter of the source C declaration. |
| `destroy_when_done` | `int` | Parameter of the source C declaration. |

```c
plm_demux_t * plm_demux_create ( plm_buffer_t * buffer , int destroy_when_done )
```

Create a demuxer with a plm_buffer as source. This will also attempt to read the pack and system headers from the buffer.

**Native result:** `plm_demux_t *`.

**Call shape:**

```lm2
video\pl_mpeg\plm_demux_create(buffer := input_buffer; destroy_when_done := input_destroy_when_done)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:597](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L597) · [pl_mpeg.h:600](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L600)


<a id="method-capi_220995e7c0276685"></a>
## `plm_demux_decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_demux_t *` | Parameter of the source C declaration. |

```c
plm_packet_t * plm_demux_decode ( plm_demux_t * self )
```

Decode and return the next packet. The returned packet_t is valid until the next call to plm_demux_decode() or until the demuxer is destroyed.

**Native result:** `plm_packet_t *`.

**Call shape:**

```lm2
video\pl_mpeg\plm_demux_decode(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:664](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L664) · [pl_mpeg.h:667](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L667)


<a id="method-capi_d008ad1c504102dc"></a>
## `plm_demux_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_demux_t *` | Parameter of the source C declaration. |

```c
void plm_demux_destroy ( plm_demux_t * self )
```

Destroy a demuxer and free all data.

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_demux_destroy(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:603](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L603) · [pl_mpeg.h:605](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L605)


<a id="method-capi_31e779aa19ca91b9"></a>
## `plm_demux_get_duration`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_demux_t *` | Parameter of the source C declaration. |
| `type` | `int` | Parameter of the source C declaration. |

```c
double plm_demux_get_duration ( plm_demux_t * self , int type )
```

Get the duration for the specified packet type - i.e. the span between the the first PTS and the last PTS in the data source. This only makes sense when the underlying data source is a file or fixed memory.

**Native result:** `double`.

**Call shape:**

```lm2
video\pl_mpeg\plm_demux_get_duration(self := input_self; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:657](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L657) · [pl_mpeg.h:661](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L661)


<a id="method-capi_7c60ca4ad735e4e9"></a>
## `plm_demux_get_num_audio_streams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_demux_t *` | Parameter of the source C declaration. |

```c
int plm_demux_get_num_audio_streams ( plm_demux_t * self )
```

Returns the number of audio streams found in the system header. This will attempt to read the system header if non is present yet.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_demux_get_num_audio_streams(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:626](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L626) · [pl_mpeg.h:629](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L629)


<a id="method-capi_1a5a933363b88348"></a>
## `plm_demux_get_num_video_streams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_demux_t *` | Parameter of the source C declaration. |

```c
int plm_demux_get_num_video_streams ( plm_demux_t * self )
```

Returns the number of video streams found in the system header. This will attempt to read the system header if non is present yet.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_demux_get_num_video_streams(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:620](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L620) · [pl_mpeg.h:623](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L623)


<a id="method-capi_0daf4d70df4f7909"></a>
## `plm_demux_get_start_time`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_demux_t *` | Parameter of the source C declaration. |
| `type` | `int` | Parameter of the source C declaration. |

```c
double plm_demux_get_start_time ( plm_demux_t * self , int type )
```

Get the PTS of the first packet of this type. Returns PLM_PACKET_INVALID_TS if not packet of this packet type can be found.

**Native result:** `double`.

**Call shape:**

```lm2
video\pl_mpeg\plm_demux_get_start_time(self := input_self; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:651](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L651) · [pl_mpeg.h:654](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L654)


<a id="method-capi_9c16ce7d8175f533"></a>
## `plm_demux_has_ended`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_demux_t *` | Parameter of the source C declaration. |

```c
int plm_demux_has_ended ( plm_demux_t * self )
```

Get whether the file has ended. This will be cleared on seeking or rewind.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_demux_has_ended(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:637](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L637) · [pl_mpeg.h:639](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L639)


<a id="method-capi_0532dca61ee4c304"></a>
## `plm_demux_has_headers`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_demux_t *` | Parameter of the source C declaration. |

```c
int plm_demux_has_headers ( plm_demux_t * self )
```

Returns TRUE/FALSE whether pack and system headers have been found. This will attempt to read the headers if non are present yet.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_demux_has_headers(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:608](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L608) · [pl_mpeg.h:611](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L611)


<a id="method-capi_967b052762243906"></a>
## `plm_demux_probe`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_demux_t *` | Parameter of the source C declaration. |
| `probesize` | `size_t` | Parameter of the source C declaration. |

```c
int plm_demux_probe ( plm_demux_t * self , size_t probesize )
```

Probe the file for the actual number of video/audio streams. See plm_probe() for the details.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_demux_probe(self := input_self; probesize := input_probesize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:614](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L614) · [pl_mpeg.h:617](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L617)


<a id="method-capi_0aa69290c982a0b9"></a>
## `plm_demux_rewind`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_demux_t *` | Parameter of the source C declaration. |

```c
void plm_demux_rewind ( plm_demux_t * self )
```

Rewind the internal buffer. See plm_buffer_rewind().

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_demux_rewind(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:632](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L632) · [pl_mpeg.h:634](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L634)


<a id="method-capi_90e1f437cf511582"></a>
## `plm_demux_seek`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_demux_t *` | Parameter of the source C declaration. |
| `time` | `double` | Parameter of the source C declaration. |
| `type` | `int` | Parameter of the source C declaration. |
| `force_intra` | `int` | Parameter of the source C declaration. |

```c
plm_packet_t * plm_demux_seek ( plm_demux_t * self , double time , int type , int force_intra )
```

Seek to a packet of the specified type with a PTS just before specified time. If force_intra is TRUE, only packets containing an intra frame will be considered - this only makes sense when the type is PLM_DEMUX_PACKET_VIDEO_1. Note that the specified time is considered 0-based, regardless of the first PTS in the data source.

**Native result:** `plm_packet_t *`.

**Call shape:**

```lm2
video\pl_mpeg\plm_demux_seek(self := input_self; time := input_time; type := input_type; force_intra := input_force_intra)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:642](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L642) · [pl_mpeg.h:648](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L648)


<a id="method-capi_6922b3d0e9e7665f"></a>
## `plm_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |

```c
void plm_destroy ( plm_t * self )
```

Destroy a plmpeg instance and free all data.

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_destroy(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:294](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L294) · [pl_mpeg.h:296](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L296)


<a id="method-capi_b1002f651a6d421f"></a>
## `plm_frame_to_abgr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `frame` | `plm_frame_t *` | Parameter of the source C declaration. |
| `dest` | `uint8_t *` | Parameter of the source C declaration. |
| `stride` | `int` | Parameter of the source C declaration. |

```c
void plm_frame_to_abgr ( plm_frame_t * frame , uint8_t * dest , int stride )
```

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_frame_to_abgr(frame := input_frame; dest := input_dest; stride := input_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:752](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L752)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2855ef61a6a164ea"></a>
## `plm_frame_to_argb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `frame` | `plm_frame_t *` | Parameter of the source C declaration. |
| `dest` | `uint8_t *` | Parameter of the source C declaration. |
| `stride` | `int` | Parameter of the source C declaration. |

```c
void plm_frame_to_argb ( plm_frame_t * frame , uint8_t * dest , int stride )
```

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_frame_to_argb(frame := input_frame; dest := input_dest; stride := input_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:751](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L751)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_69a55a427504b5d9"></a>
## `plm_frame_to_bgr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `frame` | `plm_frame_t *` | Parameter of the source C declaration. |
| `dest` | `uint8_t *` | Parameter of the source C declaration. |
| `stride` | `int` | Parameter of the source C declaration. |

```c
void plm_frame_to_bgr ( plm_frame_t * frame , uint8_t * dest , int stride )
```

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_frame_to_bgr(frame := input_frame; dest := input_dest; stride := input_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:748](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L748)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5008a17da6722f8b"></a>
## `plm_frame_to_bgra`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `frame` | `plm_frame_t *` | Parameter of the source C declaration. |
| `dest` | `uint8_t *` | Parameter of the source C declaration. |
| `stride` | `int` | Parameter of the source C declaration. |

```c
void plm_frame_to_bgra ( plm_frame_t * frame , uint8_t * dest , int stride )
```

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_frame_to_bgra(frame := input_frame; dest := input_dest; stride := input_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:750](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L750)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_28c98a79871b5fe4"></a>
## `plm_frame_to_rgb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `frame` | `plm_frame_t *` | Parameter of the source C declaration. |
| `dest` | `uint8_t *` | Parameter of the source C declaration. |
| `stride` | `int` | Parameter of the source C declaration. |

```c
void plm_frame_to_rgb ( plm_frame_t * frame , uint8_t * dest , int stride )
```

Convert the YCrCb data of a frame into interleaved R G B data. The stride specifies the width in bytes of the destination buffer. I.e. the number of bytes from one line to the next. The stride must be at least (frame->width * bytes_per_pixel). The buffer pointed to by *dest must have a size of at least (stride * frame->height). Note that the alpha component of the dest buffer is always left untouched.

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_frame_to_rgb(frame := input_frame; dest := input_dest; stride := input_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:740](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L740) · [pl_mpeg.h:747](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L747)


<a id="method-capi_1da46370362eaf4c"></a>
## `plm_frame_to_rgba`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `frame` | `plm_frame_t *` | Parameter of the source C declaration. |
| `dest` | `uint8_t *` | Parameter of the source C declaration. |
| `stride` | `int` | Parameter of the source C declaration. |

```c
void plm_frame_to_rgba ( plm_frame_t * frame , uint8_t * dest , int stride )
```

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_frame_to_rgba(frame := input_frame; dest := input_dest; stride := input_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:749](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L749)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_86e01681d18ff23f"></a>
## `plm_get_audio_enabled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |

```c
int plm_get_audio_enabled ( plm_t * self )
```

Get or set whether audio decoding is enabled. Default TRUE.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_get_audio_enabled(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:346](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L346) · [pl_mpeg.h:348](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L348)


<a id="method-capi_d1cacc8d060b0758"></a>
## `plm_get_audio_lead_time`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |

```c
double plm_get_audio_lead_time ( plm_t * self )
```

Get or set the audio lead time in seconds - the time in which audio samples are decoded in advance (or behind) the video decode time. Typically this should be set to the duration of the buffer of the audio API that you use for output. E.g. for SDL2: (SDL_AudioSpec.samples / samplerate)

**Native result:** `double`.

**Call shape:**

```lm2
video\pl_mpeg\plm_get_audio_lead_time(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:367](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L367) · [pl_mpeg.h:372](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L372)


<a id="method-capi_aee552ab05c45083"></a>
## `plm_get_duration`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |

```c
double plm_get_duration ( plm_t * self )
```

Get the video duration of the underlying source in seconds.

**Native result:** `double`.

**Call shape:**

```lm2
video\pl_mpeg\plm_get_duration(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:381](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L381) · [pl_mpeg.h:383](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L383)


<a id="method-capi_e102b3d5fc5245b0"></a>
## `plm_get_framerate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |

```c
double plm_get_framerate ( plm_t * self )
```

Get the framerate of the video stream in frames per second.

**Native result:** `double`.

**Call shape:**

```lm2
video\pl_mpeg\plm_get_framerate(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:341](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L341) · [pl_mpeg.h:343](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L343)


<a id="method-capi_28bb0608cd62b4c5"></a>
## `plm_get_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |

```c
int plm_get_height ( plm_t * self )
```

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_get_height(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:337](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L337)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_86da7d4d60042602"></a>
## `plm_get_loop`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |

```c
int plm_get_loop ( plm_t * self )
```

Get or set looping. Default FALSE.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_get_loop(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:391](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L391) · [pl_mpeg.h:393](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L393)


<a id="method-capi_860b1a429f673c19"></a>
## `plm_get_num_audio_streams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |

```c
int plm_get_num_audio_streams ( plm_t * self )
```

Get the number of audio streams (0--4) reported in the system header.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_get_num_audio_streams(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:352](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L352) · [pl_mpeg.h:354](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L354)


<a id="method-capi_ffb63fc99d8ef8fa"></a>
## `plm_get_num_video_streams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |

```c
int plm_get_num_video_streams ( plm_t * self )
```

Get the number of video streams (0--1) reported in the system header.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_get_num_video_streams(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:329](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L329) · [pl_mpeg.h:331](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L331)


<a id="method-capi_90f78347d7f64958"></a>
## `plm_get_pixel_aspect_ratio`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |

```c
double plm_get_pixel_aspect_ratio ( plm_t * self )
```

**Native result:** `double`.

**Call shape:**

```lm2
video\pl_mpeg\plm_get_pixel_aspect_ratio(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:338](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L338)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_785bb36ad875df54"></a>
## `plm_get_samplerate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |

```c
int plm_get_samplerate ( plm_t * self )
```

Get the samplerate of the audio stream in samples per second.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_get_samplerate(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:362](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L362) · [pl_mpeg.h:364](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L364)


<a id="method-capi_872744fe18a24380"></a>
## `plm_get_time`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |

```c
double plm_get_time ( plm_t * self )
```

Get the current internal time in seconds.

**Native result:** `double`.

**Call shape:**

```lm2
video\pl_mpeg\plm_get_time(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:376](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L376) · [pl_mpeg.h:378](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L378)


<a id="method-capi_f52200e7db50ceb2"></a>
## `plm_get_video_enabled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |

```c
int plm_get_video_enabled ( plm_t * self )
```

Get or set whether video decoding is enabled. Default TRUE.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_get_video_enabled(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:323](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L323) · [pl_mpeg.h:325](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L325)


<a id="method-capi_8f743c3fad5bb492"></a>
## `plm_get_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |

```c
int plm_get_width ( plm_t * self )
```

Get the display width/height of the video stream.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_get_width(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:334](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L334) · [pl_mpeg.h:336](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L336)


<a id="method-capi_e77be6bab6615cb1"></a>
## `plm_has_ended`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |

```c
int plm_has_ended ( plm_t * self )
```

Get whether the file has ended. If looping is enabled, this will always return FALSE.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_has_ended(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:397](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L397) · [pl_mpeg.h:400](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L400)


<a id="method-capi_c1b3a46a4f36eec3"></a>
## `plm_has_headers`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |

```c
int plm_has_headers ( plm_t * self )
```

Get whether we have headers on all available streams and we can report the number of video/audio streams, video dimensions, framerate and audio samplerate. This returns FALSE if the file is not an MPEG-PS file or - when not using a file as source - when not enough data is available yet.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_has_headers(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:299](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L299) · [pl_mpeg.h:305](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L305)


<a id="method-capi_7bc68a7c90d49306"></a>
## `plm_probe`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |
| `probesize` | `size_t` | Parameter of the source C declaration. |

```c
int plm_probe ( plm_t * self , size_t probesize )
```

Probe the MPEG-PS data to find the actual number of video and audio streams within the buffer. For certain files (e.g. VideoCD) this can be more accurate than just reading the number of streams from the headers. This should only be used when the underlying plm_buffer is seekable, i.e. for files, fixed memory buffers or _for_appending buffers. If used with dynamic memory buffers it will skip decoding the probesize! The necessary probesize is dependent on the files you expect to read. Usually a few hundred KB should be enough to find all streams. Use plm_get_num_{audio|video}_streams() afterwards to get the number of streams in the file. Returns TRUE if any streams were found within the probesize.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_probe(self := input_self; probesize := input_probesize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:308](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L308) · [pl_mpeg.h:320](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L320)


<a id="method-capi_f1c5281c45eeb337"></a>
## `plm_rewind`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |

```c
void plm_rewind ( plm_t * self )
```

Rewind all buffers back to the beginning.

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_rewind(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:386](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L386) · [pl_mpeg.h:388](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L388)


<a id="method-capi_f2ba0036b618aae1"></a>
## `plm_seek`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |
| `time` | `double` | Parameter of the source C declaration. |
| `seek_exact` | `int` | Parameter of the source C declaration. |

```c
int plm_seek ( plm_t * self , double time , int seek_exact )
```

Seek to the specified time, clamped between 0 -- duration. This can only be used when the underlying plm_buffer is seekable, i.e. for files, fixed memory buffers or _for_appending buffers. If seek_exact is TRUE this will seek to the exact time, otherwise it will seek to the last intra frame just before the desired time. Exact seeking can be slow, because all frames up to the seeked one have to be decoded on top of the previous intra frame. If seeking succeeds, this function will call the video_decode_callback exactly once with the target frame. If audio is enabled, it will also call the audio_decode_callback any number of times, until the audio_lead_time is satisfied. Returns TRUE if seeking succeeded or FALSE if no frame could be found.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_seek(self := input_self; time := input_time; seek_exact := input_seek_exact)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:443](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L443) · [pl_mpeg.h:456](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L456)


<a id="method-capi_14d9f1531c40c96c"></a>
## `plm_seek_frame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |
| `time` | `double` | Parameter of the source C declaration. |
| `seek_exact` | `int` | Parameter of the source C declaration. |

```c
plm_frame_t * plm_seek_frame ( plm_t * self , double time , int seek_exact )
```

Similar to plm_seek(), but will not call the video_decode_callback, audio_decode_callback or make any attempts to sync audio. Returns the found frame or NULL if no frame could be found.

**Native result:** `plm_frame_t *`.

**Call shape:**

```lm2
video\pl_mpeg\plm_seek_frame(self := input_self; time := input_time; seek_exact := input_seek_exact)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:459](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L459) · [pl_mpeg.h:463](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L463)


<a id="method-capi_977bdad319c83b6b"></a>
## `plm_set_audio_decode_callback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |
| `fp` | `plm_audio_decode_callback` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
void plm_set_audio_decode_callback ( plm_t * self , plm_audio_decode_callback fp , void * user )
```

Set the callback for decoded audio samples used with plm_decode(). If no callback is set, audio data will be ignored and not be decoded. The *user Parameter will be passed to your callback.

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_set_audio_decode_callback(self := input_self; fp := input_fp; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:410](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L410) · [pl_mpeg.h:414](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L414)


<a id="method-capi_1c202554890cedfe"></a>
## `plm_set_audio_enabled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |
| `enabled` | `int` | Parameter of the source C declaration. |

```c
void plm_set_audio_enabled ( plm_t * self , int enabled )
```

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_set_audio_enabled(self := input_self; enabled := input_enabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:349](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L349)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e2adb93da36f5a9c"></a>
## `plm_set_audio_lead_time`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |
| `lead_time` | `double` | Parameter of the source C declaration. |

```c
void plm_set_audio_lead_time ( plm_t * self , double lead_time )
```

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_set_audio_lead_time(self := input_self; lead_time := input_lead_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:373](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L373)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_863a59573d2ce816"></a>
## `plm_set_audio_stream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |
| `stream_index` | `int` | Parameter of the source C declaration. |

```c
void plm_set_audio_stream ( plm_t * self , int stream_index )
```

Set the desired audio stream (0--3). Default 0.

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_set_audio_stream(self := input_self; stream_index := input_stream_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:357](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L357) · [pl_mpeg.h:359](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L359)


<a id="method-capi_6244fb58bb4df129"></a>
## `plm_set_loop`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |
| `loop` | `int` | Parameter of the source C declaration. |

```c
void plm_set_loop ( plm_t * self , int loop )
```

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_set_loop(self := input_self; loop := input_loop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:394](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L394)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f3f3fd7d4a3f17e4"></a>
## `plm_set_video_decode_callback`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |
| `fp` | `plm_video_decode_callback` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
void plm_set_video_decode_callback ( plm_t * self , plm_video_decode_callback fp , void * user )
```

Set the callback for decoded video frames used with plm_decode(). If no callback is set, video data will be ignored and not be decoded. The *user Parameter will be passed to your callback.

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_set_video_decode_callback(self := input_self; fp := input_fp; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:403](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L403) · [pl_mpeg.h:407](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L407)


<a id="method-capi_ae210cf1c115cc84"></a>
## `plm_set_video_enabled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_t *` | Parameter of the source C declaration. |
| `enabled` | `int` | Parameter of the source C declaration. |

```c
void plm_set_video_enabled ( plm_t * self , int enabled )
```

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_set_video_enabled(self := input_self; enabled := input_enabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:326](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L326)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f49d2556caf8a110"></a>
## `plm_video_create_with_buffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `plm_buffer_t *` | Parameter of the source C declaration. |
| `destroy_when_done` | `int` | Parameter of the source C declaration. |

```c
plm_video_t * plm_video_create_with_buffer ( plm_buffer_t * buffer , int destroy_when_done )
```

----------------------------------------------------------------------------- plm_video public API Decode MPEG1 Video ("mpeg1") data into raw YCrCb frames

Create a video decoder with a plm_buffer as source.

**Native result:** `plm_video_t *`.

**Call shape:**

```lm2
video\pl_mpeg\plm_video_create_with_buffer(buffer := input_buffer; destroy_when_done := input_destroy_when_done)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:671](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L671) · [pl_mpeg.h:678](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L678)


<a id="method-capi_290974573333634c"></a>
## `plm_video_decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_video_t *` | Parameter of the source C declaration. |

```c
plm_frame_t * plm_video_decode ( plm_video_t * self )
```

Decode and return one frame of video and advance the internal time by 1/framerate seconds. The returned frame_t is valid until the next call of plm_video_decode() or until the video decoder is destroyed.

**Native result:** `plm_frame_t *`.

**Call shape:**

```lm2
video\pl_mpeg\plm_video_decode(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:733](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L733) · [pl_mpeg.h:737](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L737)


<a id="method-capi_82a6cf1cf026f9fe"></a>
## `plm_video_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_video_t *` | Parameter of the source C declaration. |

```c
void plm_video_destroy ( plm_video_t * self )
```

Destroy a video decoder and free all data.

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_video_destroy(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:681](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L681) · [pl_mpeg.h:683](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L683)


<a id="method-capi_750e93cb9e6d0a73"></a>
## `plm_video_get_framerate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_video_t *` | Parameter of the source C declaration. |

```c
double plm_video_get_framerate ( plm_video_t * self )
```

Get the framerate in frames per second.

**Native result:** `double`.

**Call shape:**

```lm2
video\pl_mpeg\plm_video_get_framerate(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:692](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L692) · [pl_mpeg.h:694](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L694)


<a id="method-capi_5b181c63126b1116"></a>
## `plm_video_get_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_video_t *` | Parameter of the source C declaration. |

```c
int plm_video_get_height ( plm_video_t * self )
```

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_video_get_height(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:701](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L701)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_11c894d27c3636c3"></a>
## `plm_video_get_pixel_aspect_ratio`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_video_t *` | Parameter of the source C declaration. |

```c
double plm_video_get_pixel_aspect_ratio ( plm_video_t * self )
```

**Native result:** `double`.

**Call shape:**

```lm2
video\pl_mpeg\plm_video_get_pixel_aspect_ratio(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:695](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L695)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c368a65c09b02a93"></a>
## `plm_video_get_time`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_video_t *` | Parameter of the source C declaration. |

```c
double plm_video_get_time ( plm_video_t * self )
```

Get the current internal time in seconds.

**Native result:** `double`.

**Call shape:**

```lm2
video\pl_mpeg\plm_video_get_time(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:711](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L711) · [pl_mpeg.h:713](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L713)


<a id="method-capi_5e7281fc5dd157e1"></a>
## `plm_video_get_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_video_t *` | Parameter of the source C declaration. |

```c
int plm_video_get_width ( plm_video_t * self )
```

Get the display width/height.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_video_get_width(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:698](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L698) · [pl_mpeg.h:700](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L700)


<a id="method-capi_dd869313f41fc605"></a>
## `plm_video_has_ended`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_video_t *` | Parameter of the source C declaration. |

```c
int plm_video_has_ended ( plm_video_t * self )
```

Get whether the file has ended. This will be cleared on rewind.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_video_has_ended(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:728](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L728) · [pl_mpeg.h:730](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L730)


<a id="method-capi_2ce0c28e8a03479c"></a>
## `plm_video_has_header`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_video_t *` | Parameter of the source C declaration. |

```c
int plm_video_has_header ( plm_video_t * self )
```

Get whether a sequence header was found and we can accurately report on dimensions and framerate.

**Native result:** `int`.

**Call shape:**

```lm2
video\pl_mpeg\plm_video_has_header(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:686](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L686) · [pl_mpeg.h:689](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L689)


<a id="method-capi_42fd88dd5c232240"></a>
## `plm_video_rewind`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_video_t *` | Parameter of the source C declaration. |

```c
void plm_video_rewind ( plm_video_t * self )
```

Rewind the internal buffer. See plm_buffer_rewind().

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_video_rewind(self := input_self)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:723](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L723) · [pl_mpeg.h:725](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L725)


<a id="method-capi_ef8a04937f5a9069"></a>
## `plm_video_set_no_delay`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_video_t *` | Parameter of the source C declaration. |
| `no_delay` | `int` | Parameter of the source C declaration. |

```c
void plm_video_set_no_delay ( plm_video_t * self , int no_delay )
```

Set "no delay" mode. When enabled, the decoder assumes that the video does *not* contain any B-Frames. This is useful for reducing lag when streaming. The default is FALSE.

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_video_set_no_delay(self := input_self; no_delay := input_no_delay)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:704](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L704) · [pl_mpeg.h:708](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L708)


<a id="method-capi_564dbdba3f98aa0b"></a>
## `plm_video_set_time`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `self` | `plm_video_t *` | Parameter of the source C declaration. |
| `time` | `double` | Parameter of the source C declaration. |

```c
void plm_video_set_time ( plm_video_t * self , double time )
```

Set the current internal time in seconds. This is only useful when you manipulate the underlying video buffer and want to enforce a correct timestamps.

**Native result:** `void`.

**Call shape:**

```lm2
video\pl_mpeg\plm_video_set_time(self := input_self; time := input_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pl_mpeg.h:716](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L716) · [pl_mpeg.h:720](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L720)
