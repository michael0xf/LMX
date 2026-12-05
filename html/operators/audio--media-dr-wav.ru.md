# dr_wav

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Группа: `audio`.

<a id="library-media-dr-wav"></a>
## dr_wav

Чтение и запись WAV и преобразование упакованных отсчётов независимо от порядка байтов платформы.

[Справка библиотеки](../../docs/core_catalog/bindings/media_dr_wav.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/media_dr_wav.lm3) · [Каталог операций](../../docs/core_catalog/catalog/media_dr_wav.lmx)

### Пример

Преобразование байтов [52,18] в знаковый отсчёт 4660 (0x1234).

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_dr_wav\capi_019ad58396e9b129(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `data` | Two readable uint8\_t bytes \[52,18\], least significant byte first. |

В проверке примера ожидается: `4660`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/media_dr_wav.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`audio\drwav_alaw_to_f32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1194) | `DRWAV_API void drwav_alaw_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )` |
| [`audio\drwav_alaw_to_s16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1159) | `DRWAV_API void drwav_alaw_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )` |
| [`audio\drwav_alaw_to_s32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1229) | `DRWAV_API void drwav_alaw_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )` |
| [`audio\drwav_bytes_to_f32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1337) | `DRWAV_API float drwav_bytes_to_f32 ( const drwav_uint8 * data )` |
| [`audio\drwav_bytes_to_s16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1332) | `DRWAV_API drwav_int16 drwav_bytes_to_s16 ( const drwav_uint8 * data )` |
| [`audio\drwav_bytes_to_s32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1334) | `DRWAV_API drwav_int32 drwav_bytes_to_s32 ( const drwav_uint8 * data )` |
| [`audio\drwav_bytes_to_s64`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1336) | `DRWAV_API drwav_int64 drwav_bytes_to_s64 ( const drwav_uint8 * data )` |
| [`audio\drwav_bytes_to_u16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1331) | `DRWAV_API drwav_uint16 drwav_bytes_to_u16 ( const drwav_uint8 * data )` |
| [`audio\drwav_bytes_to_u32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1333) | `DRWAV_API drwav_uint32 drwav_bytes_to_u32 ( const drwav_uint8 * data )` |
| [`audio\drwav_bytes_to_u64`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1335) | `DRWAV_API drwav_uint64 drwav_bytes_to_u64 ( const drwav_uint8 * data )` |
| [`audio\drwav_f32_to_s16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1153) | `DRWAV_API void drwav_f32_to_s16 ( drwav_int16 * pOut , const float * pIn , size_t sampleCount )` |
| [`audio\drwav_f32_to_s32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1223) | `DRWAV_API void drwav_f32_to_s32 ( drwav_int32 * pOut , const float * pIn , size_t sampleCount )` |
| [`audio\drwav_f64_to_f32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1191) | `DRWAV_API void drwav_f64_to_f32 ( float * pOut , const double * pIn , size_t sampleCount )` |
| [`audio\drwav_f64_to_s16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1156) | `DRWAV_API void drwav_f64_to_s16 ( drwav_int16 * pOut , const double * pIn , size_t sampleCount )` |
| [`audio\drwav_f64_to_s32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1226) | `DRWAV_API void drwav_f64_to_s32 ( drwav_int32 * pOut , const double * pIn , size_t sampleCount )` |
| [`audio\drwav_fmt_get_format`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L381) | `DRWAV_API drwav_uint16 drwav_fmt_get_format ( const drwav_fmt * pFMT )` |
| [`audio\drwav_fourcc_equal`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1343) | `DRWAV_API drwav_bool32 drwav_fourcc_equal ( const drwav_uint8 * a , const char * b )` |
| [`audio\drwav_free`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1328) | `DRWAV_API void drwav_free ( void * p , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_get_cursor_in_pcm_frames`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1100) | `DRWAV_API drwav_result drwav_get_cursor_in_pcm_frames ( drwav * pWav , drwav_uint64 * pCursor )` |
| [`audio\drwav_get_length_in_pcm_frames`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1105) | `DRWAV_API drwav_result drwav_get_length_in_pcm_frames ( drwav * pWav , drwav_uint64 * pLength )` |
| [`audio\drwav_guid_equal`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1340) | `DRWAV_API drwav_bool32 drwav_guid_equal ( const drwav_uint8 a [ 16 ] , const drwav_uint8 b [ 16 ] )` |
| [`audio\drwav_init`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L996) | `DRWAV_API drwav_bool32 drwav_init ( drwav * pWav , drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_ex`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L997) | `DRWAV_API drwav_bool32 drwav_init_ex ( drwav * pWav , drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , drwav_chunk_proc onChunk , void * pReadSeekTellUserData , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_file`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1247) | `DRWAV_API drwav_bool32 drwav_init_file ( drwav * pWav , const char * filename , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_file_ex`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1248) | `DRWAV_API drwav_bool32 drwav_init_file_ex ( drwav * pWav , const char * filename , drwav_chunk_proc onChunk , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_file_ex_w`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1250) | `DRWAV_API drwav_bool32 drwav_init_file_ex_w ( drwav * pWav , const wchar_t * filename , drwav_chunk_proc onChunk , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_file_w`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1249) | `DRWAV_API drwav_bool32 drwav_init_file_w ( drwav * pWav , const wchar_t * filename , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_file_with_metadata`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1251) | `DRWAV_API drwav_bool32 drwav_init_file_with_metadata ( drwav * pWav , const char * filename , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_file_with_metadata_w`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1252) | `DRWAV_API drwav_bool32 drwav_init_file_with_metadata_w ( drwav * pWav , const wchar_t * filename , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_file_write`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1262) | `DRWAV_API drwav_bool32 drwav_init_file_write ( drwav * pWav , const char * filename , const drwav_data_format * pFormat , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_file_write_sequential`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1263) | `DRWAV_API drwav_bool32 drwav_init_file_write_sequential ( drwav * pWav , const char * filename , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_file_write_sequential_pcm_frames`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1264) | `DRWAV_API drwav_bool32 drwav_init_file_write_sequential_pcm_frames ( drwav * pWav , const char * filename , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_file_write_sequential_pcm_frames_w`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1267) | `DRWAV_API drwav_bool32 drwav_init_file_write_sequential_pcm_frames_w ( drwav * pWav , const wchar_t * filename , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_file_write_sequential_w`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1266) | `DRWAV_API drwav_bool32 drwav_init_file_write_sequential_w ( drwav * pWav , const wchar_t * filename , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_file_write_w`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1265) | `DRWAV_API drwav_bool32 drwav_init_file_write_w ( drwav * pWav , const wchar_t * filename , const drwav_data_format * pFormat , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_memory`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1278) | `DRWAV_API drwav_bool32 drwav_init_memory ( drwav * pWav , const void * data , size_t dataSize , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_memory_ex`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1279) | `DRWAV_API drwav_bool32 drwav_init_memory_ex ( drwav * pWav , const void * data , size_t dataSize , drwav_chunk_proc onChunk , void * pChunkUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_memory_with_metadata`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1280) | `DRWAV_API drwav_bool32 drwav_init_memory_with_metadata ( drwav * pWav , const void * data , size_t dataSize , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_memory_write`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1290) | `DRWAV_API drwav_bool32 drwav_init_memory_write ( drwav * pWav , void * * ppData , size_t * pDataSize , const drwav_data_format * pFormat , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_memory_write_sequential`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1291) | `DRWAV_API drwav_bool32 drwav_init_memory_write_sequential ( drwav * pWav , void * * ppData , size_t * pDataSize , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_memory_write_sequential_pcm_frames`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1292) | `DRWAV_API drwav_bool32 drwav_init_memory_write_sequential_pcm_frames ( drwav * pWav , void * * ppData , size_t * pDataSize , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_with_metadata`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L998) | `DRWAV_API drwav_bool32 drwav_init_with_metadata ( drwav * pWav , drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , drwav_uint32 flags , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_write`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1020) | `DRWAV_API drwav_bool32 drwav_init_write ( drwav * pWav , const drwav_data_format * pFormat , drwav_write_proc onWrite , drwav_seek_proc onSeek , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_write_sequential`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1021) | `DRWAV_API drwav_bool32 drwav_init_write_sequential ( drwav * pWav , const drwav_data_format * pFormat , drwav_uint64 totalSampleCount , drwav_write_proc onWrite , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_write_sequential_pcm_frames`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1022) | `DRWAV_API drwav_bool32 drwav_init_write_sequential_pcm_frames ( drwav * pWav , const drwav_data_format * pFormat , drwav_uint64 totalPCMFrameCount , drwav_write_proc onWrite , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_init_write_with_metadata`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1023) | `DRWAV_API drwav_bool32 drwav_init_write_with_metadata ( drwav * pWav , const drwav_data_format * pFormat , drwav_write_proc onWrite , drwav_seek_proc onSeek , void * pUserData , const drwav_allocation_callbacks * pAllocationCallbacks , drwav_metadata * pMetadata , drwav_uint32 metadataCount )` |
| [`audio\drwav_mulaw_to_f32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1197) | `DRWAV_API void drwav_mulaw_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )` |
| [`audio\drwav_mulaw_to_s16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1162) | `DRWAV_API void drwav_mulaw_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )` |
| [`audio\drwav_mulaw_to_s32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1232) | `DRWAV_API void drwav_mulaw_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )` |
| [`audio\drwav_open_and_read_pcm_frames_f32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1302) | `DRWAV_API float * drwav_open_and_read_pcm_frames_f32 ( drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_open_and_read_pcm_frames_s16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1301) | `DRWAV_API drwav_int16 * drwav_open_and_read_pcm_frames_s16 ( drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_open_and_read_pcm_frames_s32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1303) | `DRWAV_API drwav_int32 * drwav_open_and_read_pcm_frames_s32 ( drwav_read_proc onRead , drwav_seek_proc onSeek , drwav_tell_proc onTell , void * pUserData , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_open_file_and_read_pcm_frames_f32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1311) | `DRWAV_API float * drwav_open_file_and_read_pcm_frames_f32 ( const char * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_open_file_and_read_pcm_frames_f32_w`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1314) | `DRWAV_API float * drwav_open_file_and_read_pcm_frames_f32_w ( const wchar_t * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_open_file_and_read_pcm_frames_s16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1310) | `DRWAV_API drwav_int16 * drwav_open_file_and_read_pcm_frames_s16 ( const char * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_open_file_and_read_pcm_frames_s16_w`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1313) | `DRWAV_API drwav_int16 * drwav_open_file_and_read_pcm_frames_s16_w ( const wchar_t * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_open_file_and_read_pcm_frames_s32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1312) | `DRWAV_API drwav_int32 * drwav_open_file_and_read_pcm_frames_s32 ( const char * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_open_file_and_read_pcm_frames_s32_w`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1315) | `DRWAV_API drwav_int32 * drwav_open_file_and_read_pcm_frames_s32_w ( const wchar_t * filename , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_open_memory_and_read_pcm_frames_f32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1323) | `DRWAV_API float * drwav_open_memory_and_read_pcm_frames_f32 ( const void * data , size_t dataSize , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_open_memory_and_read_pcm_frames_s16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1322) | `DRWAV_API drwav_int16 * drwav_open_memory_and_read_pcm_frames_s16 ( const void * data , size_t dataSize , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_open_memory_and_read_pcm_frames_s32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1324) | `DRWAV_API drwav_int32 * drwav_open_memory_and_read_pcm_frames_s32 ( const void * data , size_t dataSize , unsigned int * channelsOut , unsigned int * sampleRateOut , drwav_uint64 * totalFrameCountOut , const drwav_allocation_callbacks * pAllocationCallbacks )` |
| [`audio\drwav_read_pcm_frames`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1086) | `DRWAV_API drwav_uint64 drwav_read_pcm_frames ( drwav * pWav , drwav_uint64 framesToRead , void * pBufferOut )` |
| [`audio\drwav_read_pcm_frames_be`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1088) | `DRWAV_API drwav_uint64 drwav_read_pcm_frames_be ( drwav * pWav , drwav_uint64 framesToRead , void * pBufferOut )` |
| [`audio\drwav_read_pcm_frames_f32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1174) | `DRWAV_API drwav_uint64 drwav_read_pcm_frames_f32 ( drwav * pWav , drwav_uint64 framesToRead , float * pBufferOut )` |
| [`audio\drwav_read_pcm_frames_f32be`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1176) | `DRWAV_API drwav_uint64 drwav_read_pcm_frames_f32be ( drwav * pWav , drwav_uint64 framesToRead , float * pBufferOut )` |
| [`audio\drwav_read_pcm_frames_f32le`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1175) | `DRWAV_API drwav_uint64 drwav_read_pcm_frames_f32le ( drwav * pWav , drwav_uint64 framesToRead , float * pBufferOut )` |
| [`audio\drwav_read_pcm_frames_le`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1087) | `DRWAV_API drwav_uint64 drwav_read_pcm_frames_le ( drwav * pWav , drwav_uint64 framesToRead , void * pBufferOut )` |
| [`audio\drwav_read_pcm_frames_s16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1139) | `DRWAV_API drwav_uint64 drwav_read_pcm_frames_s16 ( drwav * pWav , drwav_uint64 framesToRead , drwav_int16 * pBufferOut )` |
| [`audio\drwav_read_pcm_frames_s16be`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1141) | `DRWAV_API drwav_uint64 drwav_read_pcm_frames_s16be ( drwav * pWav , drwav_uint64 framesToRead , drwav_int16 * pBufferOut )` |
| [`audio\drwav_read_pcm_frames_s16le`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1140) | `DRWAV_API drwav_uint64 drwav_read_pcm_frames_s16le ( drwav * pWav , drwav_uint64 framesToRead , drwav_int16 * pBufferOut )` |
| [`audio\drwav_read_pcm_frames_s32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1209) | `DRWAV_API drwav_uint64 drwav_read_pcm_frames_s32 ( drwav * pWav , drwav_uint64 framesToRead , drwav_int32 * pBufferOut )` |
| [`audio\drwav_read_pcm_frames_s32be`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1211) | `DRWAV_API drwav_uint64 drwav_read_pcm_frames_s32be ( drwav * pWav , drwav_uint64 framesToRead , drwav_int32 * pBufferOut )` |
| [`audio\drwav_read_pcm_frames_s32le`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1210) | `DRWAV_API drwav_uint64 drwav_read_pcm_frames_s32le ( drwav * pWav , drwav_uint64 framesToRead , drwav_int32 * pBufferOut )` |
| [`audio\drwav_read_raw`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1070) | `DRWAV_API size_t drwav_read_raw ( drwav * pWav , size_t bytesToRead , void * pBufferOut )` |
| [`audio\drwav_s16_to_f32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1182) | `DRWAV_API void drwav_s16_to_f32 ( float * pOut , const drwav_int16 * pIn , size_t sampleCount )` |
| [`audio\drwav_s16_to_s32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1217) | `DRWAV_API void drwav_s16_to_s32 ( drwav_int32 * pOut , const drwav_int16 * pIn , size_t sampleCount )` |
| [`audio\drwav_s24_to_f32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1185) | `DRWAV_API void drwav_s24_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )` |
| [`audio\drwav_s24_to_s16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1147) | `DRWAV_API void drwav_s24_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )` |
| [`audio\drwav_s24_to_s32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1220) | `DRWAV_API void drwav_s24_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )` |
| [`audio\drwav_s32_to_f32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1188) | `DRWAV_API void drwav_s32_to_f32 ( float * pOut , const drwav_int32 * pIn , size_t sampleCount )` |
| [`audio\drwav_s32_to_s16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1150) | `DRWAV_API void drwav_s32_to_s16 ( drwav_int16 * pOut , const drwav_int32 * pIn , size_t sampleCount )` |
| [`audio\drwav_seek_to_pcm_frame`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1095) | `DRWAV_API drwav_bool32 drwav_seek_to_pcm_frame ( drwav * pWav , drwav_uint64 targetFrameIndex )` |
| [`audio\drwav_take_ownership_of_metadata`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1047) | `DRWAV_API drwav_metadata * drwav_take_ownership_of_metadata ( drwav * pWav )` |
| [`audio\drwav_target_write_size_bytes`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1038) | `DRWAV_API drwav_uint64 drwav_target_write_size_bytes ( const drwav_data_format * pFormat , drwav_uint64 totalFrameCount , drwav_metadata * pMetadata , drwav_uint32 metadataCount )` |
| [`audio\drwav_u8_to_f32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1179) | `DRWAV_API void drwav_u8_to_f32 ( float * pOut , const drwav_uint8 * pIn , size_t sampleCount )` |
| [`audio\drwav_u8_to_s16`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1144) | `DRWAV_API void drwav_u8_to_s16 ( drwav_int16 * pOut , const drwav_uint8 * pIn , size_t sampleCount )` |
| [`audio\drwav_u8_to_s32`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1214) | `DRWAV_API void drwav_u8_to_s32 ( drwav_int32 * pOut , const drwav_uint8 * pIn , size_t sampleCount )` |
| [`audio\drwav_uninit`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1054) | `DRWAV_API drwav_result drwav_uninit ( drwav * pWav )` |
| [`audio\drwav_version`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L294) | `DRWAV_API void drwav_version ( drwav_uint32 * pMajor , drwav_uint32 * pMinor , drwav_uint32 * pRevision )` |
| [`audio\drwav_version_string`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L295) | `DRWAV_API const char * drwav_version_string ( void )` |
| [`audio\drwav_write_pcm_frames`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1123) | `DRWAV_API drwav_uint64 drwav_write_pcm_frames ( drwav * pWav , drwav_uint64 framesToWrite , const void * pData )` |
| [`audio\drwav_write_pcm_frames_be`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1125) | `DRWAV_API drwav_uint64 drwav_write_pcm_frames_be ( drwav * pWav , drwav_uint64 framesToWrite , const void * pData )` |
| [`audio\drwav_write_pcm_frames_le`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1124) | `DRWAV_API drwav_uint64 drwav_write_pcm_frames_le ( drwav * pWav , drwav_uint64 framesToWrite , const void * pData )` |
| [`audio\drwav_write_raw`](../../third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1113) | `DRWAV_API size_t drwav_write_raw ( drwav * pWav , size_t bytesToWrite , const void * pData )` |

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
