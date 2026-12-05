# Input and output

Input and output — the SDL 3 library.

[All operator groups](../operators.en.md)

Group: `io`.

I/O connects a program to a stream or device. Open the source or destination, then read and write blocks while tracking the number of bytes actually transferred; close the resource after use.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

Reading returns data and the length actually received; handle end of input and errors according to the method result.

- `io\SDL_ReadAsyncIO` — Start an async read.
- `io\SDL_ReadIO` — Read from a data source.
- `io\SDL_ReadS16BE`
- `io\SDL_ReadS16LE`
- `io\SDL_ReadS32BE`
- `io\SDL_ReadS32LE`
- `io\SDL_ReadS64BE`
- `io\SDL_ReadS64LE`
- `io\SDL_ReadS8`
- `io\SDL_ReadU16BE`
- `io\SDL_ReadU16LE`
- `io\SDL_ReadU32BE`
- `io\SDL_ReadU32LE`
- `io\SDL_ReadU64BE`
- `io\SDL_ReadU64LE`
- `io\SDL_ReadU8`

<a id="purpose-writing"></a>
## Writing

Writing sends prepared data and reports how much of the operation completed.

- `io\SDL_FlushIO`
- `io\SDL_WriteAsyncIO` — Start an async write.
- `io\SDL_WriteIO` — Write to an SDL_IOStream data stream.
- `io\SDL_WriteS16BE`
- `io\SDL_WriteS16LE`
- `io\SDL_WriteS32BE`
- `io\SDL_WriteS32LE`
- `io\SDL_WriteS64BE`
- `io\SDL_WriteS64LE`
- `io\SDL_WriteS8`
- `io\SDL_WriteU16BE`
- `io\SDL_WriteU16LE`
- `io\SDL_WriteU32BE`
- `io\SDL_WriteU32LE`
- `io\SDL_WriteU64BE`
- `io\SDL_WriteU64LE`
- `io\SDL_WriteU8`

<a id="purpose-devices"></a>
## Opening, devices and options

Opening selects a source or destination and creates state for subsequent operations.

- `io\SDL_CloseAsyncIO` — Close and free any allocated resources for an async I/O object.
- `io\SDL_CloseIO` — Close and free an allocated SDL_IOStream structure.
- `io\SDL_GetAsyncIOSize` — Use this function to get the size of the data stream in an SDL_AsyncIO.
- `io\SDL_GetIOSize`
- `io\SDL_OpenIO` — Create a custom SDL_IOStream.
- `io\SDL_SeekIO`
- `io\SDL_TellIO`

<a id="purpose-async"></a>
## Asynchronous operations and results

A submitted operation completes later; obtain its result through a queue or the specified notification.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `io\SDL_AsyncIOFromFile` — Use this function to create a new SDL_AsyncIO object for reading from and/or writing to a named file.
- `io\SDL_IOFromConstMem` — Use this function to prepare a read-only memory buffer for use with SDL_IOStream.
- `io\SDL_IOFromDynamicMem` — Use this function to create an SDL_IOStream that is backed by dynamically allocated memory.
- `io\SDL_IOFromFile` — Use this function to create a new SDL_IOStream structure for reading from and/or writing to a named file.
- `io\SDL_IOFromMem` — Use this function to prepare a read-write memory buffer for use with SDL_IOStream.
- `io\SDL_IOprintf`
- `io\SDL_IOvprintf`
- `io\SDL_LoadFile` — Load all the data from a file path.
- `io\SDL_LoadFileAsync` — Load all the data from a file path, asynchronously.
- `io\SDL_LoadFile_IO`
- `io\SDL_SaveFile` — Save all the data into a file path.
- `io\SDL_SaveFile_IO`
- `io\SDL_SignalAsyncIOQueue` — Wake up any threads that are blocking in SDL_WaitAsyncIOResult().
- `io\SDL_WaitAsyncIOResult`

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `io\SDL_CreateAsyncIOQueue` — Create a task queue for tracking multiple I/O operations.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `io\SDL_DestroyAsyncIOQueue` — Destroy a previously-created async I/O task queue.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `io\SDL_GetAsyncIOResult`
- `io\SDL_GetIOProperties`
- `io\SDL_GetIOStatus`

<a id="base-output"></a>
## Output and diagnostics

| Method | Action |
| --- | --- |
| `print` | Output the supplied values under the output contract. |
| `log`, `error` | Record an observation or diagnostic under the selected contract. |

[All operator groups](../operators.en.md)
