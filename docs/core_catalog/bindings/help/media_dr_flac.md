# media:dr_flac — method reference

Pinned source version: `0.13.5`. License: Unlicense OR MIT-0.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_fd74c21c47a41fe2"></a>
## `drflac_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pFlac` | `drflac *` | Parameter of the source C declaration. |

```c
DRFLAC_API void drflac_close ( drflac * pFlac )
```

Closes the given FLAC decoder.

Parameters
----------
pFlac (in)
The decoder to close.

Remarks
-------
This will destroy the decoder object.

See Also
--------
drflac_open()
drflac_open_with_metadata()
drflac_open_file()
drflac_open_file_w()
drflac_open_file_with_metadata()
drflac_open_file_with_metadata_w()
drflac_open_memory()
drflac_open_memory_with_metadata()

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_flac\drflac_close(pFlac := input_pFlac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:877](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L877) · [dr_flac.h:903](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L903)


<a id="method-capi_b8ac4e94f7c1f22e"></a>
## `drflac_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p` | `void *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drflac_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRFLAC_API void drflac_free ( void * p , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Frees memory that was allocated internally by dr_flac.

Set pAllocationCallbacks to the same object that was passed to drflac_open_*_and_read_pcm_frames_*(). If you originally passed in NULL, pass in NULL for this.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_flac\drflac_free(p := input_p; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:1201](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1201) · [dr_flac.h:1206](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1206)


<a id="method-capi_9a30ab5a82f773fb"></a>
## `drflac_init_cuesheet_track_iterator`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pIter` | `drflac_cuesheet_track_iterator *` | Parameter of the source C declaration. |
| `trackCount` | `drflac_uint32` | Parameter of the source C declaration. |
| `pTrackData` | `const void *` | Parameter of the source C declaration. |

```c
DRFLAC_API void drflac_init_cuesheet_track_iterator ( drflac_cuesheet_track_iterator * pIter , drflac_uint32 trackCount , const void * pTrackData )
```

Initializes a cuesheet track iterator. This can be used for iterating over the cuesheet tracks in a CUESHEET metadata block.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_flac\drflac_init_cuesheet_track_iterator(pIter := input_pIter; trackCount := input_trackCount; pTrackData := input_pTrackData)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:1255](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1255) · [dr_flac.h:1259](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1259)


<a id="method-capi_af1c823c0d985232"></a>
## `drflac_init_vorbis_comment_iterator`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pIter` | `drflac_vorbis_comment_iterator *` | Parameter of the source C declaration. |
| `commentCount` | `drflac_uint32` | Parameter of the source C declaration. |
| `pComments` | `const void *` | Parameter of the source C declaration. |

```c
DRFLAC_API void drflac_init_vorbis_comment_iterator ( drflac_vorbis_comment_iterator * pIter , drflac_uint32 commentCount , const void * pComments )
```

Initializes a vorbis comment iterator. This can be used for iterating over the vorbis comments in a VORBIS_COMMENT metadata block.

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_flac\drflac_init_vorbis_comment_iterator(pIter := input_pIter; commentCount := input_commentCount; pComments := input_pComments)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:1216](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1216) · [dr_flac.h:1220](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1220)


<a id="method-capi_a992fafae4402adf"></a>
## `drflac_next_cuesheet_track`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pIter` | `drflac_cuesheet_track_iterator *` | Parameter of the source C declaration. |
| `pCuesheetTrack` | `drflac_cuesheet_track *` | Parameter of the source C declaration. |

```c
DRFLAC_API drflac_bool32 drflac_next_cuesheet_track ( drflac_cuesheet_track_iterator * pIter , drflac_cuesheet_track * pCuesheetTrack )
```

Goes to the next cuesheet track in the given iterator. If DRFLAC_FALSE is returned it means there are no more comments.

**Native result:** `drflac_bool32`.

**Call shape:**

```lm2
audio\dr_flac\drflac_next_cuesheet_track(pIter := input_pIter; pCuesheetTrack := input_pCuesheetTrack)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:1261](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1261) · [dr_flac.h:1262](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1262)


<a id="method-capi_f8b08c531ffee621"></a>
## `drflac_next_vorbis_comment`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pIter` | `drflac_vorbis_comment_iterator *` | Parameter of the source C declaration. |
| `pCommentLengthOut` | `drflac_uint32 *` | Parameter of the source C declaration. |

