# media:dr_mp3 — method reference

Pinned source version: `0.7.5`. License: Unlicense OR MIT-0.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_ffb82c47e638cc0a"></a>
## `drmp3_bind_seek_table`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pMP3` | `drmp3 *` | Parameter of the source C declaration. |
| `seekPointCount` | `drmp3_uint32` | Parameter of the source C declaration. |
| `pSeekPoints` | `drmp3_seek_point *` | Parameter of the source C declaration. |

```c
DRMP3_API drmp3_bool32 drmp3_bind_seek_table ( drmp3 * pMP3 , drmp3_uint32 seekPointCount , drmp3_seek_point * pSeekPoints )
```

Binds a seek table to the decoder.

This does _not_ make a copy of pSeekPoints - it only references it. It is up to the application to ensure this
remains valid while it is bound to the decoder.

Use drmp3_calculate_seek_points() to calculate the seek points.

**Native result:** `drmp3_bool32`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_bind_seek_table(pMP3 := input_pMP3; seekPointCount := input_seekPointCount; pSeekPoints := input_pSeekPoints)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:544](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L544) · [dr_mp3.h:552](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L552)


<a id="method-capi_02b6cd57bf5d28c2"></a>
## `drmp3_calculate_seek_points`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pMP3` | `drmp3 *` | Parameter of the source C declaration. |
| `pSeekPointCount` | `drmp3_uint32 *` | Parameter of the source C declaration. |
| `pSeekPoints` | `drmp3_seek_point *` | Parameter of the source C declaration. |

```c
DRMP3_API drmp3_bool32 drmp3_calculate_seek_points ( drmp3 * pMP3 , drmp3_uint32 * pSeekPointCount , drmp3_seek_point * pSeekPoints )
```

Calculates the seekpoints based on PCM frames. This is slow.

pSeekpoint count is a pointer to a uint32 containing the seekpoint count. On input it contains the desired count.
On output it contains the actual count. The reason for this design is that the client may request too many
seekpoints, in which case dr_mp3 will return a corrected count.

Note that seektable seeking is not quite sample exact when the MP3 stream contains inconsistent sample rates.

**Native result:** `drmp3_bool32`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_calculate_seek_points(pMP3 := input_pMP3; pSeekPointCount := input_pSeekPointCount; pSeekPoints := input_pSeekPoints)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:533](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L533) · [dr_mp3.h:542](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L542)


<a id="method-capi_dca02f86a9ac18f9"></a>
## `drmp3_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `void *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRMP3_API void drmp3_free ( void * p , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

Frees any memory that was allocated by a public drmp3 API.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_free(p := input_p; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:578](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L578) · [dr_mp3.h:581](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L581)


<a id="method-capi_5b23779478a1ccfb"></a>
## `drmp3_get_mp3_and_pcm_frame_count`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pMP3` | `drmp3 *` | Parameter of the source C declaration. |
| `pMP3FrameCount` | `drmp3_uint64 *` | Parameter of the source C declaration. |
| `pPCMFrameCount` | `drmp3_uint64 *` | Parameter of the source C declaration. |

```c
DRMP3_API drmp3_bool32 drmp3_get_mp3_and_pcm_frame_count ( drmp3 * pMP3 , drmp3_uint64 * pMP3FrameCount , drmp3_uint64 * pPCMFrameCount )
```

Calculates the total number of MP3 and PCM frames in the MP3 stream. Cannot be used for infinite streams such as internet radio. Runs in linear time. Returns 0 on error.

This is equivalent to calling drmp3_get_mp3_frame_count() and drmp3_get_pcm_frame_count() except that it's more efficient.

**Native result:** `drmp3_bool32`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_get_mp3_and_pcm_frame_count(pMP3 := input_pMP3; pMP3FrameCount := input_pMP3FrameCount; pPCMFrameCount := input_pPCMFrameCount)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:525](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L525) · [dr_mp3.h:531](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L531)


<a id="method-capi_3af2fcdadc405762"></a>
## `drmp3_get_mp3_frame_count`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pMP3` | `drmp3 *` | Parameter of the source C declaration. |

```c
DRMP3_API drmp3_uint64 drmp3_get_mp3_frame_count ( drmp3 * pMP3 )
```

Calculates the total number of MP3 frames in the MP3 stream. Cannot be used for infinite streams such as internet radio. Runs in linear time. Returns 0 on error.

