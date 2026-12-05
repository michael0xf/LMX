# Input and output

Input and output — the SDL 3 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `io`.

I/O connects a program to a stream or device. Open the source or destination, then read and write blocks while tracking the number of bytes actually transferred; close the resource after use.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/io.lm2#L4363) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`io\ReadAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4530) — Start an async read.
- [`io\ReadIO`](../../docs/core_catalog/bindings/io.lm2#L4548) — Read from a data source.
- [`io\ReadS16BE`](../../docs/core_catalog/bindings/io.lm2#L4744)
- [`io\ReadS16LE`](../../docs/core_catalog/bindings/io.lm2#L4749)
- [`io\ReadS32BE`](../../docs/core_catalog/bindings/io.lm2#L4754)
- [`io\ReadS32LE`](../../docs/core_catalog/bindings/io.lm2#L4759)
- [`io\ReadS64BE`](../../docs/core_catalog/bindings/io.lm2#L4764)
- [`io\ReadS64LE`](../../docs/core_catalog/bindings/io.lm2#L4769)
- [`io\ReadS8`](../../docs/core_catalog/bindings/io.lm2#L4774)
- [`io\ReadU16BE`](../../docs/core_catalog/bindings/io.lm2#L4779)
- [`io\ReadU16LE`](../../docs/core_catalog/bindings/io.lm2#L4784)
- [`io\ReadU32BE`](../../docs/core_catalog/bindings/io.lm2#L4789)
- [`io\ReadU32LE`](../../docs/core_catalog/bindings/io.lm2#L4794)
- [`io\ReadU64BE`](../../docs/core_catalog/bindings/io.lm2#L4799)
- [`io\ReadU64LE`](../../docs/core_catalog/bindings/io.lm2#L4804)
- [`io\ReadU8`](../../docs/core_catalog/bindings/io.lm2#L4809)

<a id="purpose-writing"></a>
## Writing

Writing sends prepared data and reports how much of the operation completed.

| Arguments | Purpose and use |
| --- | --- |
| `context`, `asyncio`, `dst` | The open destination stream; FlushIO passes buffered data to the underlying stream. |
| `ptr`, `offset`, `size` | Ptr holds size input bytes. AsyncIO writes at the byte offset; WriteIO writes at the current position and returns bytes written. |
| `value` | The number to write is passed by value; U/S, the width and BE/LE in the name select its binary representation. |
| `queue`, `userdata` | Queue receives the result and userdata. Keep ptr alive until the asynchronous write completes. |

- [`io\FlushIO`](../../docs/core_catalog/bindings/io.lm2#L4637)
- [`io\WriteAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4535) — Start an async write.
- [`io\WriteIO`](../../docs/core_catalog/bindings/io.lm2#L4553) — Write to an SDL_IOStream data stream.
- [`io\WriteS16BE`](../../docs/core_catalog/bindings/io.lm2#L4384)
- [`io\WriteS16LE`](../../docs/core_catalog/bindings/io.lm2#L4389)
- [`io\WriteS32BE`](../../docs/core_catalog/bindings/io.lm2#L4394)
- [`io\WriteS32LE`](../../docs/core_catalog/bindings/io.lm2#L4399)
- [`io\WriteS64BE`](../../docs/core_catalog/bindings/io.lm2#L4404)
- [`io\WriteS64LE`](../../docs/core_catalog/bindings/io.lm2#L4409)
- [`io\WriteS8`](../../docs/core_catalog/bindings/io.lm2#L4414)
- [`io\WriteU16BE`](../../docs/core_catalog/bindings/io.lm2#L4419)
- [`io\WriteU16LE`](../../docs/core_catalog/bindings/io.lm2#L4424)
- [`io\WriteU32BE`](../../docs/core_catalog/bindings/io.lm2#L4429)
- [`io\WriteU32LE`](../../docs/core_catalog/bindings/io.lm2#L4434)
- [`io\WriteU64BE`](../../docs/core_catalog/bindings/io.lm2#L4439)
- [`io\WriteU64LE`](../../docs/core_catalog/bindings/io.lm2#L4444)
- [`io\WriteU8`](../../docs/core_catalog/bindings/io.lm2#L4449)

<a id="purpose-devices"></a>
## Opening, devices and options

Opening selects a source or destination and creates state for subsequent operations.

| Arguments | Purpose and use |
| --- | --- |
| `asyncio`, `context` | The open stream to close or query for size or position. Size and Tell return bytes. |
| `userdata`, `iface` | OpenIO takes an SDL_IOStreamInterface operation table and data passed to its handlers. CloseAsyncIO returns userdata with its result. |
| `offset`, `whence` | SeekIO moves by offset bytes relative to the start, current position or end selected by whence. |
| `flush`, `queue` | CloseAsyncIO sends the close result to queue; flush requests flushing data to persistent storage before closing. |

- [`io\CloseAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4372) — Close and free any allocated resources for an async I/O object.
- [`io\CloseIO`](../../docs/core_catalog/bindings/io.lm2#L4632) — Close and free an allocated SDL_IOStream structure.
- [`io\GetAsyncIOSize`](../../docs/core_catalog/bindings/io.lm2#L4622) — Use this function to get the size of the data stream in an SDL_AsyncIO.
- [`io\GetIOSize`](../../docs/core_catalog/bindings/io.lm2#L4647)
- [`io\OpenIO`](../../docs/core_catalog/bindings/io.lm2#L4707) — Create a custom SDL_IOStream.
- [`io\SeekIO`](../../docs/core_catalog/bindings/io.lm2#L4462)
- [`io\TellIO`](../../docs/core_catalog/bindings/io.lm2#L4657)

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

- [`io\AsyncIOFromFile`](../../docs/core_catalog/bindings/io.lm2#L4679) — Use this function to create a new SDL_AsyncIO object for reading from and/or writing to a named file.
- [`io\IOFromConstMem`](../../docs/core_catalog/bindings/io.lm2#L4591) — Use this function to prepare a read-only memory buffer for use with SDL_IOStream.
- [`io\IOFromDynamicMem`](../../docs/core_catalog/bindings/io.lm2#L4611) — Use this function to create an SDL_IOStream that is backed by dynamically allocated memory.
- [`io\IOFromFile`](../../docs/core_catalog/bindings/io.lm2#L4684) — Use this function to create a new SDL_IOStream structure for reading from and/or writing to a named file.
- [`io\IOFromMem`](../../docs/core_catalog/bindings/io.lm2#L4596) — Use this function to prepare a read-write memory buffer for use with SDL_IOStream.
- [`io\IOprintf`](../../docs/core_catalog/bindings/io.lm2#L4488)
- [`io\IOvprintf`](../../docs/core_catalog/bindings/io.lm2#L4514)
- [`io\LoadFile`](../../docs/core_catalog/bindings/io.lm2#L4668) — Load all the data from a file path.
- [`io\LoadFileAsync`](../../docs/core_catalog/bindings/io.lm2#L4696) — Load all the data from a file path, asynchronously.
- [`io\LoadFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4475)
- [`io\SaveFile`](../../docs/core_catalog/bindings/io.lm2#L4565) — Save all the data into a file path.
- [`io\SaveFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4579)
- [`io\SignalAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L4722) — Wake up any threads that are blocking in SDL_WaitAsyncIOResult().
- [`io\WaitAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L4501)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

No arguments. Creates an AsyncIO queue for submitting operations and receiving their results.

- [`io\CreateAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L4606) — Create a task queue for tracking multiple I/O operations.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

Queue is a queue created by SDL_CreateAsyncIOQueue; DestroyAsyncIOQueue releases it.

- [`io\DestroyAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L4717) — Destroy a previously-created async I/O task queue.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `context` | The IOStream whose properties or last-operation status is queried. |
| `queue`, `outcome` | GetAsyncIOResult retrieves a completed result from queue without waiting and writes outcome; the bool result reports whether one was obtained. |

- [`io\GetAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L4733)
- [`io\GetIOProperties`](../../docs/core_catalog/bindings/io.lm2#L4642)
- [`io\GetIOStatus`](../../docs/core_catalog/bindings/io.lm2#L4652)

<a id="base-output"></a>
## Output and diagnostics

| Method | Action |
| --- | --- |
| `print` | Output the supplied values under the output contract. |
| `log`, `error` | Record an observation or diagnostic under the selected contract. |

[All operator groups](../operators.en.md)
