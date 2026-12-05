# dr_mp3

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Group: `audio`.

<a id="library-media-dr-mp3"></a>
## dr_mp3

Decode MPEG audio frames using explicit decoder state and caller-owned PCM storage.

[Library help](../../docs/core_catalog/bindings/media_dr_mp3.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/media_dr_mp3.lm3) · [Operation catalog](../../docs/core_catalog/catalog/media_dr_mp3.lmx)

### Example

A sixteen-byte zero buffer contains no MPEG audio frame and yields zero decoded PCM frames.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_dr_mp3\capi_decf731eafcbadf0(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `dec` | Writable drmp3dec initialized with drmp3dec\_init before the call. |
| `mp3` | Exactly 16 readable zero bytes. |
| `mp3_bytes` | `16` — Actual input length. |
| `pcm` | Writable PCM buffer large enough for DRMP3\_MAX\_SAMPLES\_PER\_FRAME in the configured sample representation. |
| `info` | Writable drmp3dec\_frame\_info initialized to a sentinel state. |

The example check expects: `0`.

[Example, result check and source references](../../docs/core_catalog/bindings/media_dr_mp3.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`audio\drmp3_bind_seek_table`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L552) | `DRMP3_API drmp3_bool32 drmp3_bind_seek_table ( drmp3 * pMP3 , drmp3_uint32 seekPointCount , drmp3_seek_point * pSeekPoints )` |
| [`audio\drmp3_calculate_seek_points`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L542) | `DRMP3_API drmp3_bool32 drmp3_calculate_seek_points ( drmp3 * pMP3 , drmp3_uint32 * pSeekPointCount , drmp3_seek_point * pSeekPoints )` |
| [`audio\drmp3_free`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L581) | `DRMP3_API void drmp3_free ( void * p , const drmp3_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drmp3_get_mp3_and_pcm_frame_count`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L531) | `DRMP3_API drmp3_bool32 drmp3_get_mp3_and_pcm_frame_count ( drmp3 * pMP3 , drmp3_uint64 * pMP3FrameCount , drmp3_uint64 * pPCMFrameCount )` |
| [`audio\drmp3_get_mp3_frame_count`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L523) | `DRMP3_API drmp3_uint64 drmp3_get_mp3_frame_count ( drmp3 * pMP3 )` |
| [`audio\drmp3_get_pcm_frame_count`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L517) | `DRMP3_API drmp3_uint64 drmp3_get_pcm_frame_count ( drmp3 * pMP3 )` |
| [`audio\drmp3_init`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L459) | `DRMP3_API drmp3_bool32 drmp3_init ( drmp3 * pMP3 , drmp3_read_proc onRead , drmp3_seek_proc onSeek , drmp3_tell_proc onTell , drmp3_meta_proc onMeta , void * pUserData , const drmp3_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drmp3_init_file`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L483) | `DRMP3_API drmp3_bool32 drmp3_init_file ( drmp3 * pMP3 , const char * pFilePath , const drmp3_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drmp3_init_file_w`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L484) | `DRMP3_API drmp3_bool32 drmp3_init_file_w ( drmp3 * pMP3 , const wchar_t * pFilePath , const drmp3_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drmp3_init_file_with_metadata`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L480) | `DRMP3_API drmp3_bool32 drmp3_init_file_with_metadata ( drmp3 * pMP3 , const char * pFilePath , drmp3_meta_proc onMeta , void * pUserDataMeta , const drmp3_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drmp3_init_file_with_metadata_w`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L481) | `DRMP3_API drmp3_bool32 drmp3_init_file_with_metadata_w ( drmp3 * pMP3 , const wchar_t * pFilePath , drmp3_meta_proc onMeta , void * pUserDataMeta , const drmp3_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drmp3_init_memory`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L470) | `DRMP3_API drmp3_bool32 drmp3_init_memory ( drmp3 * pMP3 , const void * pData , size_t dataSize , const drmp3_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drmp3_init_memory_with_metadata`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L469) | `DRMP3_API drmp3_bool32 drmp3_init_memory_with_metadata ( drmp3 * pMP3 , const void * pData , size_t dataSize , drmp3_meta_proc onMeta , void * pUserDataMeta , const drmp3_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drmp3_malloc`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L576) | `DRMP3_API void * drmp3_malloc ( size_t sz , const drmp3_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drmp3_open_and_read_pcm_frames_f32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L562) | `DRMP3_API float * drmp3_open_and_read_pcm_frames_f32 ( drmp3_read_proc onRead , drmp3_seek_proc onSeek , drmp3_tell_proc onTell , void * pUserData , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drmp3_open_and_read_pcm_frames_s16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L563) | `DRMP3_API drmp3_int16 * drmp3_open_and_read_pcm_frames_s16 ( drmp3_read_proc onRead , drmp3_seek_proc onSeek , drmp3_tell_proc onTell , void * pUserData , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drmp3_open_file_and_read_pcm_frames_f32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L569) | `DRMP3_API float * drmp3_open_file_and_read_pcm_frames_f32 ( const char * filePath , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drmp3_open_file_and_read_pcm_frames_s16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L570) | `DRMP3_API drmp3_int16 * drmp3_open_file_and_read_pcm_frames_s16 ( const char * filePath , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drmp3_open_memory_and_read_pcm_frames_f32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L565) | `DRMP3_API float * drmp3_open_memory_and_read_pcm_frames_f32 ( const void * pData , size_t dataSize , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drmp3_open_memory_and_read_pcm_frames_s16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L566) | `DRMP3_API drmp3_int16 * drmp3_open_memory_and_read_pcm_frames_s16 ( const void * pData , size_t dataSize , drmp3_config * pConfig , drmp3_uint64 * pTotalFrameCount , const drmp3_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drmp3_read_pcm_frames_f32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L497) | `DRMP3_API drmp3_uint64 drmp3_read_pcm_frames_f32 ( drmp3 * pMP3 , drmp3_uint64 framesToRead , float * pBufferOut )` |
| [`audio\drmp3_read_pcm_frames_s16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L504) | `DRMP3_API drmp3_uint64 drmp3_read_pcm_frames_s16 ( drmp3 * pMP3 , drmp3_uint64 framesToRead , drmp3_int16 * pBufferOut )` |
| [`audio\drmp3_seek_to_pcm_frame`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L511) | `DRMP3_API drmp3_bool32 drmp3_seek_to_pcm_frame ( drmp3 * pMP3 , drmp3_uint64 frameIndex )` |
| [`audio\drmp3_uninit`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L490) | `DRMP3_API void drmp3_uninit ( drmp3 * pMP3 )` |
| [`audio\drmp3_version`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L241) | `DRMP3_API void drmp3_version ( drmp3_uint32 * pMajor , drmp3_uint32 * pMinor , drmp3_uint32 * pRevision )` |
| [`audio\drmp3_version_string`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L242) | `DRMP3_API const char * drmp3_version_string ( void )` |
| [`audio\drmp3dec_decode_frame`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L309) | `DRMP3_API int drmp3dec_decode_frame ( drmp3dec * dec , const drmp3_uint8 * mp3 , int mp3_bytes , void * pcm , drmp3dec_frame_info * info )` |
| [`audio\drmp3dec_f32_to_s16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L312) | `DRMP3_API void drmp3dec_f32_to_s16 ( const float * in , drmp3_int16 * out , size_t num_samples )` |
| [`audio\drmp3dec_init`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_mp3.h#L306) | `DRMP3_API void drmp3dec_init ( drmp3dec * dec )` |

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
