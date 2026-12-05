# dr_flac

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Группа: `audio`.

<a id="library-media-dr-flac"></a>
## dr_flac

Декодирование FLAC из явных потоков или памяти. Позиционирование задаётся PCM-кадрами, а не отдельными чередующимися отсчётами.

[Справка библиотеки](../../docs/core_catalog/bindings/media_dr_flac.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/media_dr_flac.lm3) · [Каталог операций](../../docs/core_catalog/catalog/media_dr_flac.lmx)

### Пример

Возврат к PCM-кадру 0 после чтения одного кадра из корректного FLAC в памяти.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_dr_flac\capi_f08afdc52770e901(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `pFlac` | Live drflac opened on a complete seekable memory fixture with at least two PCM frames, after successfully reading exactly one PCM frame. |
| `pcmFrameIndex` | `0` — Seek to the first PCM frame. |

Условия примера:

- Keep the encoded memory buffer alive, provide a genuinely seekable decoder, and close it with drflac\_close.

В проверке примера ожидается: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/media_dr_flac.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`audio\drflac_close`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L903) | `DRFLAC_API void drflac_close ( drflac * pFlac )` |
| [`audio\drflac_free`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1206) | `DRFLAC_API void drflac_free ( void * p , const drflac_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drflac_init_cuesheet_track_iterator`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1259) | `DRFLAC_API void drflac_init_cuesheet_track_iterator ( drflac_cuesheet_track_iterator * pIter , drflac_uint32 trackCount , const void * pTrackData )` |
| [`audio\drflac_init_vorbis_comment_iterator`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1220) | `DRFLAC_API void drflac_init_vorbis_comment_iterator ( drflac_vorbis_comment_iterator * pIter , drflac_uint32 commentCount , const void * pComments )` |
| [`audio\drflac_next_cuesheet_track`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1262) | `DRFLAC_API drflac_bool32 drflac_next_cuesheet_track ( drflac_cuesheet_track_iterator * pIter , drflac_cuesheet_track * pCuesheetTrack )` |
| [`audio\drflac_next_vorbis_comment`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1226) | `DRFLAC_API const char * drflac_next_vorbis_comment ( drflac_vorbis_comment_iterator * pIter , drflac_uint32 * pCommentLengthOut )` |
| [`audio\drflac_open`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L761) | `DRFLAC_API drflac * drflac_open ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drflac_open_and_read_pcm_frames_f32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1179) | `DRFLAC_API float * drflac_open_and_read_pcm_frames_f32 ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , void * pUserData , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drflac_open_and_read_pcm_frames_s16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1176) | `DRFLAC_API drflac_int16 * drflac_open_and_read_pcm_frames_s16 ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , void * pUserData , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drflac_open_and_read_pcm_frames_s32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1173) | `DRFLAC_API drflac_int32 * drflac_open_and_read_pcm_frames_s32 ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , void * pUserData , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drflac_open_file`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1049) | `DRFLAC_API drflac * drflac_open_file ( const char * pFileName , const drflac_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drflac_open_file_and_read_pcm_frames_f32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1189) | `DRFLAC_API float * drflac_open_file_and_read_pcm_frames_f32 ( const char * filename , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drflac_open_file_and_read_pcm_frames_s16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1186) | `DRFLAC_API drflac_int16 * drflac_open_file_and_read_pcm_frames_s16 ( const char * filename , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drflac_open_file_and_read_pcm_frames_s32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1183) | `DRFLAC_API drflac_int32 * drflac_open_file_and_read_pcm_frames_s32 ( const char * filename , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drflac_open_file_w`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1050) | `DRFLAC_API drflac * drflac_open_file_w ( const wchar_t * pFileName , const drflac_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drflac_open_file_with_metadata`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1085) | `DRFLAC_API drflac * drflac_open_file_with_metadata ( const char * pFileName , drflac_meta_proc onMeta , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drflac_open_file_with_metadata_w`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1086) | `DRFLAC_API drflac * drflac_open_file_with_metadata_w ( const wchar_t * pFileName , drflac_meta_proc onMeta , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drflac_open_memory`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1120) | `DRFLAC_API drflac * drflac_open_memory ( const void * pData , size_t dataSize , const drflac_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drflac_open_memory_and_read_pcm_frames_f32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1199) | `DRFLAC_API float * drflac_open_memory_and_read_pcm_frames_f32 ( const void * data , size_t dataSize , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drflac_open_memory_and_read_pcm_frames_s16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1196) | `DRFLAC_API drflac_int16 * drflac_open_memory_and_read_pcm_frames_s16 ( const void * data , size_t dataSize , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drflac_open_memory_and_read_pcm_frames_s32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1193) | `DRFLAC_API drflac_int32 * drflac_open_memory_and_read_pcm_frames_s32 ( const void * data , size_t dataSize , unsigned int * channels , unsigned int * sampleRate , drflac_uint64 * totalPCMFrameCount , const drflac_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drflac_open_memory_with_metadata`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1155) | `DRFLAC_API drflac * drflac_open_memory_with_metadata ( const void * pData , size_t dataSize , drflac_meta_proc onMeta , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drflac_open_relaxed`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L805) | `DRFLAC_API drflac * drflac_open_relaxed ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , drflac_container container , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drflac_open_with_metadata`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L865) | `DRFLAC_API drflac * drflac_open_with_metadata ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , drflac_meta_proc onMeta , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drflac_open_with_metadata_relaxed`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L875) | `DRFLAC_API drflac * drflac_open_with_metadata_relaxed ( drflac_read_proc onRead , drflac_seek_proc onSeek , drflac_tell_proc onTell , drflac_meta_proc onMeta , drflac_container container , void * pUserData , const drflac_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drflac_read_pcm_frames_f32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L990) | `DRFLAC_API drflac_uint64 drflac_read_pcm_frames_f32 ( drflac * pFlac , drflac_uint64 framesToRead , float * pBufferOut )` |
| [`audio\drflac_read_pcm_frames_s16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L961) | `DRFLAC_API drflac_uint64 drflac_read_pcm_frames_s16 ( drflac * pFlac , drflac_uint64 framesToRead , drflac_int16 * pBufferOut )` |
| [`audio\drflac_read_pcm_frames_s32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L931) | `DRFLAC_API drflac_uint64 drflac_read_pcm_frames_s32 ( drflac * pFlac , drflac_uint64 framesToRead , drflac_int32 * pBufferOut )` |
| [`audio\drflac_seek_to_pcm_frame`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L1009) | `DRFLAC_API drflac_bool32 drflac_seek_to_pcm_frame ( drflac * pFlac , drflac_uint64 pcmFrameIndex )` |
| [`audio\drflac_version`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L215) | `DRFLAC_API void drflac_version ( drflac_uint32 * pMajor , drflac_uint32 * pMinor , drflac_uint32 * pRevision )` |
| [`audio\drflac_version_string`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_flac.h#L216) | `DRFLAC_API const char * drflac_version_string ( void )` |

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