```c
DRFLAC_API const char * drflac_next_vorbis_comment ( drflac_vorbis_comment_iterator * pIter , drflac_uint32 * pCommentLengthOut )
```

Goes to the next vorbis comment in the given iterator. If null is returned it means there are no more comments. The returned string is NOT null terminated.

**Native result:** `const char *`.

**Call shape:**

```lm2
audio\dr_flac\drflac_next_vorbis_comment(pIter := input_pIter; pCommentLengthOut := input_pCommentLengthOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:1222](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1222) · [dr_flac.h:1226](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1226)


<a id="method-capi_e55c01161d8af916"></a>
## `drflac_open`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `onRead` | `drflac_read_proc` | Parameter of the source C declaration. |
| `onSeek` | `drflac_seek_proc` | Parameter of the source C declaration. |
| `onTell` | `drflac_tell_proc` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drflac_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRFLAC_API drflac * drflac_open ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Opens a FLAC decoder.

Parameters
----------
onRead (in)
The function to call when data needs to be read from the client.

onSeek (in)
The function to call when the read position of the client data needs to move.

onTell (in)
The function to call when the read position of the client needs to be queried.

pUserData (in, optional)
A pointer to application defined data that will be passed to onRead and onSeek.

pAllocationCallbacks (in, optional)
A pointer to application defined callbacks for managing memory allocations.

Return Value
------------
Returns a pointer to an object representing the decoder.

Remarks
-------
Close the decoder with `drflac_close()`.

`pAllocationCallbacks` can be NULL in which case it will use `DRFLAC_MALLOC`, `DRFLAC_REALLOC` and `DRFLAC_FREE`.

This function will automatically detect whether or not you are attempting to open a native or Ogg encapsulated FLAC, both of which should work seamlessly
without any manual intervention. Ogg encapsulation also works with multiplexed streams which basically means it can play FLAC encoded audio tracks in videos.

This is the lowest level function for opening a FLAC stream. You can also use `drflac_open_file()` and `drflac_open_memory()` to open the stream from a file or
from a block of memory respectively.

The STREAMINFO block must be present for this to succeed. Use `drflac_open_relaxed()` to open a FLAC stream where the header may not be present.

Use `drflac_open_with_metadata()` if you need access to metadata.

Seek Also
---------
drflac_open_file()
drflac_open_memory()
drflac_open_with_metadata()
drflac_close()

**Native result:** `drflac *`.

**Call shape:**

```lm2
audio\dr_flac\drflac_open(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:710](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L710) · [dr_flac.h:761](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L761)


<a id="method-capi_89b4dc8f781f88b4"></a>
## `drflac_open_and_read_pcm_frames_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `onRead` | `drflac_read_proc` | Parameter of the source C declaration. |
| `onSeek` | `drflac_seek_proc` | Parameter of the source C declaration. |
| `onTell` | `drflac_tell_proc` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `channels` | `unsigned int *` | Parameter of the source C declaration. |
| `sampleRate` | `unsigned int *` | Parameter of the source C declaration. |
| `totalPCMFrameCount` | `drflac_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drflac_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRFLAC_API float * drflac_open_and_read_pcm_frames_f32 ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , void * pUserData , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Same as drflac_open_and_read_pcm_frames_s32(), except returns 32-bit floating-point samples.

**Native result:** `float *`.

**Call shape:**

```lm2
audio\dr_flac\drflac_open_and_read_pcm_frames_f32(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; channels := input_channels; sampleRate := input_sampleRate; totalPCMFrameCount := input_totalPCMFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:1178](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1178) · [dr_flac.h:1179](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1179)


<a id="method-capi_1100b14cd28755b1"></a>
## `drflac_open_and_read_pcm_frames_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `onRead` | `drflac_read_proc` | Parameter of the source C declaration. |
| `onSeek` | `drflac_seek_proc` | Parameter of the source C declaration. |
| `onTell` | `drflac_tell_proc` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `channels` | `unsigned int *` | Parameter of the source C declaration. |
| `sampleRate` | `unsigned int *` | Parameter of the source C declaration. |
| `totalPCMFrameCount` | `drflac_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drflac_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRFLAC_API drflac_int16 * drflac_open_and_read_pcm_frames_s16 ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , void * pUserData , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Same as drflac_open_and_read_pcm_frames_s32(), except returns signed 16-bit integer samples.

**Native result:** `drflac_int16 *`.

**Call shape:**

```lm2
audio\dr_flac\drflac_open_and_read_pcm_frames_s16(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; channels := input_channels; sampleRate := input_sampleRate; totalPCMFrameCount := input_totalPCMFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:1175](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1175) · [dr_flac.h:1176](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1176)


