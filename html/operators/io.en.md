# Input and output

[All operator groups](../operators.en.md)

Group: `io`.

## Related groups

- [Devices](io-device.en.md) — `io\device`.
- [Input devices](io-input.en.md) — `io\input`.

<a id="library-platform-extra-sdl3"></a>
## SDL3

SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities.

[Library help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `SDL3/SDL_asyncio.h`

| Operation | Reference and C signature |
| --- | --- |
| [`io\SDL_AsyncIOFromFile`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L224) | Use this function to create a new SDL\_AsyncIO object for reading from and/or writing to a named file. `extern SDL_DECLSPEC SDL_AsyncIO * SDLCALL SDL_AsyncIOFromFile ( const char * file , const char * mode )` |
| [`io\SDL_CloseAsyncIO`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L365) | Close and free any allocated resources for an async I/O object. `extern SDL_DECLSPEC bool SDLCALL SDL_CloseAsyncIO ( SDL_AsyncIO * asyncio , bool flush , SDL_AsyncIOQueue * queue , void * userdata )` |
| [`io\SDL_CreateAsyncIOQueue`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L384) | Create a task queue for tracking multiple I/O operations. `extern SDL_DECLSPEC SDL_AsyncIOQueue * SDLCALL SDL_CreateAsyncIOQueue ( void )` |
| [`io\SDL_DestroyAsyncIOQueue`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L414) | Destroy a previously-created async I/O task queue. `extern SDL_DECLSPEC void SDLCALL SDL_DestroyAsyncIOQueue ( SDL_AsyncIOQueue * queue )` |
| [`io\SDL_GetAsyncIOResult`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L440) | `extern SDL_DECLSPEC bool SDLCALL SDL_GetAsyncIOResult ( SDL_AsyncIOQueue * queue , SDL_AsyncIOOutcome * outcome )` |
| [`io\SDL_GetAsyncIOSize`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L241) | Use this function to get the size of the data stream in an SDL\_AsyncIO. `extern SDL_DECLSPEC Sint64 SDLCALL SDL_GetAsyncIOSize ( SDL_AsyncIO * asyncio )` |
| [`io\SDL_LoadFileAsync`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L542) | Load all the data from a file path, asynchronously. `extern SDL_DECLSPEC bool SDLCALL SDL_LoadFileAsync ( const char * file , SDL_AsyncIOQueue * queue , void * userdata )` |
| [`io\SDL_ReadAsyncIO`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L279) | Start an async read. `extern SDL_DECLSPEC bool SDLCALL SDL_ReadAsyncIO ( SDL_AsyncIO * asyncio , void * ptr , Uint64 offset , Uint64 size , SDL_AsyncIOQueue * queue , void * userdata )` |
| [`io\SDL_SignalAsyncIOQueue`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L508) | Wake up any threads that are blocking in SDL\_WaitAsyncIOResult(). `extern SDL_DECLSPEC void SDLCALL SDL_SignalAsyncIOQueue ( SDL_AsyncIOQueue * queue )` |
| [`io\SDL_WaitAsyncIOResult`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L484) | `extern SDL_DECLSPEC bool SDLCALL SDL_WaitAsyncIOResult ( SDL_AsyncIOQueue * queue , SDL_AsyncIOOutcome * outcome , Sint32 timeoutMS )` |
| [`io\SDL_WriteAsyncIO`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L316) | Start an async write. `extern SDL_DECLSPEC bool SDLCALL SDL_WriteAsyncIO ( SDL_AsyncIO * asyncio , void * ptr , Uint64 offset , Uint64 size , SDL_AsyncIOQueue * queue , void * userdata )` |

#### `SDL3/SDL_iostream.h`

| Operation | Reference and C signature |
| --- | --- |
| [`io\SDL_CloseIO`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L478) | Close and free an allocated SDL\_IOStream structure. `extern SDL_DECLSPEC bool SDLCALL SDL_CloseIO ( SDL_IOStream * context )` |
| [`io\SDL_FlushIO`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L701) | `extern SDL_DECLSPEC bool SDLCALL SDL_FlushIO ( SDL_IOStream * context )` |
| [`io\SDL_GetIOProperties`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L491) | `extern SDL_DECLSPEC SDL_PropertiesID SDLCALL SDL_GetIOProperties ( SDL_IOStream * context )` |
| [`io\SDL_GetIOSize`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L525) | `extern SDL_DECLSPEC Sint64 SDLCALL SDL_GetIOSize ( SDL_IOStream * context )` |
| [`io\SDL_GetIOStatus`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L511) | `extern SDL_DECLSPEC SDL_IOStatus SDLCALL SDL_GetIOStatus ( SDL_IOStream * context )` |
| [`io\SDL_IOFromConstMem`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L381) | Use this function to prepare a read-only memory buffer for use with SDL\_IOStream. `extern SDL_DECLSPEC SDL_IOStream * SDLCALL SDL_IOFromConstMem ( const void * mem , size_t size )` |
| [`io\SDL_IOFromDynamicMem`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L411) | Use this function to create an SDL\_IOStream that is backed by dynamically allocated memory. `extern SDL_DECLSPEC SDL_IOStream * SDLCALL SDL_IOFromDynamicMem ( void )` |
| [`io\SDL_IOFromFile`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L278) | Use this function to create a new SDL\_IOStream structure for reading from and/or writing to a named file. `extern SDL_DECLSPEC SDL_IOStream * SDLCALL SDL_IOFromFile ( const char * file , const char * mode )` |
| [`io\SDL_IOFromMem`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L330) | Use this function to prepare a read-write memory buffer for use with SDL\_IOStream. `extern SDL_DECLSPEC SDL_IOStream * SDLCALL SDL_IOFromMem ( void * mem , size_t size )` |
| [`io\SDL_IOprintf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L661) | `extern SDL_DECLSPEC size_t SDLCALL SDL_IOprintf ( SDL_IOStream * context , SDL_PRINTF_FORMAT_STRING const char * fmt , ... ) SDL_PRINTF_VARARG_FUNC ( 2 )` |
| [`io\SDL_IOvprintf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L681) | `extern SDL_DECLSPEC size_t SDLCALL SDL_IOvprintf ( SDL_IOStream * context , SDL_PRINTF_FORMAT_STRING const char * fmt , va_list ap ) SDL_PRINTF_VARARG_FUNCV ( 2 )` |
| [`io\SDL_LoadFile`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L750) | Load all the data from a file path. `extern SDL_DECLSPEC void * SDLCALL SDL_LoadFile ( const char * file , size_t * datasize )` |
| [`io\SDL_LoadFile_IO`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L727) | `extern SDL_DECLSPEC void * SDLCALL SDL_LoadFile_IO ( SDL_IOStream * src , size_t * datasize , bool closeio )` |
| [`io\SDL_OpenIO`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L446) | Create a custom SDL\_IOStream. `extern SDL_DECLSPEC SDL_IOStream * SDLCALL SDL_OpenIO ( const SDL_IOStreamInterface * iface , void * userdata )` |
| [`io\SDL_ReadIO`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L604) | Read from a data source. `extern SDL_DECLSPEC size_t SDLCALL SDL_ReadIO ( SDL_IOStream * context , void * ptr , size_t size )` |
| [`io\SDL_ReadS16BE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L927) | `extern SDL_DECLSPEC bool SDLCALL SDL_ReadS16BE ( SDL_IOStream * src , Sint16 * value )` |
| [`io\SDL_ReadS16LE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L881) | `extern SDL_DECLSPEC bool SDLCALL SDL_ReadS16LE ( SDL_IOStream * src , Sint16 * value )` |
| [`io\SDL_ReadS32BE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1019) | `extern SDL_DECLSPEC bool SDLCALL SDL_ReadS32BE ( SDL_IOStream * src , Sint32 * value )` |
| [`io\SDL_ReadS32LE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L973) | `extern SDL_DECLSPEC bool SDLCALL SDL_ReadS32LE ( SDL_IOStream * src , Sint32 * value )` |
| [`io\SDL_ReadS64BE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1111) | `extern SDL_DECLSPEC bool SDLCALL SDL_ReadS64BE ( SDL_IOStream * src , Sint64 * value )` |
| [`io\SDL_ReadS64LE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1065) | `extern SDL_DECLSPEC bool SDLCALL SDL_ReadS64LE ( SDL_IOStream * src , Sint64 * value )` |
| [`io\SDL_ReadS8`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L835) | `extern SDL_DECLSPEC bool SDLCALL SDL_ReadS8 ( SDL_IOStream * src , Sint8 * value )` |
| [`io\SDL_ReadU16BE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L904) | `extern SDL_DECLSPEC bool SDLCALL SDL_ReadU16BE ( SDL_IOStream * src , Uint16 * value )` |
| [`io\SDL_ReadU16LE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L858) | `extern SDL_DECLSPEC bool SDLCALL SDL_ReadU16LE ( SDL_IOStream * src , Uint16 * value )` |
| [`io\SDL_ReadU32BE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L996) | `extern SDL_DECLSPEC bool SDLCALL SDL_ReadU32BE ( SDL_IOStream * src , Uint32 * value )` |
| [`io\SDL_ReadU32LE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L950) | `extern SDL_DECLSPEC bool SDLCALL SDL_ReadU32LE ( SDL_IOStream * src , Uint32 * value )` |
| [`io\SDL_ReadU64BE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1088) | `extern SDL_DECLSPEC bool SDLCALL SDL_ReadU64BE ( SDL_IOStream * src , Uint64 * value )` |
| [`io\SDL_ReadU64LE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1042) | `extern SDL_DECLSPEC bool SDLCALL SDL_ReadU64LE ( SDL_IOStream * src , Uint64 * value )` |
| [`io\SDL_ReadU8`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L816) | `extern SDL_DECLSPEC bool SDLCALL SDL_ReadU8 ( SDL_IOStream * src , Uint8 * value )` |
| [`io\SDL_SaveFile`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L790) | Save all the data into a file path. `extern SDL_DECLSPEC bool SDLCALL SDL_SaveFile ( const char * file , const void * data , size_t datasize )` |
| [`io\SDL_SaveFile_IO`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L771) | `extern SDL_DECLSPEC bool SDLCALL SDL_SaveFile_IO ( SDL_IOStream * src , const void * data , size_t datasize , bool closeio )` |
| [`io\SDL_SeekIO`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L554) | `extern SDL_DECLSPEC Sint64 SDLCALL SDL_SeekIO ( SDL_IOStream * context , Sint64 offset , SDL_IOWhence whence )` |
| [`io\SDL_TellIO`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L574) | `extern SDL_DECLSPEC Sint64 SDLCALL SDL_TellIO ( SDL_IOStream * context )` |
| [`io\SDL_WriteIO`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L640) | Write to an SDL\_IOStream data stream. `extern SDL_DECLSPEC size_t SDLCALL SDL_WriteIO ( SDL_IOStream * context , const void * ptr , size_t size )` |
| [`io\SDL_WriteS16BE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1221) | `extern SDL_DECLSPEC bool SDLCALL SDL_WriteS16BE ( SDL_IOStream * dst , Sint16 value )` |
| [`io\SDL_WriteS16LE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1185) | `extern SDL_DECLSPEC bool SDLCALL SDL_WriteS16LE ( SDL_IOStream * dst , Sint16 value )` |
| [`io\SDL_WriteS32BE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1295) | `extern SDL_DECLSPEC bool SDLCALL SDL_WriteS32BE ( SDL_IOStream * dst , Sint32 value )` |
| [`io\SDL_WriteS32LE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1259) | `extern SDL_DECLSPEC bool SDLCALL SDL_WriteS32LE ( SDL_IOStream * dst , Sint32 value )` |
| [`io\SDL_WriteS64BE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1369) | `extern SDL_DECLSPEC bool SDLCALL SDL_WriteS64BE ( SDL_IOStream * dst , Sint64 value )` |
| [`io\SDL_WriteS64LE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1333) | `extern SDL_DECLSPEC bool SDLCALL SDL_WriteS64LE ( SDL_IOStream * dst , Sint64 value )` |
| [`io\SDL_WriteS8`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1147) | `extern SDL_DECLSPEC bool SDLCALL SDL_WriteS8 ( SDL_IOStream * dst , Sint8 value )` |
| [`io\SDL_WriteU16BE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1203) | `extern SDL_DECLSPEC bool SDLCALL SDL_WriteU16BE ( SDL_IOStream * dst , Uint16 value )` |
| [`io\SDL_WriteU16LE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1166) | `extern SDL_DECLSPEC bool SDLCALL SDL_WriteU16LE ( SDL_IOStream * dst , Uint16 value )` |
| [`io\SDL_WriteU32BE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1277) | `extern SDL_DECLSPEC bool SDLCALL SDL_WriteU32BE ( SDL_IOStream * dst , Uint32 value )` |
| [`io\SDL_WriteU32LE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1240) | `extern SDL_DECLSPEC bool SDLCALL SDL_WriteU32LE ( SDL_IOStream * dst , Uint32 value )` |
| [`io\SDL_WriteU64BE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1351) | `extern SDL_DECLSPEC bool SDLCALL SDL_WriteU64BE ( SDL_IOStream * dst , Uint64 value )` |
| [`io\SDL_WriteU64LE`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1314) | `extern SDL_DECLSPEC bool SDLCALL SDL_WriteU64LE ( SDL_IOStream * dst , Uint64 value )` |
| [`io\SDL_WriteU8`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1133) | `extern SDL_DECLSPEC bool SDLCALL SDL_WriteU8 ( SDL_IOStream * dst , Uint8 value )` |

[All operator groups](../operators.en.md)
