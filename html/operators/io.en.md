# Input and output

Input and output — the SDL 3 library.

[All operator groups](../operators.en.md)

Group: `io`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

## Related groups

- [Devices](io-device.en.md) — `io\device`.
- [Input devices](io-input.en.md) — `io\input`.

## Contents

- [Reading](#purpose-reading)
- [Writing](#purpose-writing)
- [Opening, devices and options](#purpose-devices)
- [Asynchronous operations and results](#purpose-async)

<a id="purpose-reading"></a>
## Reading

- [`io\SDL_ReadAsyncIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5710) — Start an async read.
- [`io\SDL_ReadIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5714) — Read from a data source.
- [`io\SDL_ReadS16BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5719)
- [`io\SDL_ReadS16LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5720)
- [`io\SDL_ReadS32BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5721)
- [`io\SDL_ReadS32LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5722)
- [`io\SDL_ReadS64BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5723)
- [`io\SDL_ReadS64LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5724)
- [`io\SDL_ReadS8`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5725)
- [`io\SDL_ReadU16BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5729)
- [`io\SDL_ReadU16LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5730)
- [`io\SDL_ReadU32BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5731)
- [`io\SDL_ReadU32LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5732)
- [`io\SDL_ReadU64BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5733)
- [`io\SDL_ReadU64LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5734)
- [`io\SDL_ReadU8`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5735)

<a id="purpose-writing"></a>
## Writing

- [`io\SDL_FlushIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4931)
- [`io\SDL_WriteAsyncIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6162) — Start an async write.
- [`io\SDL_WriteIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6166) — Write to an SDL_IOStream data stream.
- [`io\SDL_WriteS16BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6170)
- [`io\SDL_WriteS16LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6171)
- [`io\SDL_WriteS32BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6172)
- [`io\SDL_WriteS32LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6173)
- [`io\SDL_WriteS64BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6174)
- [`io\SDL_WriteS64LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6175)
- [`io\SDL_WriteS8`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6176)
- [`io\SDL_WriteU16BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6180)
- [`io\SDL_WriteU16LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6181)
- [`io\SDL_WriteU32BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6182)
- [`io\SDL_WriteU32LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6183)
- [`io\SDL_WriteU64BE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6184)
- [`io\SDL_WriteU64LE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6185)
- [`io\SDL_WriteU8`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6186)

<a id="purpose-devices"></a>
## Opening, devices and options

- [`io\SDL_CloseAsyncIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4748) — Close and free any allocated resources for an async I/O object.
- [`io\SDL_CloseIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4753) — Close and free an allocated SDL_IOStream structure.
- [`io\SDL_GetAsyncIOSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5031) — Use this function to get the size of the data stream in an SDL_AsyncIO.
- [`io\SDL_GetIOSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5180)
- [`io\SDL_OpenIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5653) — Create a custom SDL_IOStream.
- [`io\SDL_SeekIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5861)
- [`io\SDL_TellIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6076)

<a id="purpose-async"></a>
## Asynchronous operations and results

- [`io\SDL_AsyncIOFromFile`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4667) — Use this function to create a new SDL_AsyncIO object for reading from and/or writing to a named file.
- [`io\SDL_CreateAsyncIOQueue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4782) — Create a task queue for tracking multiple I/O operations.
- [`io\SDL_DestroyAsyncIOQueue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4857) — Destroy a previously-created async I/O task queue.
- [`io\SDL_GetAsyncIOResult`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5030)
- [`io\SDL_GetIOProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5179)
- [`io\SDL_GetIOStatus`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5181)
- [`io\SDL_IOFromConstMem`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5472) — Use this function to prepare a read-only memory buffer for use with SDL_IOStream.
- [`io\SDL_IOFromDynamicMem`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5473) — Use this function to create an SDL_IOStream that is backed by dynamically allocated memory.
- [`io\SDL_IOFromFile`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5474) — Use this function to create a new SDL_IOStream structure for reading from and/or writing to a named file.
- [`io\SDL_IOFromMem`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5475) — Use this function to prepare a read-write memory buffer for use with SDL_IOStream.
- [`io\SDL_IOprintf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5476)
- [`io\SDL_IOvprintf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5477)
- [`io\SDL_LoadFile`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5563) — Load all the data from a file path.
- [`io\SDL_LoadFileAsync`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5564) — Load all the data from a file path, asynchronously.
- [`io\SDL_LoadFile_IO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5565)
- [`io\SDL_SaveFile`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5854) — Save all the data into a file path.
- [`io\SDL_SaveFile_IO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5855)
- [`io\SDL_SignalAsyncIOQueue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6033) — Wake up any threads that are blocking in SDL_WaitAsyncIOResult().
- [`io\SDL_WaitAsyncIOResult`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6143)

<a id="base-output"></a>
## Output and diagnostics

| Method | Action |
| --- | --- |
| `print` | Output the supplied values under the output contract. |
| `log`, `error` | Record an observation or diagnostic under the selected contract. |

[All operator groups](../operators.en.md)
