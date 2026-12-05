# Input and output

Input and output — the SDL 3 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Purpose and use |
| --- | --- |
| `asyncio`, `context`, `src` | The open input stream; AsyncIO submits through a queue, while IOStream reads directly. |
| `ptr`, `offset`, `size` | Ptr is the output buffer with size bytes. Offset is the AsyncIO byte position; ReadIO reads at the current position and returns bytes read. |
| `value` | Output for one number. U/S selects signedness, the number is the bit width, and BE/LE is input byte order. |
| `queue`, `userdata` | Queue receives the asynchronous result together with userdata; keep the output buffer alive until completion. |

- [`io\SDL_ReadAsyncIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52552) — Start an async read.
- [`io\SDL_ReadIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52569) — Read from a data source.
- [`io\SDL_ReadS16BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52597)
- [`io\SDL_ReadS16LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52610)
- [`io\SDL_ReadS32BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52623)
- [`io\SDL_ReadS32LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52636)
- [`io\SDL_ReadS64BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52649)
- [`io\SDL_ReadS64LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52662)
- [`io\SDL_ReadS8`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52675)
- [`io\SDL_ReadU16BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52739)
- [`io\SDL_ReadU16LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52752)
- [`io\SDL_ReadU32BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52765)
- [`io\SDL_ReadU32LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52778)
- [`io\SDL_ReadU64BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52791)
- [`io\SDL_ReadU64LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52804)
- [`io\SDL_ReadU8`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52817)

<a id="purpose-writing"></a>
## Writing

Writing sends prepared data and reports how much of the operation completed.

| Arguments | Purpose and use |
| --- | --- |
| `context`, `asyncio`, `dst` | The open destination stream; FlushIO passes buffered data to the underlying stream. |
| `ptr`, `offset`, `size` | Ptr holds size input bytes. AsyncIO writes at the byte offset; WriteIO writes at the current position and returns bytes written. |
| `value` | The number to write is passed by value; U/S, the width and BE/LE in the name select its binary representation. |
| `queue`, `userdata` | Queue receives the result and userdata. Keep ptr alive until the asynchronous write completes. |

- [`io\SDL_FlushIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45915)
- [`io\SDL_WriteAsyncIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56982) — Start an async write.
- [`io\SDL_WriteIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56999) — Write to an SDL_IOStream data stream.
- [`io\SDL_WriteS16BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57013)
- [`io\SDL_WriteS16LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57026)
- [`io\SDL_WriteS32BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57039)
- [`io\SDL_WriteS32LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57052)
- [`io\SDL_WriteS64BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57065)
- [`io\SDL_WriteS64LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57078)
- [`io\SDL_WriteS8`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57091)
- [`io\SDL_WriteU16BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57155)
- [`io\SDL_WriteU16LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57168)
- [`io\SDL_WriteU32BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57181)
- [`io\SDL_WriteU32LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57194)
- [`io\SDL_WriteU64BE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57207)
- [`io\SDL_WriteU64LE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57220)
- [`io\SDL_WriteU8`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57233)

<a id="purpose-devices"></a>
## Opening, devices and options

Opening selects a source or destination and creates state for subsequent operations.

| Arguments | Purpose and use |
| --- | --- |
| `asyncio`, `context` | The open stream to close or query for size or position. Size and Tell return bytes. |
| `userdata`, `iface` | OpenIO takes an SDL_IOStreamInterface operation table and data passed to its handlers. CloseAsyncIO returns userdata with its result. |
| `offset`, `whence` | SeekIO moves by offset bytes relative to the start, current position or end selected by whence. |
| `flush`, `queue` | CloseAsyncIO sends the close result to queue; flush requests flushing data to persistent storage before closing. |

- [`io\SDL_CloseAsyncIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44174) — Close and free any allocated resources for an async I/O object.
- [`io\SDL_CloseIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44237) — Close and free an allocated SDL_IOStream structure.
- [`io\SDL_GetAsyncIOSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46402) — Use this function to get the size of the data stream in an SDL_AsyncIO.
- [`io\SDL_GetIOSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48123)
- [`io\SDL_OpenIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52151) — Create a custom SDL_IOStream.
- [`io\SDL_SeekIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53898)
- [`io\SDL_TellIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56245)