<a id="method-capi_d0eded0a34f584ee"></a>
## `drflac_open_and_read_pcm_frames_s32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `onRead` | `drflac_read_proc` | Parameter of the source C declaration. |
| `onSeek` | `drflac_seek_proc` | Parameter of the source C declaration. |
| `onTell` | `drflac_tell_proc` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `channels` | `unsigned int *` | Parameter of the source C declaration. |
| `sampleRate` | `unsigned int *` | Parameter of the source C declaration. |
| `totalPCMFrameCount` | `drflac_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drflac_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRFLAC_API drflac_int32 * drflac_open_and_read_pcm_frames_s32 ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , void * pUserData , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Opens a FLAC stream from the given callbacks and fully decodes it in a single operation. The return value is a pointer to the sample data as interleaved signed 32-bit PCM. The returned data must be freed with drflac_free().

You can pass in custom memory allocation callbacks via the pAllocationCallbacks parameter. This can be NULL in which
case it will use DRFLAC_MALLOC, DRFLAC_REALLOC and DRFLAC_FREE.

Sometimes a FLAC file won't keep track of the total sample count. In this situation the function will continuously
read samples into a dynamically sized buffer on the heap until no samples are left.

Do not call this function on a broadcast type of stream (like internet radio streams and whatnot).

**Native result:** `drflac_int32 *`.

**Call shape:**

```lm2
audio\dr_flac\drflac_open_and_read_pcm_frames_s32(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; pUserData := input_pUserData; channels := input_channels; sampleRate := input_sampleRate; totalPCMFrameCount := input_totalPCMFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:1161](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1161) · [dr_flac.h:1173](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1173)


<a id="method-capi_541b7bb70ab5f213"></a>
## `drflac_open_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pFileName` | `const char *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drflac_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRFLAC_API drflac * drflac_open_file ( const char * pFileName , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Opens a FLAC decoder from the file at the given path.

Parameters
----------
pFileName (in)
The path of the file to open, either absolute or relative to the current directory.

pAllocationCallbacks (in, optional)
A pointer to application defined callbacks for managing memory allocations.

Return Value
------------
A pointer to an object representing the decoder.

Remarks
-------
Close the decoder with drflac_close().

Remarks
-------
This will hold a handle to the file until the decoder is closed with drflac_close(). Some platforms will restrict the number of files a process can have open
at any given time, so keep this mind if you have many decoders open at the same time.

See Also
--------
drflac_open_file_with_metadata()
drflac_open()
drflac_close()

**Native result:** `drflac *`.

**Call shape:**

```lm2
audio\dr_flac\drflac_open_file(pFileName := input_pFileName; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:1014](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1014) · [dr_flac.h:1049](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1049)


<a id="method-capi_7aaf991770aa51a3"></a>
## `drflac_open_file_and_read_pcm_frames_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `const char *` | Parameter of the source C declaration. |
| `channels` | `unsigned int *` | Parameter of the source C declaration. |
| `sampleRate` | `unsigned int *` | Parameter of the source C declaration. |
| `totalPCMFrameCount` | `drflac_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drflac_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRFLAC_API float * drflac_open_file_and_read_pcm_frames_f32 ( const char * filename , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Same as drflac_open_file_and_read_pcm_frames_s32(), except returns 32-bit floating-point samples.

**Native result:** `float *`.

**Call shape:**

```lm2
audio\dr_flac\drflac_open_file_and_read_pcm_frames_f32(filename := input_filename; channels := input_channels; sampleRate := input_sampleRate; totalPCMFrameCount := input_totalPCMFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:1188](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1188) · [dr_flac.h:1189](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1189)