**Native result:** `drmp3_uint64`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_get_mp3_frame_count(pMP3 := input_pMP3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:519](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L519) · [dr_mp3.h:523](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L523)


<a id="method-capi_d184673810071299"></a>
## `drmp3_get_pcm_frame_count`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pMP3` | `drmp3 *` | Parameter of the source C declaration. |

```c
DRMP3_API drmp3_uint64 drmp3_get_pcm_frame_count ( drmp3 * pMP3 )
```

Calculates the total number of PCM frames in the MP3 stream. Cannot be used for infinite streams such as internet radio. Should be considered a hint. Unreliable for malformed streams. Runs in linear time. Returns 0 on error.

**Native result:** `drmp3_uint64`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_get_pcm_frame_count(pMP3 := input_pMP3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:513](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L513) · [dr_mp3.h:517](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L517)


<a id="method-capi_e085bfdfad662f72"></a>
## `drmp3_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pMP3` | `drmp3 *` | Parameter of the source C declaration. |
| `onRead` | `drmp3_read_proc` | Parameter of the source C declaration. |
| `onSeek` | `drmp3_seek_proc` | Parameter of the source C declaration. |
| `onTell` | `drmp3_tell_proc` | Parameter of the source C declaration. |
| `onMeta` | `drmp3_meta_proc` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRMP3_API drmp3_bool32 drmp3_init ( drmp3 * pMP3 , drmp3_read_proc onRead , drmp3_seek_proc onSeek , drmp3_tell_proc onTell , drmp3_meta_proc onMeta , void * pUserData , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

Initializes an MP3 decoder.

onRead    [in]           The function to call when data needs to be read from the client.
onSeek    [in]           The function to call when the read position of the client data needs to move.
onTell    [in]           The function to call when the read position of the client data needs to be retrieved.
pUserData [in, optional] A pointer to application defined data that will be passed to onRead and onSeek.

Returns true if successful; false otherwise.

Close the loader with drmp3_uninit().

See also: drmp3_init_file(), drmp3_init_memory(), drmp3_uninit()

**Native result:** `drmp3_bool32`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_init(pMP3 := input_pMP3; onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; onMeta := input_onMeta; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:445](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L445) · [dr_mp3.h:459](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L459)


<a id="method-capi_4e5b4cd0e49f2b71"></a>
## `drmp3_init_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pMP3` | `drmp3 *` | Parameter of the source C declaration. |
| `pFilePath` | `const char *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRMP3_API drmp3_bool32 drmp3_init_file ( drmp3 * pMP3 , const char * pFilePath , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_bool32`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_init_file(pMP3 := input_pMP3; pFilePath := input_pFilePath; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:483](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L483)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e2badf4fd026a58a"></a>
## `drmp3_init_file_w`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pMP3` | `drmp3 *` | Parameter of the source C declaration. |
| `pFilePath` | `const wchar_t *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRMP3_API drmp3_bool32 drmp3_init_file_w ( drmp3 * pMP3 , const wchar_t * pFilePath , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_bool32`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_init_file_w(pMP3 := input_pMP3; pFilePath := input_pFilePath; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:484](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L484)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3c59bd94c51fe71e"></a>
## `drmp3_init_file_with_metadata`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pMP3` | `drmp3 *` | Parameter of the source C declaration. |
| `pFilePath` | `const char *` | Parameter of the source C declaration. |
| `onMeta` | `drmp3_meta_proc` | Parameter of the source C declaration. |
| `pUserDataMeta` | `void *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRMP3_API drmp3_bool32 drmp3_init_file_with_metadata ( drmp3 * pMP3 , const char * pFilePath , drmp3_meta_proc onMeta , void * pUserDataMeta , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

Initializes an MP3 decoder from a file.

This holds the internal FILE object until drmp3_uninit() is called. Keep this in mind if you're caching drmp3
objects because the operating system may restrict the number of file handles an application can have open at
any given time.

**Native result:** `drmp3_bool32`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_init_file_with_metadata(pMP3 := input_pMP3; pFilePath := input_pFilePath; onMeta := input_onMeta; pUserDataMeta := input_pUserDataMeta; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:473](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L473) · [dr_mp3.h:480](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L480)


<a id="method-capi_f2e026c539af0c54"></a>
## `drmp3_init_file_with_metadata_w`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pMP3` | `drmp3 *` | Parameter of the source C declaration. |
| `pFilePath` | `const wchar_t *` | Parameter of the source C declaration. |
| `onMeta` | `drmp3_meta_proc` | Parameter of the source C declaration. |
| `pUserDataMeta` | `void *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRMP3_API drmp3_bool32 drmp3_init_file_with_metadata_w ( drmp3 * pMP3 , const wchar_t * pFilePath , drmp3_meta_proc onMeta , void * pUserDataMeta , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_bool32`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_init_file_with_metadata_w(pMP3 := input_pMP3; pFilePath := input_pFilePath; onMeta := input_onMeta; pUserDataMeta := input_pUserDataMeta; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:481](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L481)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_71510c3f6821670c"></a>
## `drmp3_init_memory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pMP3` | `drmp3 *` | Parameter of the source C declaration. |
| `pData` | `const void *` | Parameter of the source C declaration. |
| `dataSize` | `size_t` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRMP3_API drmp3_bool32 drmp3_init_memory ( drmp3 * pMP3 , const void * pData , size_t dataSize , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_bool32`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_init_memory(pMP3 := input_pMP3; pData := input_pData; dataSize := input_dataSize; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:470](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L470)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dbbf5f7627f74072"></a>
## `drmp3_init_memory_with_metadata`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pMP3` | `drmp3 *` | Parameter of the source C declaration. |
| `pData` | `const void *` | Parameter of the source C declaration. |
| `dataSize` | `size_t` | Parameter of the source C declaration. |
| `onMeta` | `drmp3_meta_proc` | Parameter of the source C declaration. |
| `pUserDataMeta` | `void *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRMP3_API drmp3_bool32 drmp3_init_memory_with_metadata ( drmp3 * pMP3 , const void * pData , size_t dataSize , drmp3_meta_proc onMeta , void * pUserDataMeta , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

Initializes an MP3 decoder from a block of memory.

This does not create a copy of the data. It is up to the application to ensure the buffer remains valid for
the lifetime of the drmp3 object.

The buffer should contain the contents of the entire MP3 file.

**Native result:** `drmp3_bool32`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_init_memory_with_metadata(pMP3 := input_pMP3; pData := input_pData; dataSize := input_dataSize; onMeta := input_onMeta; pUserDataMeta := input_pUserDataMeta; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:461](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L461) · [dr_mp3.h:469](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L469)


<a id="method-capi_72b8288581f542a9"></a>
## `drmp3_malloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sz` | `size_t` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRMP3_API void * drmp3_malloc ( size_t sz , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

Allocates a block of memory on the heap.

**Native result:** `void *`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_malloc(sz := input_sz; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:573](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L573) · [dr_mp3.h:576](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L576)


<a id="method-capi_a73287fd983ed9d4"></a>
## `drmp3_open_and_read_pcm_frames_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `onRead` | `drmp3_read_proc` | Parameter of the source C declaration. |
| `onSeek` | `drmp3_seek_proc` | Parameter of the source C declaration. |
| `onTell` | `drmp3_tell_proc` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `pConfig` | `drmp3_config *` | Parameter of the source C declaration. |
| `pTotalFrameCount` | `drmp3_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRMP3_API float * drmp3_open_and_read_pcm_frames_f32 ( drmp3_read_proc onRead , drmp3_seek_proc onSeek , drmp3_tell_proc onTell , void * pUserData , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

Opens an decodes an entire MP3 stream as a single operation.

On output pConfig will receive the channel count and sample rate of the stream.

Free the returned pointer with drmp3_free().

**Native result:** `float *`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_open_and_read_pcm_frames_f32(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; pConfig := input_pConfig; pTotalFrameCount := input_pTotalFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:555](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L555) · [dr_mp3.h:562](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L562)


<a id="method-capi_467d2b60e547912c"></a>
## `drmp3_open_and_read_pcm_frames_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `onRead` | `drmp3_read_proc` | Parameter of the source C declaration. |
| `onSeek` | `drmp3_seek_proc` | Parameter of the source C declaration. |
| `onTell` | `drmp3_tell_proc` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `pConfig` | `drmp3_config *` | Parameter of the source C declaration. |
| `pTotalFrameCount` | `drmp3_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRMP3_API drmp3_int16 * drmp3_open_and_read_pcm_frames_s16 ( drmp3_read_proc onRead , drmp3_seek_proc onSeek , drmp3_tell_proc onTell , void * pUserData , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_int16 *`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_open_and_read_pcm_frames_s16(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; pConfig := input_pConfig; pTotalFrameCount := input_pTotalFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:563](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L563)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3b890ca4e6169b3e"></a>
## `drmp3_open_file_and_read_pcm_frames_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filePath` | `const char *` | Parameter of the source C declaration. |
| `pConfig` | `drmp3_config *` | Parameter of the source C declaration. |
| `pTotalFrameCount` | `drmp3_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRMP3_API float * drmp3_open_file_and_read_pcm_frames_f32 ( const char * filePath , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_open_file_and_read_pcm_frames_f32(filePath := input_filePath; pConfig := input_pConfig; pTotalFrameCount := input_pTotalFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:569](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L569)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fb5ea65dcbaa74b6"></a>
## `drmp3_open_file_and_read_pcm_frames_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filePath` | `const char *` | Parameter of the source C declaration. |
| `pConfig` | `drmp3_config *` | Parameter of the source C declaration. |
| `pTotalFrameCount` | `drmp3_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRMP3_API drmp3_int16 * drmp3_open_file_and_read_pcm_frames_s16 ( const char * filePath , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_int16 *`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_open_file_and_read_pcm_frames_s16(filePath := input_filePath; pConfig := input_pConfig; pTotalFrameCount := input_pTotalFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:570](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L570)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_96123dd58c6e46f8"></a>
## `drmp3_open_memory_and_read_pcm_frames_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pData` | `const void *` | Parameter of the source C declaration. |
| `dataSize` | `size_t` | Parameter of the source C declaration. |
| `pConfig` | `drmp3_config *` | Parameter of the source C declaration. |
| `pTotalFrameCount` | `drmp3_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRMP3_API float * drmp3_open_memory_and_read_pcm_frames_f32 ( const void * pData , size_t dataSize , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `float *`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_open_memory_and_read_pcm_frames_f32(pData := input_pData; dataSize := input_dataSize; pConfig := input_pConfig; pTotalFrameCount := input_pTotalFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:565](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L565)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6f5de296d84f8864"></a>
## `drmp3_open_memory_and_read_pcm_frames_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pData` | `const void *` | Parameter of the source C declaration. |
| `dataSize` | `size_t` | Parameter of the source C declaration. |
| `pConfig` | `drmp3_config *` | Parameter of the source C declaration. |
| `pTotalFrameCount` | `drmp3_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drmp3_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRMP3_API drmp3_int16 * drmp3_open_memory_and_read_pcm_frames_s16 ( const void * pData , size_t dataSize , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drmp3_int16 *`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_open_memory_and_read_pcm_frames_s16(pData := input_pData; dataSize := input_dataSize; pConfig := input_pConfig; pTotalFrameCount := input_pTotalFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:566](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L566)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fceecda4040169b4"></a>
## `drmp3_read_pcm_frames_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pMP3` | `drmp3 *` | Parameter of the source C declaration. |
| `framesToRead` | `drmp3_uint64` | Parameter of the source C declaration. |
| `pBufferOut` | `float *` | Parameter of the source C declaration. |

```c
DRMP3_API drmp3_uint64 drmp3_read_pcm_frames_f32 ( drmp3 * pMP3 , drmp3_uint64 framesToRead , float * pBufferOut )
```

Reads PCM frames as interleaved 32-bit IEEE floating point PCM.

Note that framesToRead specifies the number of PCM frames to read, _not_ the number of MP3 frames.

**Native result:** `drmp3_uint64`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_read_pcm_frames_f32(pMP3 := input_pMP3; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:492](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L492) · [dr_mp3.h:497](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L497)


<a id="method-capi_3ebdcf0c906fed1a"></a>
## `drmp3_read_pcm_frames_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pMP3` | `drmp3 *` | Parameter of the source C declaration. |
| `framesToRead` | `drmp3_uint64` | Parameter of the source C declaration. |
| `pBufferOut` | `drmp3_int16 *` | Parameter of the source C declaration. |

```c
DRMP3_API drmp3_uint64 drmp3_read_pcm_frames_s16 ( drmp3 * pMP3 , drmp3_uint64 framesToRead , drmp3_int16 * pBufferOut )
```

Reads PCM frames as interleaved signed 16-bit integer PCM.

Note that framesToRead specifies the number of PCM frames to read, _not_ the number of MP3 frames.

**Native result:** `drmp3_uint64`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_read_pcm_frames_s16(pMP3 := input_pMP3; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:499](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L499) · [dr_mp3.h:504](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L504)


<a id="method-capi_1b35f3dee35d54f1"></a>
## `drmp3_seek_to_pcm_frame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pMP3` | `drmp3 *` | Parameter of the source C declaration. |
| `frameIndex` | `drmp3_uint64` | Parameter of the source C declaration. |

```c
DRMP3_API drmp3_bool32 drmp3_seek_to_pcm_frame ( drmp3 * pMP3 , drmp3_uint64 frameIndex )
```

Seeks to a specific frame.

Note that this is _not_ an MP3 frame, but rather a PCM frame.

**Native result:** `drmp3_bool32`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_seek_to_pcm_frame(pMP3 := input_pMP3; frameIndex := input_frameIndex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:506](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L506) · [dr_mp3.h:511](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L511)


<a id="method-capi_a101fa4df106c49e"></a>
## `drmp3_uninit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pMP3` | `drmp3 *` | Parameter of the source C declaration. |

```c
DRMP3_API void drmp3_uninit ( drmp3 * pMP3 )
```

Uninitializes an MP3 decoder.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_uninit(pMP3 := input_pMP3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:487](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L487) · [dr_mp3.h:490](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L490)


<a id="method-capi_9d5683221e476793"></a>
## `drmp3_version`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pMajor` | `drmp3_uint32 *` | Parameter of the source C declaration. |
| `pMinor` | `drmp3_uint32 *` | Parameter of the source C declaration. |
| `pRevision` | `drmp3_uint32 *` | Parameter of the source C declaration. |

```c
DRMP3_API void drmp3_version ( drmp3_uint32 * pMajor , drmp3_uint32 * pMinor , drmp3_uint32 * pRevision )
```

End Inline

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_version(pMajor := input_pMajor; pMinor := input_pMinor; pRevision := input_pRevision)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:238](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L238) · [dr_mp3.h:241](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L241)


<a id="method-capi_03e76879a2152b91"></a>
## `drmp3_version_string`

### Arguments

No arguments.

```c
DRMP3_API const char * drmp3_version_string ( void )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3_version_string()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dr_mp3.h:242](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L242)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_decf731eafcbadf0"></a>
## `drmp3dec_decode_frame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `drmp3dec *` | Parameter of the source C declaration. |
| `mp3` | `const drmp3_uint8 *` | Parameter of the source C declaration. |
| `mp3_bytes` | `int` | Parameter of the source C declaration. |
| `pcm` | `void *` | Parameter of the source C declaration. |
| `info` | `drmp3dec_frame_info *` | Parameter of the source C declaration. |

```c
DRMP3_API int drmp3dec_decode_frame ( drmp3dec * dec , const drmp3_uint8 * mp3 , int mp3_bytes , void * pcm , drmp3dec_frame_info * info )
```

Reads a frame from a low level decoder.

**Native result:** `int`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3dec_decode_frame(dec := input_dec; mp3 := input_mp3; mp3_bytes := input_mp3_bytes; pcm := input_pcm; info := input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:308](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L308) · [dr_mp3.h:309](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L309)


<a id="method-capi_bca8f284b0f812cd"></a>
## `drmp3dec_f32_to_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `in` | `const float *` | Parameter of the source C declaration. |
| `out` | `drmp3_int16 *` | Parameter of the source C declaration. |
| `num_samples` | `size_t` | Parameter of the source C declaration. |

```c
DRMP3_API void drmp3dec_f32_to_s16 ( const float * in , drmp3_int16 * out , size_t num_samples )
```

Helper for converting between f32 and s16.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3dec_f32_to_s16(in := input_in; out := input_out; num_samples := input_num_samples)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:311](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L311) · [dr_mp3.h:312](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L312)


<a id="method-capi_bd4b77ae672c761d"></a>
## `drmp3dec_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `drmp3dec *` | Parameter of the source C declaration. |

```c
DRMP3_API void drmp3dec_init ( drmp3dec * dec )
```

Initializes a low level decoder.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_mp3\drmp3dec_init(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_mp3.h:305](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L305) · [dr_mp3.h:306](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_mp3.h#L306)