<a id="purpose-async"></a>
## Asynchronous operations and results

A submitted operation completes later; obtain its result through a queue or the specified notification.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `file`, `mode` | File is a path; mode selects reading/writing when opening. LoadFile returns a new buffer, while SaveFile writes supplied data. |
| `mem`, `size` | IOFromMem uses the supplied size-byte buffer for reading and writing; IOFromConstMem opens it for reading. Keep external memory available until the stream is closed. |
| `context`, `fmt`, `varargs`, `ap` | IOprintf/IOvprintf writes formatted text to context. Fmt is the format; varargs or ap supplies matching values. |
| `src`, `closeio` | The stream for LoadFile_IO/SaveFile_IO; closeio selects closing it after the operation. |
| `datasize`, `data` | In SaveFile, data and datasize are input bytes and their count. In LoadFile, datasize is an output pointer receiving the new buffer length. |
| `queue`, `userdata`, `outcome`, `timeoutMS` | The queue receives asynchronous operations; outcome receives a waited-for result, including userdata. TimeoutMS is milliseconds; -1 waits indefinitely. SignalAsyncIOQueue interrupts a wait. |

- [`io\SDL_AsyncIOFromFile`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43586) — Use this function to create a new SDL_AsyncIO object for reading from and/or writing to a named file.
- [`io\SDL_IOFromConstMem`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51155) — Use this function to prepare a read-only memory buffer for use with SDL_IOStream.
- [`io\SDL_IOFromDynamicMem`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51168) — Use this function to create an SDL_IOStream that is backed by dynamically allocated memory.
- [`io\SDL_IOFromFile`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51179) — Use this function to create a new SDL_IOStream structure for reading from and/or writing to a named file.
- [`io\SDL_IOFromMem`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51192) — Use this function to prepare a read-write memory buffer for use with SDL_IOStream.
- [`io\SDL_IOprintf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51205)
- [`io\SDL_IOvprintf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51219)
- [`io\SDL_LoadFile`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51484) — Load all the data from a file path.
- [`io\SDL_LoadFileAsync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51497) — Load all the data from a file path, asynchronously.
- [`io\SDL_LoadFile_IO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51511)
- [`io\SDL_SaveFile`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53804) — Save all the data into a file path.
- [`io\SDL_SaveFile_IO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53818)
- [`io\SDL_SignalAsyncIOQueue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55961) — Wake up any threads that are blocking in SDL_WaitAsyncIOResult().
- [`io\SDL_WaitAsyncIOResult`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56745)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

No arguments. Creates an AsyncIO queue for submitting operations and receiving their results.

- [`io\SDL_CreateAsyncIOQueue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44534) — Create a task queue for tracking multiple I/O operations.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

Queue is a queue created by SDL_CreateAsyncIOQueue; DestroyAsyncIOQueue releases it.

- [`io\SDL_DestroyAsyncIOQueue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45222) — Destroy a previously-created async I/O task queue.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `context` | The IOStream whose properties or last-operation status is queried. |
| `queue`, `outcome` | GetAsyncIOResult retrieves a completed result from queue without waiting and writes outcome; the bool result reports whether one was obtained. |

- [`io\SDL_GetAsyncIOResult`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46389)
- [`io\SDL_GetIOProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48111)
- [`io\SDL_GetIOStatus`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48135)

<a id="base-output"></a>
## Output and diagnostics

| Method | Action |
| --- | --- |
| `print` | Output the supplied values under the output contract. |
| `log`, `error` | Record an observation or diagnostic under the selected contract. |

[All operator groups](../operators.en.md)