<a id="method-capi_154eaa19d93be1fa"></a>
## `drflac_open_file_and_read_pcm_frames_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `const char *` | Parameter of the source C declaration. |
| `channels` | `unsigned int *` | Parameter of the source C declaration. |
| `sampleRate` | `unsigned int *` | Parameter of the source C declaration. |
| `totalPCMFrameCount` | `drflac_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drflac_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRFLAC_API drflac_int16 * drflac_open_file_and_read_pcm_frames_s16 ( const char * filename , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Same as drflac_open_file_and_read_pcm_frames_s32(), except returns signed 16-bit integer samples.

**Native result:** `drflac_int16 *`.

**Call shape:**

```lm2
audio\dr_flac\drflac_open_file_and_read_pcm_frames_s16(filename := input_filename; channels := input_channels; sampleRate := input_sampleRate; totalPCMFrameCount := input_totalPCMFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:1185](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1185) · [dr_flac.h:1186](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1186)


<a id="method-capi_494f31faa603ddb6"></a>
## `drflac_open_file_and_read_pcm_frames_s32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `const char *` | Parameter of the source C declaration. |
| `channels` | `unsigned int *` | Parameter of the source C declaration. |
| `sampleRate` | `unsigned int *` | Parameter of the source C declaration. |
| `totalPCMFrameCount` | `drflac_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drflac_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRFLAC_API drflac_int32 * drflac_open_file_and_read_pcm_frames_s32 ( const char * filename , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Same as drflac_open_and_read_pcm_frames_s32() except opens the decoder from a file.

**Native result:** `drflac_int32 *`.

**Call shape:**

```lm2
audio\dr_flac\drflac_open_file_and_read_pcm_frames_s32(filename := input_filename; channels := input_channels; sampleRate := input_sampleRate; totalPCMFrameCount := input_totalPCMFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:1182](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1182) · [dr_flac.h:1183](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1183)


<a id="method-capi_346e0280b5c335c6"></a>
## `drflac_open_file_w`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pFileName` | `const wchar_t *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drflac_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRFLAC_API drflac * drflac_open_file_w ( const wchar_t * pFileName , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drflac *`.

**Call shape:**

```lm2
audio\dr_flac\drflac_open_file_w(pFileName := input_pFileName; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:1050](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1050)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c8ef8cb4e9b58217"></a>
## `drflac_open_file_with_metadata`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pFileName` | `const char *` | Parameter of the source C declaration. |
| `onMeta` | `drflac_meta_proc` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drflac_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRFLAC_API drflac * drflac_open_file_with_metadata ( const char * pFileName , drflac_meta_proc onMeta , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Opens a FLAC decoder from the file at the given path and notifies the caller of the metadata chunks (album art, etc.)

Parameters
----------
pFileName (in)
The path of the file to open, either absolute or relative to the current directory.

pAllocationCallbacks (in, optional)
A pointer to application defined callbacks for managing memory allocations.

onMeta (in)
The callback to fire for each metadata block.

pUserData (in)
A pointer to the user data to pass to the metadata callback.

pAllocationCallbacks (in)
A pointer to application defined callbacks for managing memory allocations.

Remarks
-------
Look at the documentation for drflac_open_with_metadata() for more information on how metadata is handled.

See Also
--------
drflac_open_with_metadata()
drflac_open()
drflac_close()

**Native result:** `drflac *`.

**Call shape:**

```lm2
audio\dr_flac\drflac_open_file_with_metadata(pFileName := input_pFileName; onMeta := input_onMeta; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:1052](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1052) · [dr_flac.h:1085](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1085)


<a id="method-capi_a1f14027539b1d43"></a>
## `drflac_open_file_with_metadata_w`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pFileName` | `const wchar_t *` | Parameter of the source C declaration. |
| `onMeta` | `drflac_meta_proc` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drflac_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRFLAC_API drflac * drflac_open_file_with_metadata_w ( const wchar_t * pFileName , drflac_meta_proc onMeta , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

**Native result:** `drflac *`.

**Call shape:**

```lm2
audio\dr_flac\drflac_open_file_with_metadata_w(pFileName := input_pFileName; onMeta := input_onMeta; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:1086](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1086)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_69054cdaa7adc713"></a>
## `drflac_open_memory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pData` | `const void *` | Parameter of the source C declaration. |
| `dataSize` | `size_t` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drflac_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRFLAC_API drflac * drflac_open_memory ( const void * pData , size_t dataSize , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Opens a FLAC decoder from a pre-allocated block of memory

Parameters
----------
pData (in)
A pointer to the raw encoded FLAC data.

dataSize (in)
The size in bytes of `data`.

pAllocationCallbacks (in)
A pointer to application defined callbacks for managing memory allocations.

Return Value
------------
A pointer to an object representing the decoder.

Remarks
-------
This does not create a copy of the data. It is up to the application to ensure the buffer remains valid for the lifetime of the decoder.

See Also
--------
drflac_open()
drflac_close()

**Native result:** `drflac *`.

**Call shape:**

```lm2
audio\dr_flac\drflac_open_memory(pData := input_pData; dataSize := input_dataSize; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:1089](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1089) · [dr_flac.h:1120](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1120)


<a id="method-capi_0aaa806ba95cd1a4"></a>
## `drflac_open_memory_and_read_pcm_frames_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const void *` | Parameter of the source C declaration. |
| `dataSize` | `size_t` | Parameter of the source C declaration. |
| `channels` | `unsigned int *` | Parameter of the source C declaration. |
| `sampleRate` | `unsigned int *` | Parameter of the source C declaration. |
| `totalPCMFrameCount` | `drflac_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drflac_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRFLAC_API float * drflac_open_memory_and_read_pcm_frames_f32 ( const void * data , size_t dataSize , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Same as drflac_open_memory_and_read_pcm_frames_s32(), except returns 32-bit floating-point samples.

**Native result:** `float *`.

**Call shape:**

```lm2
audio\dr_flac\drflac_open_memory_and_read_pcm_frames_f32(data := input_data; dataSize := input_dataSize; channels := input_channels; sampleRate := input_sampleRate; totalPCMFrameCount := input_totalPCMFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:1198](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1198) · [dr_flac.h:1199](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1199)


<a id="method-capi_379b9e7fbd87a999"></a>
## `drflac_open_memory_and_read_pcm_frames_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const void *` | Parameter of the source C declaration. |
| `dataSize` | `size_t` | Parameter of the source C declaration. |
| `channels` | `unsigned int *` | Parameter of the source C declaration. |
| `sampleRate` | `unsigned int *` | Parameter of the source C declaration. |
| `totalPCMFrameCount` | `drflac_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drflac_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRFLAC_API drflac_int16 * drflac_open_memory_and_read_pcm_frames_s16 ( const void * data , size_t dataSize , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Same as drflac_open_memory_and_read_pcm_frames_s32(), except returns signed 16-bit integer samples.

**Native result:** `drflac_int16 *`.

**Call shape:**

```lm2
audio\dr_flac\drflac_open_memory_and_read_pcm_frames_s16(data := input_data; dataSize := input_dataSize; channels := input_channels; sampleRate := input_sampleRate; totalPCMFrameCount := input_totalPCMFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:1195](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1195) · [dr_flac.h:1196](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1196)


<a id="method-capi_4675971f7bda25b4"></a>
## `drflac_open_memory_and_read_pcm_frames_s32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const void *` | Parameter of the source C declaration. |
| `dataSize` | `size_t` | Parameter of the source C declaration. |
| `channels` | `unsigned int *` | Parameter of the source C declaration. |
| `sampleRate` | `unsigned int *` | Parameter of the source C declaration. |
| `totalPCMFrameCount` | `drflac_uint64 *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drflac_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRFLAC_API drflac_int32 * drflac_open_memory_and_read_pcm_frames_s32 ( const void * data , size_t dataSize , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Same as drflac_open_and_read_pcm_frames_s32() except opens the decoder from a block of memory.

**Native result:** `drflac_int32 *`.

**Call shape:**

```lm2
audio\dr_flac\drflac_open_memory_and_read_pcm_frames_s32(data := input_data; dataSize := input_dataSize; channels := input_channels; sampleRate := input_sampleRate; totalPCMFrameCount := input_totalPCMFrameCount; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:1192](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1192) · [dr_flac.h:1193](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1193)


<a id="method-capi_5d7ff0d83c29226a"></a>
## `drflac_open_memory_with_metadata`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pData` | `const void *` | Parameter of the source C declaration. |
| `dataSize` | `size_t` | Parameter of the source C declaration. |
| `onMeta` | `drflac_meta_proc` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drflac_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRFLAC_API drflac * drflac_open_memory_with_metadata ( const void * pData , size_t dataSize , drflac_meta_proc onMeta , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Opens a FLAC decoder from a pre-allocated block of memory and notifies the caller of the metadata chunks (album art, etc.)

Parameters
----------
pData (in)
A pointer to the raw encoded FLAC data.

dataSize (in)
The size in bytes of `data`.

onMeta (in)
The callback to fire for each metadata block.

pUserData (in)
A pointer to the user data to pass to the metadata callback.

pAllocationCallbacks (in)
A pointer to application defined callbacks for managing memory allocations.

Remarks
-------
Look at the documentation for drflac_open_with_metadata() for more information on how metadata is handled.

See Also
-------
drflac_open_with_metadata()
drflac_open()
drflac_close()

**Native result:** `drflac *`.

**Call shape:**

```lm2
audio\dr_flac\drflac_open_memory_with_metadata(pData := input_pData; dataSize := input_dataSize; onMeta := input_onMeta; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:1122](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1122) · [dr_flac.h:1155](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1155)


<a id="method-capi_c6d3b855e5f36436"></a>
## `drflac_open_relaxed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `onRead` | `drflac_read_proc` | Parameter of the source C declaration. |
| `onSeek` | `drflac_seek_proc` | Parameter of the source C declaration. |
| `onTell` | `drflac_tell_proc` | Parameter of the source C declaration. |
| `container` | `drflac_container` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drflac_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRFLAC_API drflac * drflac_open_relaxed ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , drflac_container container , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Opens a FLAC stream with relaxed validation of the header block.

Parameters
----------
onRead (in)
The function to call when data needs to be read from the client.

onSeek (in)
The function to call when the read position of the client data needs to move.

onTell (in)
The function to call when the read position of the client needs to be queried.

container (in)
Whether or not the FLAC stream is encapsulated using standard FLAC encapsulation or Ogg encapsulation.

pUserData (in, optional)
A pointer to application defined data that will be passed to onRead and onSeek.

pAllocationCallbacks (in, optional)
A pointer to application defined callbacks for managing memory allocations.

Return Value
------------
A pointer to an object representing the decoder.

Remarks
-------
The same as drflac_open(), except attempts to open the stream even when a header block is not present.

Because the header is not necessarily available, the caller must explicitly define the container (Native or Ogg). Do not set this to `drflac_container_unknown`
as that is for internal use only.

Opening in relaxed mode will continue reading data from onRead until it finds a valid frame. If a frame is never found it will continue forever. To abort,
force your `onRead` callback to return 0, which dr_flac will use as an indicator that the end of the stream was found.

Use `drflac_open_with_metadata_relaxed()` if you need access to metadata.

**Native result:** `drflac *`.

**Call shape:**

```lm2
audio\dr_flac\drflac_open_relaxed(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; container := input_container; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:763](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L763) · [dr_flac.h:805](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L805)


<a id="method-capi_9705b14678078375"></a>
## `drflac_open_with_metadata`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `onRead` | `drflac_read_proc` | Parameter of the source C declaration. |
| `onSeek` | `drflac_seek_proc` | Parameter of the source C declaration. |
| `onTell` | `drflac_tell_proc` | Parameter of the source C declaration. |
| `onMeta` | `drflac_meta_proc` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drflac_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRFLAC_API drflac * drflac_open_with_metadata ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , drflac_meta_proc onMeta , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

Opens a FLAC decoder and notifies the caller of the metadata chunks (album art, etc.).

Parameters
----------
onRead (in)
The function to call when data needs to be read from the client.

onSeek (in)
The function to call when the read position of the client data needs to move.

onTell (in)
The function to call when the read position of the client needs to be queried.

onMeta (in)
The function to call for every metadata block.

pUserData (in, optional)
A pointer to application defined data that will be passed to onRead, onSeek and onMeta.

pAllocationCallbacks (in, optional)
A pointer to application defined callbacks for managing memory allocations.

Return Value
------------
A pointer to an object representing the decoder.

Remarks
-------
Close the decoder with `drflac_close()`.

`pAllocationCallbacks` can be NULL in which case it will use `DRFLAC_MALLOC`, `DRFLAC_REALLOC` and `DRFLAC_FREE`.

This is slower than `drflac_open()`, so avoid this one if you don't need metadata. Internally, this will allocate and free memory on the heap for every
metadata block except for STREAMINFO and PADDING blocks.

The caller is notified of the metadata via the `onMeta` callback. All metadata blocks will be handled before the function returns. This callback takes a
pointer to a `drflac_metadata` object which is a union containing the data of all relevant metadata blocks. Use the `type` member to discriminate against
the different metadata types.

The STREAMINFO block must be present for this to succeed. Use `drflac_open_with_metadata_relaxed()` to open a FLAC stream where the header may not be present.

Note that this will behave inconsistently with `drflac_open()` if the stream is an Ogg encapsulated stream and a metadata block is corrupted. This is due to
the way the Ogg stream recovers from corrupted pages. When `drflac_open_with_metadata()` is being used, the open routine will try to read the contents of the
metadata block, whereas `drflac_open()` will simply seek past it (for the sake of efficiency). This inconsistency can result in different samples being
returned depending on whether or not the stream is being opened with metadata.

Seek Also
---------
drflac_open_file_with_metadata()
drflac_open_memory_with_metadata()
drflac_open()
drflac_close()

**Native result:** `drflac *`.

**Call shape:**

```lm2
audio\dr_flac\drflac_open_with_metadata(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; onMeta := input_onMeta; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:807](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L807) · [dr_flac.h:865](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L865)


<a id="method-capi_5c14b0e462217f26"></a>
## `drflac_open_with_metadata_relaxed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `onRead` | `drflac_read_proc` | Parameter of the source C declaration. |
| `onSeek` | `drflac_seek_proc` | Parameter of the source C declaration. |
| `onTell` | `drflac_tell_proc` | Parameter of the source C declaration. |
| `onMeta` | `drflac_meta_proc` | Parameter of the source C declaration. |
| `container` | `drflac_container` | Parameter of the source C declaration. |
| `pUserData` | `void *` | Parameter of the source C declaration. |
| `pAllocationCallbacks` | `const drflac_allocation_callbacks *` | Parameter of the source C declaration. |

```c
DRFLAC_API drflac * drflac_open_with_metadata_relaxed ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , drflac_meta_proc onMeta , drflac_container container , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )
```

The same as drflac_open_with_metadata(), except attempts to open the stream even when a header block is not present.

See Also
--------
drflac_open_with_metadata()
drflac_open_relaxed()

**Native result:** `drflac *`.

**Call shape:**

```lm2
audio\dr_flac\drflac_open_with_metadata_relaxed(onRead := input_onRead; onSeek := input_onSeek; onTell := input_onTell; onMeta := input_onMeta; container := input_container; pUserData := input_pUserData; pAllocationCallbacks := input_pAllocationCallbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:867](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L867) · [dr_flac.h:875](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L875)


<a id="method-capi_3be7058dbe806c2e"></a>
## `drflac_read_pcm_frames_f32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pFlac` | `drflac *` | Parameter of the source C declaration. |
| `framesToRead` | `drflac_uint64` | Parameter of the source C declaration. |
| `pBufferOut` | `float *` | Parameter of the source C declaration. |

```c
DRFLAC_API drflac_uint64 drflac_read_pcm_frames_f32 ( drflac * pFlac , drflac_uint64 framesToRead , float * pBufferOut )
```

Reads sample data from the given FLAC decoder, output as interleaved 32-bit floating point PCM.

Parameters
----------
pFlac (in)
The decoder.

framesToRead (in)
The number of PCM frames to read.

pBufferOut (out, optional)
A pointer to the buffer that will receive the decoded samples.

Return Value
------------
Returns the number of PCM frames actually read. If the return value is less than `framesToRead` it has reached the end.

Remarks
-------
pBufferOut can be null, in which case the call will act as a seek, and the return value will be the number of frames seeked.

Note that this should be considered lossy due to the nature of floating point numbers not being able to exactly represent every possible number.

**Native result:** `drflac_uint64`.

**Call shape:**

```lm2
audio\dr_flac\drflac_read_pcm_frames_f32(pFlac := input_pFlac; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:963](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L963) · [dr_flac.h:990](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L990)


<a id="method-capi_155ab251e562252f"></a>
## `drflac_read_pcm_frames_s16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pFlac` | `drflac *` | Parameter of the source C declaration. |
| `framesToRead` | `drflac_uint64` | Parameter of the source C declaration. |
| `pBufferOut` | `drflac_int16 *` | Parameter of the source C declaration. |

```c
DRFLAC_API drflac_uint64 drflac_read_pcm_frames_s16 ( drflac * pFlac , drflac_uint64 framesToRead , drflac_int16 * pBufferOut )
```

Reads sample data from the given FLAC decoder, output as interleaved signed 16-bit PCM.

Parameters
----------
pFlac (in)
The decoder.

framesToRead (in)
The number of PCM frames to read.

pBufferOut (out, optional)
A pointer to the buffer that will receive the decoded samples.

Return Value
------------
Returns the number of PCM frames actually read. If the return value is less than `framesToRead` it has reached the end.

Remarks
-------
pBufferOut can be null, in which case the call will act as a seek, and the return value will be the number of frames seeked.

Note that this is lossy for streams where the bits per sample is larger than 16.

**Native result:** `drflac_uint64`.

**Call shape:**

```lm2
audio\dr_flac\drflac_read_pcm_frames_s16(pFlac := input_pFlac; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:934](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L934) · [dr_flac.h:961](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L961)


<a id="method-capi_693467a90ba19824"></a>
## `drflac_read_pcm_frames_s32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pFlac` | `drflac *` | Parameter of the source C declaration. |
| `framesToRead` | `drflac_uint64` | Parameter of the source C declaration. |
| `pBufferOut` | `drflac_int32 *` | Parameter of the source C declaration. |

```c
DRFLAC_API drflac_uint64 drflac_read_pcm_frames_s32 ( drflac * pFlac , drflac_uint64 framesToRead , drflac_int32 * pBufferOut )
```

Reads sample data from the given FLAC decoder, output as interleaved signed 32-bit PCM.

Parameters
----------
pFlac (in)
The decoder.

framesToRead (in)
The number of PCM frames to read.

pBufferOut (out, optional)
A pointer to the buffer that will receive the decoded samples.

Return Value
------------
Returns the number of PCM frames actually read. If the return value is less than `framesToRead` it has reached the end.

Remarks
-------
pBufferOut can be null, in which case the call will act as a seek, and the return value will be the number of frames seeked.

**Native result:** `drflac_uint64`.

**Call shape:**

```lm2
audio\dr_flac\drflac_read_pcm_frames_s32(pFlac := input_pFlac; framesToRead := input_framesToRead; pBufferOut := input_pBufferOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:906](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L906) · [dr_flac.h:931](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L931)


<a id="method-capi_f08afdc52770e901"></a>
## `drflac_seek_to_pcm_frame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pFlac` | `drflac *` | Parameter of the source C declaration. |
| `pcmFrameIndex` | `drflac_uint64` | Parameter of the source C declaration. |

```c
DRFLAC_API drflac_bool32 drflac_seek_to_pcm_frame ( drflac * pFlac , drflac_uint64 pcmFrameIndex )
```

Seeks to the PCM frame at the given index.

Parameters
----------
pFlac (in)
The decoder.

pcmFrameIndex (in)
The index of the PCM frame to seek to. See notes below.

Return Value
-------------
`DRFLAC_TRUE` if successful; `DRFLAC_FALSE` otherwise.

**Native result:** `drflac_bool32`.

**Call shape:**

```lm2
audio\dr_flac\drflac_seek_to_pcm_frame(pFlac := input_pFlac; pcmFrameIndex := input_pcmFrameIndex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:992](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L992) · [dr_flac.h:1009](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L1009)


<a id="method-capi_6c7fa1baa53efea3"></a>
## `drflac_version`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pMajor` | `drflac_uint32 *` | Parameter of the source C declaration. |
| `pMinor` | `drflac_uint32 *` | Parameter of the source C declaration. |
| `pRevision` | `drflac_uint32 *` | Parameter of the source C declaration. |

```c
DRFLAC_API void drflac_version ( drflac_uint32 * pMajor , drflac_uint32 * pMinor , drflac_uint32 * pRevision )
```

**Native result:** `void`.

**Call shape:**

```lm2
audio\dr_flac\drflac_version(pMajor := input_pMajor; pMinor := input_pMinor; pRevision := input_pRevision)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dr_flac.h:215](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L215)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c0e6c38a3e9ff2aa"></a>
## `drflac_version_string`

### Arguments

No arguments.

```c
DRFLAC_API const char * drflac_version_string ( void )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
audio\dr_flac\drflac_version_string()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dr_flac.h:216](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_flac.h#L216)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
