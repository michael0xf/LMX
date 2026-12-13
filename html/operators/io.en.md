# Input and output

Input and output — the SDL 3 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `io`.

I/O connects a program to a stream or device. Open the source or destination, then read and write blocks while tracking the number of bytes actually transferred; close the resource after use.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/io.lm2#L4191) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`io\ReadAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4518)

  Start an async read.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ReadAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4518):**

  ```lm2
  io\sdl\ReadAsyncIO(input_asyncio input_ptr input_offset input_size input_queue input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function reads up to `size` bytes from `offset` position in the data
  source to the area pointed at by `ptr`. This function may read less bytes
  than requested.

  This function returns as quickly as possible; it does not wait for the read
  to complete. On a successful return, this work will continue in the
  background. If the work begins, even failure is asynchronous: a failing
  return value from this function only means the work couldn't start at all.

  `ptr` must remain available until the work is done, and may be accessed by
  the system at any time until then. Do not allocate it on the stack, as this
  might take longer than the life of the calling function to complete!

  An SDL_AsyncIOQueue must be specified. The newly-created task will be added
  to it when it completes its work.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_WriteAsyncIO
  sa: SDL_CreateAsyncIOQueue

  </details>

  **C implementation:** [SDL_asyncio.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-143)

  Source: [SDL_asyncio.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-243) · [LMX adapter: io.lm2:4501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4501) · [SDL_asyncio.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-279) · [LMX adapter: io.lm2:4501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4501)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11cc620499327d45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadAsyncIO](https://wiki.libsdl.org/SDL3/SDL_ReadAsyncIO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadIO`](../../docs/core_catalog/bindings/io.lm2#L4935)

  Read from a data source.

  **Result:** the number of bytes read, or 0 on end of file or other failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_ReadIO`](../../docs/core_catalog/bindings/io.lm2#L4935):**

  ```lm2
  io\sdl\ReadIO(input_context input_ptr input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function reads up `size` bytes from the data source to the area
  pointed at by `ptr`. This function may read less bytes than requested.

  This function will return zero when the data stream is completely read, and
  SDL_GetIOStatus() will return SDL_IO_STATUS_EOF. If zero is returned and
  the stream is not at EOF, SDL_GetIOStatus() will return a different error
  value and SDL_GetError() will offer a human-readable message.

  A request for zero bytes on a valid stream will return zero immediately
  without accessing the stream, so the stream status (EOF, err, etc) will not
  change.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  sa: SDL_WriteIO
  sa: SDL_GetIOStatus

  </details>

  **C implementation:** [SDL_iostream.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1438)

  Source: [SDL_iostream.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-576) · [LMX adapter: io.lm2:4923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4923) · [SDL_iostream.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-604) · [LMX adapter: io.lm2:4923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4923)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dedba7e0bab4929f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadIO](https://wiki.libsdl.org/SDL3/SDL_ReadIO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS16BE`](../../docs/core_catalog/bindings/io.lm2#L4772)

  Use this function to read 16 bits of big-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadS16BE`](../../docs/core_catalog/bindings/io.lm2#L4772):**

  ```lm2
  io\sdl\ReadS16BE(input_src input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the data returned will be in
  the native byte order.

  This function will return false when the data stream is completely read,
  and SDL_GetIOStatus() will return SDL_IO_STATUS_EOF. If false is returned
  and the stream is not at EOF, SDL_GetIOStatus() will return a different
  error value and SDL_GetError() will offer a human-readable message.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1602)

  Source: [SDL_iostream.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-906) · [LMX adapter: io.lm2:4763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4763) · [SDL_iostream.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-927) · [LMX adapter: io.lm2:4763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4763)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd037440135c9859).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadS16BE](https://wiki.libsdl.org/SDL3/SDL_ReadS16BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS16LE`](../../docs/core_catalog/bindings/io.lm2#L4780)

  Use this function to read 16 bits of little-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadS16LE`](../../docs/core_catalog/bindings/io.lm2#L4780):**

  ```lm2
  io\sdl\ReadS16LE(input_src input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the data returned will be in
  the native byte order.

  This function will return false when the data stream is completely read,
  and SDL_GetIOStatus() will return SDL_IO_STATUS_EOF. If false is returned
  and the stream is not at EOF, SDL_GetIOStatus() will return a different
  error value and SDL_GetError() will offer a human-readable message.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1583)

  Source: [SDL_iostream.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-860) · [LMX adapter: io.lm2:4763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4763) · [SDL_iostream.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-881) · [LMX adapter: io.lm2:4763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4763)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d68c60bf8f91db9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadS16LE](https://wiki.libsdl.org/SDL3/SDL_ReadS16LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS32BE`](../../docs/core_catalog/bindings/io.lm2#L4794)

  Use this function to read 32 bits of big-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadS32BE`](../../docs/core_catalog/bindings/io.lm2#L4794):**

  ```lm2
  io\sdl\ReadS32BE(input_src input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the data returned will be in
  the native byte order.

  This function will return false when the data stream is completely read,
  and SDL_GetIOStatus() will return SDL_IO_STATUS_EOF. If false is returned
  and the stream is not at EOF, SDL_GetIOStatus() will return a different
  error value and SDL_GetError() will offer a human-readable message.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1640)

  Source: [SDL_iostream.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-998) · [LMX adapter: io.lm2:4785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4785) · [SDL_iostream.h:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1019) · [LMX adapter: io.lm2:4785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4785)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c720c815ef896f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadS32BE](https://wiki.libsdl.org/SDL3/SDL_ReadS32BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS32LE`](../../docs/core_catalog/bindings/io.lm2#L4802)

  Use this function to read 32 bits of little-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadS32LE`](../../docs/core_catalog/bindings/io.lm2#L4802):**

  ```lm2
  io\sdl\ReadS32LE(input_src input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the data returned will be in
  the native byte order.

  This function will return false when the data stream is completely read,
  and SDL_GetIOStatus() will return SDL_IO_STATUS_EOF. If false is returned
  and the stream is not at EOF, SDL_GetIOStatus() will return a different
  error value and SDL_GetError() will offer a human-readable message.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1621)

  Source: [SDL_iostream.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-952) · [LMX adapter: io.lm2:4785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4785) · [SDL_iostream.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-973) · [LMX adapter: io.lm2:4785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4785)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86b992e9f88aa2de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadS32LE](https://wiki.libsdl.org/SDL3/SDL_ReadS32LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS64BE`](../../docs/core_catalog/bindings/io.lm2#L4816)

  Use this function to read 64 bits of big-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadS64BE`](../../docs/core_catalog/bindings/io.lm2#L4816):**

  ```lm2
  io\sdl\ReadS64BE(input_src input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the data returned will be in
  the native byte order.

  This function will return false when the data stream is completely read,
  and SDL_GetIOStatus() will return SDL_IO_STATUS_EOF. If false is returned
  and the stream is not at EOF, SDL_GetIOStatus() will return a different
  error value and SDL_GetError() will offer a human-readable message.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1678)

  Source: [SDL_iostream.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1090) · [LMX adapter: io.lm2:4807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4807) · [SDL_iostream.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1111) · [LMX adapter: io.lm2:4807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4807)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1f3ddc584bb9621).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadS64BE](https://wiki.libsdl.org/SDL3/SDL_ReadS64BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS64LE`](../../docs/core_catalog/bindings/io.lm2#L4824)

  Use this function to read 64 bits of little-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadS64LE`](../../docs/core_catalog/bindings/io.lm2#L4824):**

  ```lm2
  io\sdl\ReadS64LE(input_src input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the data returned will be in
  the native byte order.

  This function will return false when the data stream is completely read,
  and SDL_GetIOStatus() will return SDL_IO_STATUS_EOF. If false is returned
  and the stream is not at EOF, SDL_GetIOStatus() will return a different
  error value and SDL_GetError() will offer a human-readable message.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1659)

  Source: [SDL_iostream.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1044) · [LMX adapter: io.lm2:4807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4807) · [SDL_iostream.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1065) · [LMX adapter: io.lm2:4807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4807)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_649f94bfa68e4eac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadS64LE](https://wiki.libsdl.org/SDL3/SDL_ReadS64LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS8`](../../docs/core_catalog/bindings/io.lm2#L4838)

  Use this function to read a signed byte from an SDL_IOStream.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ReadS8`](../../docs/core_catalog/bindings/io.lm2#L4838):**

  ```lm2
  io\sdl\ReadS8(input_src input_value)
  ```

  <a id="worked-capi_88633d986700ea3c"></a>
  **LMX example · `SDL_ReadS8`**

  Record the answer from `ReadS8` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := io\sdl\ReadS8(src givenValue)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  This function will return false when the data stream is completely read,
  and SDL_GetIOStatus() will return SDL_IO_STATUS_EOF. If false is returned
  and the stream is not at EOF, SDL_GetIOStatus() will return a different
  error value and SDL_GetError() will offer a human-readable message.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1555)

  Source: [SDL_iostream.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-818) · [LMX adapter: io.lm2:4829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4829) · [SDL_iostream.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-835) · [LMX adapter: io.lm2:4829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4829)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88633d986700ea3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadS8](https://wiki.libsdl.org/SDL3/SDL_ReadS8) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU16BE`](../../docs/core_catalog/bindings/io.lm2#L4852)

  Use this function to read 16 bits of big-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadU16BE`](../../docs/core_catalog/bindings/io.lm2#L4852):**

  ```lm2
  io\sdl\ReadU16BE(input_src input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the data returned will be in
  the native byte order.

  This function will return false when the data stream is completely read,
  and SDL_GetIOStatus() will return SDL_IO_STATUS_EOF. If false is returned
  and the stream is not at EOF, SDL_GetIOStatus() will return a different
  error value and SDL_GetError() will offer a human-readable message.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1588)

  Source: [SDL_iostream.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-883) · [LMX adapter: io.lm2:4843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4843) · [SDL_iostream.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-904) · [LMX adapter: io.lm2:4843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4843)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_94624282ec7bc239).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadU16BE](https://wiki.libsdl.org/SDL3/SDL_ReadU16BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU16LE`](../../docs/core_catalog/bindings/io.lm2#L4860)

  Use this function to read 16 bits of little-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadU16LE`](../../docs/core_catalog/bindings/io.lm2#L4860):**

  ```lm2
  io\sdl\ReadU16LE(input_src input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the data returned will be in
  the native byte order.

  This function will return false when the data stream is completely read,
  and SDL_GetIOStatus() will return SDL_IO_STATUS_EOF. If false is returned
  and the stream is not at EOF, SDL_GetIOStatus() will return a different
  error value and SDL_GetError() will offer a human-readable message.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1569)

  Source: [SDL_iostream.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-837) · [LMX adapter: io.lm2:4843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4843) · [SDL_iostream.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-858) · [LMX adapter: io.lm2:4843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4843)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4bbed713f68a7d61).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadU16LE](https://wiki.libsdl.org/SDL3/SDL_ReadU16LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU32BE`](../../docs/core_catalog/bindings/io.lm2#L4874)

  Use this function to read 32 bits of big-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadU32BE`](../../docs/core_catalog/bindings/io.lm2#L4874):**

  ```lm2
  io\sdl\ReadU32BE(input_src input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the data returned will be in
  the native byte order.

  This function will return false when the data stream is completely read,
  and SDL_GetIOStatus() will return SDL_IO_STATUS_EOF. If false is returned
  and the stream is not at EOF, SDL_GetIOStatus() will return a different
  error value and SDL_GetError() will offer a human-readable message.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1626)

  Source: [SDL_iostream.h:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-975) · [LMX adapter: io.lm2:4865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4865) · [SDL_iostream.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-996) · [LMX adapter: io.lm2:4865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4865)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c0d467cfcd67a76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadU32BE](https://wiki.libsdl.org/SDL3/SDL_ReadU32BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU32LE`](../../docs/core_catalog/bindings/io.lm2#L4882)

  Use this function to read 32 bits of little-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadU32LE`](../../docs/core_catalog/bindings/io.lm2#L4882):**

  ```lm2
  io\sdl\ReadU32LE(input_src input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the data returned will be in
  the native byte order.

  This function will return false when the data stream is completely read,
  and SDL_GetIOStatus() will return SDL_IO_STATUS_EOF. If false is returned
  and the stream is not at EOF, SDL_GetIOStatus() will return a different
  error value and SDL_GetError() will offer a human-readable message.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1607)

  Source: [SDL_iostream.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-929) · [LMX adapter: io.lm2:4865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4865) · [SDL_iostream.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-950) · [LMX adapter: io.lm2:4865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4865)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_37193cbd9f7fc12c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadU32LE](https://wiki.libsdl.org/SDL3/SDL_ReadU32LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU64BE`](../../docs/core_catalog/bindings/io.lm2#L4896)

  Use this function to read 64 bits of big-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadU64BE`](../../docs/core_catalog/bindings/io.lm2#L4896):**

  ```lm2
  io\sdl\ReadU64BE(input_src input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the data returned will be in
  the native byte order.

  This function will return false when the data stream is completely read,
  and SDL_GetIOStatus() will return SDL_IO_STATUS_EOF. If false is returned
  and the stream is not at EOF, SDL_GetIOStatus() will return a different
  error value and SDL_GetError() will offer a human-readable message.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1664)

  Source: [SDL_iostream.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1067) · [LMX adapter: io.lm2:4887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4887) · [SDL_iostream.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1088) · [LMX adapter: io.lm2:4887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4887)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43b21d739d06e989).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadU64BE](https://wiki.libsdl.org/SDL3/SDL_ReadU64BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU64LE`](../../docs/core_catalog/bindings/io.lm2#L4904)

  Use this function to read 64 bits of little-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadU64LE`](../../docs/core_catalog/bindings/io.lm2#L4904):**

  ```lm2
  io\sdl\ReadU64LE(input_src input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the data returned will be in
  the native byte order.

  This function will return false when the data stream is completely read,
  and SDL_GetIOStatus() will return SDL_IO_STATUS_EOF. If false is returned
  and the stream is not at EOF, SDL_GetIOStatus() will return a different
  error value and SDL_GetError() will offer a human-readable message.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1645)

  Source: [SDL_iostream.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1021) · [LMX adapter: io.lm2:4887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4887) · [SDL_iostream.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1042) · [LMX adapter: io.lm2:4887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4887)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2caa22f9a1394211).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadU64LE](https://wiki.libsdl.org/SDL3/SDL_ReadU64LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU8`](../../docs/core_catalog/bindings/io.lm2#L4918)

  Use this function to read a byte from an SDL_IOStream.

  **Result:** true on success or false on failure or EOF; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadU8`](../../docs/core_catalog/bindings/io.lm2#L4918):**

  ```lm2
  io\sdl\ReadU8(input_src input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function will return false when the data stream is completely read,
  and SDL_GetIOStatus() will return SDL_IO_STATUS_EOF. If false is returned
  and the stream is not at EOF, SDL_GetIOStatus() will return a different
  error value and SDL_GetError() will offer a human-readable message.

  Functions for dynamically reading and writing endian-specific values

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1541)

  Source: [SDL_iostream.c:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1539) · [SDL_iostream.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-799) · [LMX adapter: io.lm2:4909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4909)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ecd003aa03a96df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadU8](https://wiki.libsdl.org/SDL3/SDL_ReadU8) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-writing"></a>
## Writing

Writing sends prepared data and reports how much of the operation completed.

| Arguments | Purpose and use |
| --- | --- |
| `context`, `asyncio`, `dst` | The open destination stream; FlushIO passes buffered data to the underlying stream. |
| `ptr`, `offset`, `size` | Ptr holds size input bytes. AsyncIO writes at the byte offset; WriteIO writes at the current position and returns bytes written. |
| `value` | The number to write is passed by value; U/S, the width and BE/LE in the name select its binary representation. |
| `queue`, `userdata` | Queue receives the result and userdata. Keep ptr alive until the asynchronous write completes. |

- [`io\FlushIO`](../../docs/core_catalog/bindings/io.lm2#L5091)

  Flush any buffered data in the stream.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_FlushIO`](../../docs/core_catalog/bindings/io.lm2#L5091):**

  ```lm2
  io\sdl\FlushIO(input_context)
  ```

  <a id="worked-capi_4ab739bef53a8ca6"></a>
  **LMX example · `SDL_FlushIO`**

  Record the answer from `FlushIO` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := io\sdl\FlushIO(context)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  This function makes sure that any buffered data is written to the stream.
  Normally this isn't necessary but if the stream is a pipe or socket it
  guarantees that any pending data is sent.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  sa: SDL_OpenIO
  sa: SDL_WriteIO

  </details>

  **C implementation:** [SDL_iostream.c:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1519)

  Source: [SDL_iostream.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-683) · [LMX adapter: io.lm2:5077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-5077) · [SDL_iostream.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-701) · [LMX adapter: io.lm2:5077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-5077)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ab739bef53a8ca6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_FlushIO](https://wiki.libsdl.org/SDL3/SDL_FlushIO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4530)

  Start an async write.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_WriteAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4530):**

  ```lm2
  io\sdl\WriteAsyncIO(input_asyncio input_ptr input_offset input_size input_queue input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function writes `size` bytes from `offset` position in the data source
  to the area pointed at by `ptr`.

  This function returns as quickly as possible; it does not wait for the
  write to complete. On a successful return, this work will continue in the
  background. If the work begins, even failure is asynchronous: a failing
  return value from this function only means the work couldn't start at all.

  `ptr` must remain available until the work is done, and may be accessed by
  the system at any time until then. Do not allocate it on the stack, as this
  might take longer than the life of the calling function to complete!

  An SDL_AsyncIOQueue must be specified. The newly-created task will be added
  to it when it completes its work.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ReadAsyncIO
  sa: SDL_CreateAsyncIOQueue

  </details>

  **C implementation:** [SDL_asyncio.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-148)

  Source: [SDL_asyncio.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-281) · [LMX adapter: io.lm2:4501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4501) · [SDL_asyncio.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-316) · [LMX adapter: io.lm2:4501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4501)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_52b4af241f4bee64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteAsyncIO](https://wiki.libsdl.org/SDL3/SDL_WriteAsyncIO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteIO`](../../docs/core_catalog/bindings/io.lm2#L4724)

  Write to an SDL_IOStream data stream.

  **Result:** the number of bytes written, which will be less than `size` on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_WriteIO`](../../docs/core_catalog/bindings/io.lm2#L4724):**

  ```lm2
  io\sdl\WriteIO(input_context input_ptr input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function writes exactly `size` bytes from the area pointed at by `ptr`
  to the stream. If this fails for any reason, it'll return less than `size`
  to demonstrate how far the write progressed. On success, it returns `size`.

  On error, this function still attempts to write as much as possible, so it
  might return a positive value less than the requested write size.

  The caller can use SDL_GetIOStatus() to determine if the problem is
  recoverable, such as a non-blocking write that can simply be retried later,
  or a fatal error.

  A request for zero bytes on a valid stream will return zero immediately
  without accessing the stream, so the stream status (EOF, err, etc) will not
  change.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  sa: SDL_IOprintf
  sa: SDL_ReadIO
  sa: SDL_SeekIO
  sa: SDL_FlushIO
  sa: SDL_GetIOStatus

  </details>

  **C implementation:** [SDL_iostream.c:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1461)

  Source: [SDL_iostream.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-606) · [LMX adapter: io.lm2:4712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4712) · [SDL_iostream.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-640) · [LMX adapter: io.lm2:4712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4712)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a7a2c024a8dd7a77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteIO](https://wiki.libsdl.org/SDL3/SDL_WriteIO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS16BE`](../../docs/core_catalog/bindings/io.lm2#L4544)

  Use this function to write 16 bits in native format to an SDL_IOStream as big-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteS16BE`](../../docs/core_catalog/bindings/io.lm2#L4544):**

  ```lm2
  io\sdl\WriteS16BE(input_dst input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the application always
  specifies native format, and the data written will be in big-endian format.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1710)

  Source: [SDL_iostream.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1205) · [LMX adapter: io.lm2:4535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4535) · [SDL_iostream.h:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1221) · [LMX adapter: io.lm2:4535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4535)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8518e7b86c48efd8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteS16BE](https://wiki.libsdl.org/SDL3/SDL_WriteS16BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS16LE`](../../docs/core_catalog/bindings/io.lm2#L4552)

  Use this function to write 16 bits in native format to an SDL_IOStream as little-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteS16LE`](../../docs/core_catalog/bindings/io.lm2#L4552):**

  ```lm2
  io\sdl\WriteS16LE(input_dst input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the application always
  specifies native format, and the data written will be in little-endian
  format.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1699)

  Source: [SDL_iostream.h:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1168) · [LMX adapter: io.lm2:4535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4535) · [SDL_iostream.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1185) · [LMX adapter: io.lm2:4535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4535)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87fa3289010eeea2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteS16LE](https://wiki.libsdl.org/SDL3/SDL_WriteS16LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS32BE`](../../docs/core_catalog/bindings/io.lm2#L4566)

  Use this function to write 32 bits in native format to an SDL_IOStream as big-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteS32BE`](../../docs/core_catalog/bindings/io.lm2#L4566):**

  ```lm2
  io\sdl\WriteS32BE(input_dst input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the application always
  specifies native format, and the data written will be in big-endian format.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1732)

  Source: [SDL_iostream.h:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1279) · [LMX adapter: io.lm2:4557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4557) · [SDL_iostream.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1295) · [LMX adapter: io.lm2:4557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4557)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_46c12011a1ad195d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteS32BE](https://wiki.libsdl.org/SDL3/SDL_WriteS32BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS32LE`](../../docs/core_catalog/bindings/io.lm2#L4574)

  Use this function to write 32 bits in native format to an SDL_IOStream as little-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteS32LE`](../../docs/core_catalog/bindings/io.lm2#L4574):**

  ```lm2
  io\sdl\WriteS32LE(input_dst input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the application always
  specifies native format, and the data written will be in little-endian
  format.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1721)

  Source: [SDL_iostream.h:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1242) · [LMX adapter: io.lm2:4557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4557) · [SDL_iostream.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1259) · [LMX adapter: io.lm2:4557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4557)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b53546b00ac1af6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteS32LE](https://wiki.libsdl.org/SDL3/SDL_WriteS32LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS64BE`](../../docs/core_catalog/bindings/io.lm2#L4588)

  Use this function to write 64 bits in native format to an SDL_IOStream as big-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteS64BE`](../../docs/core_catalog/bindings/io.lm2#L4588):**

  ```lm2
  io\sdl\WriteS64BE(input_dst input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the application always
  specifies native format, and the data written will be in big-endian format.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1754)

  Source: [SDL_iostream.h:1353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1353) · [LMX adapter: io.lm2:4579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4579) · [SDL_iostream.h:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1369) · [LMX adapter: io.lm2:4579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4579)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7afe0cb5cb3b31f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteS64BE](https://wiki.libsdl.org/SDL3/SDL_WriteS64BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS64LE`](../../docs/core_catalog/bindings/io.lm2#L4596)

  Use this function to write 64 bits in native format to an SDL_IOStream as little-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteS64LE`](../../docs/core_catalog/bindings/io.lm2#L4596):**

  ```lm2
  io\sdl\WriteS64LE(input_dst input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the application always
  specifies native format, and the data written will be in little-endian
  format.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1743)

  Source: [SDL_iostream.h:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1316) · [LMX adapter: io.lm2:4579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4579) · [SDL_iostream.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1333) · [LMX adapter: io.lm2:4579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4579)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80c80556ccff45f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteS64LE](https://wiki.libsdl.org/SDL3/SDL_WriteS64LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS8`](../../docs/core_catalog/bindings/io.lm2#L4627)

  Use this function to write a signed byte to an SDL_IOStream.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteS8`](../../docs/core_catalog/bindings/io.lm2#L4627):**

  ```lm2
  io\sdl\WriteS8(input_dst input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1688)

  Source: [SDL_iostream.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1135) · [LMX adapter: io.lm2:4618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4618) · [SDL_iostream.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1147) · [LMX adapter: io.lm2:4618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4618)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c919777218a34b19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteS8](https://wiki.libsdl.org/SDL3/SDL_WriteS8) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU16BE`](../../docs/core_catalog/bindings/io.lm2#L4641)

  Use this function to write 16 bits in native format to an SDL_IOStream as big-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteU16BE`](../../docs/core_catalog/bindings/io.lm2#L4641):**

  ```lm2
  io\sdl\WriteU16BE(input_dst input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the application always
  specifies native format, and the data written will be in big-endian format.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1704)

  Source: [SDL_iostream.h:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1187) · [LMX adapter: io.lm2:4632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4632) · [SDL_iostream.h:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1203) · [LMX adapter: io.lm2:4632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4632)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_454dd80b3b660f6c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteU16BE](https://wiki.libsdl.org/SDL3/SDL_WriteU16BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU16LE`](../../docs/core_catalog/bindings/io.lm2#L4649)

  Use this function to write 16 bits in native format to an SDL_IOStream as little-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteU16LE`](../../docs/core_catalog/bindings/io.lm2#L4649):**

  ```lm2
  io\sdl\WriteU16LE(input_dst input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the application always
  specifies native format, and the data written will be in little-endian
  format.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1693)

  Source: [SDL_iostream.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1149) · [LMX adapter: io.lm2:4632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4632) · [SDL_iostream.h:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1166) · [LMX adapter: io.lm2:4632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4632)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3099b9412f0c01f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteU16LE](https://wiki.libsdl.org/SDL3/SDL_WriteU16LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU32BE`](../../docs/core_catalog/bindings/io.lm2#L4663)

  Use this function to write 32 bits in native format to an SDL_IOStream as big-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteU32BE`](../../docs/core_catalog/bindings/io.lm2#L4663):**

  ```lm2
  io\sdl\WriteU32BE(input_dst input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the application always
  specifies native format, and the data written will be in big-endian format.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1726)

  Source: [SDL_iostream.h:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1261) · [LMX adapter: io.lm2:4654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4654) · [SDL_iostream.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1277) · [LMX adapter: io.lm2:4654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4654)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f65ea4d2c6d3d241).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteU32BE](https://wiki.libsdl.org/SDL3/SDL_WriteU32BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU32LE`](../../docs/core_catalog/bindings/io.lm2#L4671)

  Use this function to write 32 bits in native format to an SDL_IOStream as little-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteU32LE`](../../docs/core_catalog/bindings/io.lm2#L4671):**

  ```lm2
  io\sdl\WriteU32LE(input_dst input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the application always
  specifies native format, and the data written will be in little-endian
  format.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1715)

  Source: [SDL_iostream.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1223) · [LMX adapter: io.lm2:4654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4654) · [SDL_iostream.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1240) · [LMX adapter: io.lm2:4654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4654)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57eb469431f940ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteU32LE](https://wiki.libsdl.org/SDL3/SDL_WriteU32LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU64BE`](../../docs/core_catalog/bindings/io.lm2#L4685)

  Use this function to write 64 bits in native format to an SDL_IOStream as big-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteU64BE`](../../docs/core_catalog/bindings/io.lm2#L4685):**

  ```lm2
  io\sdl\WriteU64BE(input_dst input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the application always
  specifies native format, and the data written will be in big-endian format.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1748)

  Source: [SDL_iostream.h:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1335) · [LMX adapter: io.lm2:4676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4676) · [SDL_iostream.h:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1351) · [LMX adapter: io.lm2:4676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4676)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e6010b3f05944bf7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteU64BE](https://wiki.libsdl.org/SDL3/SDL_WriteU64BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU64LE`](../../docs/core_catalog/bindings/io.lm2#L4693)

  Use this function to write 64 bits in native format to an SDL_IOStream as little-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteU64LE`](../../docs/core_catalog/bindings/io.lm2#L4693):**

  ```lm2
  io\sdl\WriteU64LE(input_dst input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL byteswaps the data only if necessary, so the application always
  specifies native format, and the data written will be in little-endian
  format.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1737)

  Source: [SDL_iostream.h:1297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1297) · [LMX adapter: io.lm2:4676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4676) · [SDL_iostream.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1314) · [LMX adapter: io.lm2:4676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4676)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90d504700062861e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteU64LE](https://wiki.libsdl.org/SDL3/SDL_WriteU64LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU8`](../../docs/core_catalog/bindings/io.lm2#L4707)

  Use this function to write a byte to an SDL_IOStream.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteU8`](../../docs/core_catalog/bindings/io.lm2#L4707):**

  ```lm2
  io\sdl\WriteU8(input_dst input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1683)

  Source: [SDL_iostream.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1121) · [LMX adapter: io.lm2:4698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4698) · [SDL_iostream.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-1133) · [LMX adapter: io.lm2:4698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4698)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76f33f7d79d038c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteU8](https://wiki.libsdl.org/SDL3/SDL_WriteU8) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-devices"></a>
## Opening, devices and options

Opening selects a source or destination and creates state for subsequent operations.

| Arguments | Purpose and use |
| --- | --- |
| `asyncio`, `context` | The open stream to close or query for size or position. Size and Tell return bytes. |
| `userdata`, `iface` | OpenIO takes an SDL_IOStreamInterface operation table and data passed to its handlers. CloseAsyncIO returns userdata with its result. |
| `offset`, `whence` | SeekIO moves by offset bytes relative to the start, current position or end selected by whence. |
| `flush`, `queue` | CloseAsyncIO sends the close result to queue; flush requests flushing data to persistent storage before closing. |

- [`io\CloseAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4496)

  Close and free any allocated resources for an async I/O object.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CloseAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4496):**

  ```lm2
  io\sdl\CloseAsyncIO(input_asyncio input_flush input_queue input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Closing a file is _also_ an asynchronous task! If a write failure were to
  happen during the closing process, for example, the task results will
  report it as usual.

  Closing a file that has been written to does not guarantee the data has
  made it to physical media; it may remain in the operating system's file
  cache, for later writing to disk. This means that a successfully-closed
  file can be lost if the system crashes or loses power in this small window.
  To prevent this, call this function with the `flush` parameter set to true.
  This will make the operation take longer, and perhaps increase system load
  in general, but a successful result guarantees that the data has made it to
  physical storage. Don't use this for temporary files, caches, and
  unimportant data, and definitely use it for crucial irreplaceable files,
  like game saves.

  This function guarantees that the close will happen after any other pending
  tasks to `asyncio`, so it's safe to open a file, start several operations,
  close the file immediately, then check for all results later. This function
  will not block until the tasks have completed.

  Once this function returns true, `asyncio` is no longer valid, regardless
  of any future outcomes. Any completed tasks might still contain this
  pointer in their SDL_AsyncIOOutcome data, in case the app was using this
  value to track information, but it should not be used again.

  If this function returns false, the close wasn't started at all, and it's
  safe to attempt to close again later.

  An SDL_AsyncIOQueue must be specified. The newly-created task will be added
  to it when it completes its work.

  threadsafety: It is safe to call this function from any thread, but two
  threads should not attempt to close the same object.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_asyncio.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-153)

  Source: [SDL_asyncio.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-318) · [LMX adapter: io.lm2:4483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4483) · [SDL_asyncio.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-365) · [LMX adapter: io.lm2:4483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4483)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad3e9ba91043c221).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CloseAsyncIO](https://wiki.libsdl.org/SDL3/SDL_CloseAsyncIO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\CloseIO`](../../docs/core_catalog/bindings/io.lm2#L5084)

  Close and free an allocated SDL_IOStream structure.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CloseIO`](../../docs/core_catalog/bindings/io.lm2#L5084):**

  ```lm2
  io\sdl\CloseIO(input_context)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL_CloseIO() closes and cleans up the SDL_IOStream stream. It releases any
  resources used by the stream and frees the SDL_IOStream itself. This
  returns true on success, or false if the stream failed to flush to its
  output (e.g. to disk).

  Note that if this fails to flush the stream for any reason, this function
  reports an error, but the SDL_IOStream is still invalid once this function
  returns.

  This call flushes any buffered writes to the operating system, but there
  are no guarantees that those writes have gone to physical media; they might
  be in the OS's file cache, waiting to go to disk later. If it's absolutely
  crucial that writes go to disk immediately, so they are definitely stored
  even if the power fails before the file cache would have caught up, one
  should call SDL_FlushIO() before closing. Note that flushing takes time and
  makes the system and your app operate less efficiently, so do so sparingly.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  sa: SDL_OpenIO

  </details>

  **C implementation:** [SDL_iostream.c:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1235)

  Source: [SDL_iostream.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-448) · [LMX adapter: io.lm2:5077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-5077) · [SDL_iostream.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-478) · [LMX adapter: io.lm2:5077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-5077)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2891f35ac4ebef56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CloseIO](https://wiki.libsdl.org/SDL3/SDL_CloseIO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\GetAsyncIOSize`](../../docs/core_catalog/bindings/io.lm2#L5015)

  Use this function to get the size of the data stream in an SDL_AsyncIO.

  **Result:** the size of the data stream in the SDL_IOStream on success or a
  negative error code on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetAsyncIOSize`](../../docs/core_catalog/bindings/io.lm2#L5015):**

  ```lm2
  io\sdl\GetAsyncIOSize(input_asyncio)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This call is _not_ asynchronous; it assumes that obtaining this info is a
  non-blocking operation in most reasonable cases.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_asyncio.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-86)

  Source: [SDL_asyncio.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-226) · [LMX adapter: io.lm2:5007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-5007) · [SDL_asyncio.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-241) · [LMX adapter: io.lm2:5007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-5007)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_36eb2ae2a864f6af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetAsyncIOSize](https://wiki.libsdl.org/SDL3/SDL_GetAsyncIOSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\GetIOSize`](../../docs/core_catalog/bindings/io.lm2#L5066)

  Use this function to get the size of the data stream in an SDL_IOStream.

  **Result:** the size of the data stream in the SDL_IOStream on success or a
  negative error code on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetIOSize`](../../docs/core_catalog/bindings/io.lm2#L5066):**

  ```lm2
  io\sdl\GetIOSize(input_context)
  ```

  <a id="worked-capi_f9582f3383d9db7d"></a>
  **LMX example · `SDL_GetIOSize`**

  The format begins with a 12-byte header. Check a stream of known size for sufficient space.

  ```lm2
  HasHeader:
      @io\sdl\SDL_IOStream: stream
      return: int
      run:
          io\sdl\Sint64: bytes := io\sdl\GetIOSize(stream)
          return: bytes >= 12
  ```

  An eight-byte stream is too short. A negative error result also fails this check.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1397)

  Source: [SDL_iostream.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-513) · [LMX adapter: io.lm2:5058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-5058) · [SDL_iostream.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-525) · [LMX adapter: io.lm2:5058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-5058)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f9582f3383d9db7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetIOSize](https://wiki.libsdl.org/SDL3/SDL_GetIOSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\OpenIO`](../../docs/core_catalog/bindings/io.lm2#L4981)

  Create a custom SDL_IOStream.

  **Result:** a pointer to the allocated memory on success or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_OpenIO`](../../docs/core_catalog/bindings/io.lm2#L4981):**

  ```lm2
  io\sdl\OpenIO(input_iface input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Applications do not need to use this function unless they are providing
  their own SDL_IOStream implementation. If you just need an SDL_IOStream to
  read/write a common data source, you should use the built-in
  implementations in SDL, like SDL_IOFromFile() or SDL_IOFromMem(), etc.

  This function makes a copy of `iface` and the caller does not need to keep
  it around after this call.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CloseIO
  sa: SDL_INIT_INTERFACE
  sa: SDL_IOFromConstMem
  sa: SDL_IOFromFile
  sa: SDL_IOFromMem

  </details>

  **C implementation:** [SDL_iostream.c:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1215)

  Source: [SDL_iostream.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-419) · [LMX adapter: io.lm2:4970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4970) · [SDL_iostream.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-446) · [LMX adapter: io.lm2:4970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4970)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d90f2b80ca07355).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OpenIO](https://wiki.libsdl.org/SDL3/SDL_OpenIO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\SeekIO`](../../docs/core_catalog/bindings/io.lm2#L4613)

  Seek within an SDL_IOStream data stream.

  **Result:** the final offset in the data stream after the seek or -1 on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_SeekIO`](../../docs/core_catalog/bindings/io.lm2#L4613):**

  ```lm2
  io\sdl\SeekIO(input_context input_offset input_whence)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function seeks to byte `offset`, relative to `whence`.

  `whence` may be any of the following values:

  - `SDL_IO_SEEK_SET`: seek from the beginning of data
  - `SDL_IO_SEEK_CUR`: seek relative to current read point
  - `SDL_IO_SEEK_END`: seek relative to the end of data

  If this stream can not seek, it will return -1.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  sa: SDL_TellIO

  </details>

  **C implementation:** [SDL_iostream.c:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1419)

  Source: [SDL_iostream.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-527) · [LMX adapter: io.lm2:4601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4601) · [SDL_iostream.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-554) · [LMX adapter: io.lm2:4601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4601)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fee001105d4a0842).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SeekIO](https://wiki.libsdl.org/SDL3/SDL_SeekIO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\TellIO`](../../docs/core_catalog/bindings/io.lm2#L5073)

  Determine the current read/write offset in an SDL_IOStream data stream.

  **Result:** the current offset in the stream, or -1 if the information can not
  be determined.

  **Call shape [`SDL_TellIO`](../../docs/core_catalog/bindings/io.lm2#L5073):**

  ```lm2
  io\sdl\TellIO(input_context)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL_TellIO is actually a wrapper function that calls the SDL_IOStream's
  `seek` method, with an offset of 0 bytes from `SDL_IO_SEEK_CUR`, to
  simplify application development.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SeekIO

  </details>

  **C implementation:** [SDL_iostream.c:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1433)

  Source: [SDL_iostream.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-556) · [LMX adapter: io.lm2:5058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-5058) · [SDL_iostream.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-574) · [LMX adapter: io.lm2:5058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-5058)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2ff8a689e6ec3a1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_TellIO](https://wiki.libsdl.org/SDL3/SDL_TellIO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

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

- [`io\AsyncIOFromFile`](../../docs/core_catalog/bindings/io.lm2#L4374)

  Use this function to create a new SDL_AsyncIO object for reading from and/or writing to a named file.

  **Result:** a pointer to the SDL_AsyncIO structure that is created or NULL on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_AsyncIOFromFile`](../../docs/core_catalog/bindings/io.lm2#L4374):**

  ```lm2
  io\sdl\AsyncIOFromFile(input_file input_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `mode` string understands the following values:

  - "r": Open a file for reading only. It must exist.
  - "w": Open a file for writing only. It will create missing files or
  truncate existing ones.
  - "r+": Open a file for update both reading and writing. The file must
  exist.
  - "w+": Create an empty file for both reading and writing. If a file with
  the same name already exists its content is erased and the file is
  treated as a new empty file.

  There is no "b" mode, as there is only "binary" style I/O, and no "a" mode
  for appending, since you specify the position when starting a task.

  This function supports Unicode filenames, but they must be encoded in UTF-8
  format, regardless of the underlying operating system.

  This call is _not_ asynchronous; it will open the file before returning,
  under the assumption that doing so is generally a fast operation. Future
  reads and writes to the opened file will be async, however.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CloseAsyncIO
  sa: SDL_ReadAsyncIO
  sa: SDL_WriteAsyncIO

  </details>

  **C implementation:** [SDL_asyncio.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-46)

  Source: [SDL_asyncio.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-185) · [LMX adapter: io.lm2:4364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4364) · [SDL_asyncio.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-224) · [LMX adapter: io.lm2:4364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4364)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57c4c4a7748c39e1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_AsyncIOFromFile](https://wiki.libsdl.org/SDL3/SDL_AsyncIOFromFile) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOFromConstMem`](../../docs/core_catalog/bindings/io.lm2#L4448)

  Use this function to prepare a read-only memory buffer for use with SDL_IOStream.

  **Result:** a pointer to a new SDL_IOStream structure or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_IOFromConstMem`](../../docs/core_catalog/bindings/io.lm2#L4448):**

  ```lm2
  io\sdl\IOFromConstMem(input_mem input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function sets up an SDL_IOStream struct based on a memory area of a
  certain size. It assumes the memory area is not writable.

  Attempting to write to this SDL_IOStream stream will report an error
  without writing to the memory buffer.

  This memory buffer is not copied by the SDL_IOStream; the pointer you
  provide must remain valid until you close the stream.

  If you need to write to a memory buffer, you should use SDL_IOFromMem()
  with a writable buffer of memory instead.

  The following properties will be set at creation time by SDL:

  - `SDL_PROP_IOSTREAM_MEMORY_POINTER`: this will be the `mem` parameter that
  was passed to this function.
  - `SDL_PROP_IOSTREAM_MEMORY_SIZE_NUMBER`: this will be the `size` parameter
  that was passed to this function.

  Additionally, the following properties are recognized:

  - `SDL_PROP_IOSTREAM_MEMORY_FREE_FUNC_POINTER`: if this property is set to
  a non-NULL value it will be interpreted as a function of SDL_free_func
  type and called with the passed `mem` pointer when closing the stream. By
  default it is unset, i.e., the memory will not be freed.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_IOFromMem
  sa: SDL_CloseIO
  sa: SDL_ReadIO
  sa: SDL_SeekIO
  sa: SDL_TellIO

  </details>

  **C implementation:** [SDL_iostream.c:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1065)

  Source: [SDL_iostream.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-336) · [LMX adapter: io.lm2:4439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4439) · [SDL_iostream.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-381) · [LMX adapter: io.lm2:4439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4439)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_17c9c5cb28f93785).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_IOFromConstMem](https://wiki.libsdl.org/SDL3/SDL_IOFromConstMem) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOFromDynamicMem`](../../docs/core_catalog/bindings/io.lm2#L5002)

  Use this function to create an SDL_IOStream that is backed by dynamically allocated memory.

  **Result:** a pointer to a new SDL_IOStream structure or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_IOFromDynamicMem`](../../docs/core_catalog/bindings/io.lm2#L5002):**

  ```lm2
  io\sdl\IOFromDynamicMem()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This supports the following properties to provide access to the memory and
  control over allocations:

  - `SDL_PROP_IOSTREAM_DYNAMIC_MEMORY_POINTER`: a pointer to the internal
  memory of the stream. This can be set to NULL to transfer ownership of
  the memory to the application, which should free the memory with
  SDL_free(). If this is done, the next operation on the stream must be
  SDL_CloseIO().
  - `SDL_PROP_IOSTREAM_DYNAMIC_CHUNKSIZE_NUMBER`: memory will be allocated in
  multiples of this size, defaulting to 1024.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CloseIO
  sa: SDL_ReadIO
  sa: SDL_SeekIO
  sa: SDL_TellIO
  sa: SDL_WriteIO

  </details>

  **C implementation:** [SDL_iostream.c:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1182)

  Source: [SDL_iostream.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-383) · [LMX adapter: io.lm2:4995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4995) · [SDL_iostream.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-411) · [LMX adapter: io.lm2:4995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4995)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9318dfcf68c9ca56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_IOFromDynamicMem](https://wiki.libsdl.org/SDL3/SDL_IOFromDynamicMem) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOFromFile`](../../docs/core_catalog/bindings/io.lm2#L4388)

  Use this function to create a new SDL_IOStream structure for reading from and/or writing to a named file.

  **Result:** a pointer to the SDL_IOStream structure that is created or NULL on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_IOFromFile`](../../docs/core_catalog/bindings/io.lm2#L4388):**

  ```lm2
  io\sdl\IOFromFile(input_file input_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `mode` string is treated roughly the same as in a call to the C
  library's fopen(), even if SDL doesn't happen to use fopen() behind the
  scenes.

  Available `mode` strings:

  - "r": Open a file for reading. The file must exist.
  - "w": Create an empty file for writing. If a file with the same name
  already exists its content is erased and the file is treated as a new
  empty file.
  - "wx": Create an empty file for writing. If a file with the same name
  already exists, the call fails.
  - "a": Append to a file. Writing operations append data at the end of the
  file. The file is created if it does not exist.
  - "r+": Open a file for update both reading and writing. The file must
  exist.
  - "w+": Create an empty file for both reading and writing. If a file with
  the same name already exists its content is erased and the file is
  treated as a new empty file.
  - "w+x": Create an empty file for both reading and writing. If a file with
  the same name already exists, the call fails.
  - "a+": Open a file for reading and appending. All writing operations are
  performed at the end of the file, protecting the previous content to be
  overwritten. You can reposition (fseek, rewind) the internal pointer to
  anywhere in the file for reading, but writing operations will move it
  back to the end of file. The file is created if it does not exist.

  **NOTE**: In order to open a file as a binary file, a "b" character has to
  be included in the `mode` string. This additional "b" character can either
  be appended at the end of the string (thus making the following compound
  modes: "rb", "wb", "ab", "r+b", "w+b", "a+b") or be inserted between the
  letter and the "+" sign for the mixed modes ("rb+", "wb+", "ab+").
  Additional characters may follow the sequence, although they should have no
  effect. For example, "t" is sometimes appended to make explicit the file is
  a text file.

  This function supports Unicode filenames, but they must be encoded in UTF-8
  format, regardless of the underlying operating system.

  In Android, SDL_IOFromFile() can be used to open content:// URIs. As a
  fallback, SDL_IOFromFile() will transparently open a matching filename in
  the app's `assets`.

  Closing the SDL_IOStream will close SDL's internal file handle.

  The following properties may be set at creation time by SDL:

  - `SDL_PROP_IOSTREAM_WINDOWS_HANDLE_POINTER`: a pointer, that can be cast
  to a win32 `HANDLE`, that this SDL_IOStream is using to access the
  filesystem. If the program isn't running on Windows, or SDL used some
  other method to access the filesystem, this property will not be set.
  - `SDL_PROP_IOSTREAM_STDIO_FILE_POINTER`: a pointer, that can be cast to a
  stdio `FILE *`, that this SDL_IOStream is using to access the filesystem.
  If SDL used some other method to access the filesystem, this property
  will not be set. PLEASE NOTE that if SDL is using a different C runtime
  than your app, trying to use this pointer will almost certainly result in
  a crash! This is mostly a problem on Windows; make sure you build SDL and
  your app with the same compiler and settings to avoid it.
  - `SDL_PROP_IOSTREAM_FILE_DESCRIPTOR_NUMBER`: a file descriptor that this
  SDL_IOStream is using to access the filesystem.
  - `SDL_PROP_IOSTREAM_ANDROID_AASSET_POINTER`: a pointer, that can be cast
  to an Android NDK `AAsset *`, that this SDL_IOStream is using to access
  the filesystem. If SDL used some other method to access the filesystem,
  this property will not be set.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CloseIO
  sa: SDL_FlushIO
  sa: SDL_ReadIO
  sa: SDL_SeekIO
  sa: SDL_TellIO
  sa: SDL_WriteIO

  </details>

  **C implementation:** [SDL_iostream.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-873)

  Source: [SDL_iostream.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-192) · [LMX adapter: io.lm2:4378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4378) · [SDL_iostream.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-278) · [LMX adapter: io.lm2:4378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4378)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32e1add7349b3f3d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_IOFromFile](https://wiki.libsdl.org/SDL3/SDL_IOFromFile) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOFromMem`](../../docs/core_catalog/bindings/io.lm2#L4965)

  Use this function to prepare a read-write memory buffer for use with SDL_IOStream.

  **Result:** a pointer to a new SDL_IOStream structure or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_IOFromMem`](../../docs/core_catalog/bindings/io.lm2#L4965):**

  ```lm2
  io\sdl\IOFromMem(input_mem input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function sets up an SDL_IOStream struct based on a memory area of a
  certain size, for both read and write access.

  This memory buffer is not copied by the SDL_IOStream; the pointer you
  provide must remain valid until you close the stream.

  If you need to make sure the SDL_IOStream never writes to the memory
  buffer, you should use SDL_IOFromConstMem() with a read-only buffer of
  memory instead.

  The following properties will be set at creation time by SDL:

  - `SDL_PROP_IOSTREAM_MEMORY_POINTER`: this will be the `mem` parameter that
  was passed to this function.
  - `SDL_PROP_IOSTREAM_MEMORY_SIZE_NUMBER`: this will be the `size` parameter
  that was passed to this function.

  Additionally, the following properties are recognized:

  - `SDL_PROP_IOSTREAM_MEMORY_FREE_FUNC_POINTER`: if this property is set to
  a non-NULL value it will be interpreted as a function of SDL_free_func
  type and called with the passed `mem` pointer when closing the stream. By
  default it is unset, i.e., the memory will not be freed.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_IOFromConstMem
  sa: SDL_CloseIO
  sa: SDL_FlushIO
  sa: SDL_ReadIO
  sa: SDL_SeekIO
  sa: SDL_TellIO
  sa: SDL_WriteIO

  </details>

  **C implementation:** [SDL_iostream.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1027)

  Source: [SDL_iostream.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-285) · [LMX adapter: io.lm2:4956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4956) · [SDL_iostream.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-330) · [LMX adapter: io.lm2:4956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4956)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42dcd98a93f814d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_IOFromMem](https://wiki.libsdl.org/SDL3/SDL_IOFromMem) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5abb5d2c85545e9f)

  Print to an SDL_IOStream data stream.

  **Result:** the number of bytes written or 0 on failure; call SDL_GetError()
  for more information.

  **Call form `SDL_IOprintf`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  This function does formatted printing to the stream.

  ... additional parameters matching % tokens in the `fmt` string, if
  any.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  sa: SDL_IOvprintf
  sa: SDL_WriteIO

  </details>

  **C implementation:** [SDL_iostream.c:1484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1484)

  Source: [SDL_iostream.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-642) · [LMX description: platform_extra_sdl3.lmx:5476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5476) · [SDL_iostream.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-661) · [LMX description: platform_extra_sdl3.lmx:5476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-5476)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5abb5d2c85545e9f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_IOprintf](https://wiki.libsdl.org/SDL3/SDL_IOprintf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOvprintf`](../../docs/core_catalog/bindings/io.lm2#L4758)

  Print to an SDL_IOStream data stream.

  **Result:** the number of bytes written or 0 on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_IOvprintf`](../../docs/core_catalog/bindings/io.lm2#L4758):**

  ```lm2
  io\sdl\IOvprintf(input_context input_fmt input_ap)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function does formatted printing to the stream.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  sa: SDL_IOprintf
  sa: SDL_WriteIO

  </details>

  **C implementation:** [SDL_iostream.c:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1503)

  Source: [SDL_iostream.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-663) · [LMX adapter: io.lm2:4747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4747) · [SDL_iostream.h:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-681) · [LMX adapter: io.lm2:4747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4747)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e52326aac0c4136).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_IOvprintf](https://wiki.libsdl.org/SDL3/SDL_IOvprintf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\LoadFile`](../../docs/core_catalog/bindings/io.lm2#L4434)

  Load all the data from a file path.

  **Result:** the data or NULL on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_LoadFile`](../../docs/core_catalog/bindings/io.lm2#L4434):**

  ```lm2
  io\sdl\LoadFile(input_file input_datasize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The data is allocated with a zero byte at the end (null terminated) for
  convenience. This extra byte is not included in the value reported via
  `datasize`.

  The data should be freed with SDL_free().

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LoadFile_IO
  sa: SDL_SaveFile

  </details>

  **C implementation:** [SDL_iostream.c:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1320)

  Source: [SDL_iostream.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-729) · [LMX adapter: io.lm2:4425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4425) · [SDL_iostream.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-750) · [LMX adapter: io.lm2:4425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4425)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d06c86e278006736).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LoadFile](https://wiki.libsdl.org/SDL3/SDL_LoadFile) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\LoadFileAsync`](../../docs/core_catalog/bindings/io.lm2#L4420)

  Load all the data from a file path, asynchronously.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_LoadFileAsync`](../../docs/core_catalog/bindings/io.lm2#L4420):**

  ```lm2
  io\sdl\LoadFileAsync(input_file input_queue input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function returns as quickly as possible; it does not wait for the read
  to complete. On a successful return, this work will continue in the
  background. If the work begins, even failure is asynchronous: a failing
  return value from this function only means the work couldn't start at all.

  The data is allocated with a zero byte at the end (null terminated) for
  convenience. This extra byte is not included in SDL_AsyncIOOutcome's
  bytes_transferred value.

  This function will allocate the buffer to contain the file. It must be
  deallocated by calling SDL_free() on SDL_AsyncIOOutcome's buffer field
  after completion.

  An SDL_AsyncIOQueue must be specified. The newly-created task will be added
  to it when it completes its work.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LoadFile_IO

  </details>

  **C implementation:** [SDL_asyncio.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-310)

  Source: [SDL_asyncio.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-510) · [LMX adapter: io.lm2:4409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4409) · [SDL_asyncio.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-542) · [LMX adapter: io.lm2:4409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4409)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_427e13d6d7ec9b70).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LoadFileAsync](https://wiki.libsdl.org/SDL3/SDL_LoadFileAsync) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\LoadFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4951)

  Load all the data from an SDL data stream.

  **Result:** the data or NULL on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_LoadFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4951):**

  ```lm2
  io\sdl\LoadFile_IO(input_src input_datasize input_closeio)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The data is allocated with a zero byte at the end (null terminated) for
  convenience. This extra byte is not included in the value reported via
  `datasize`.

  The data should be freed with SDL_free().

  Load all the data from an SDL data stream

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LoadFile
  sa: SDL_SaveFile_IO

  </details>

  **C implementation:** [SDL_iostream.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1249)

  Source: [SDL_iostream.c:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1248) · [SDL_iostream.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-703) · [LMX adapter: io.lm2:4940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4940)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f5f4773057cae72).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LoadFile_IO](https://wiki.libsdl.org/SDL3/SDL_LoadFile_IO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\SaveFile`](../../docs/core_catalog/bindings/io.lm2#L4404)

  Save all the data into a file path.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SaveFile`](../../docs/core_catalog/bindings/io.lm2#L4404):**

  ```lm2
  io\sdl\SaveFile(input_file input_data input_datasize)
  ```

  <a id="worked-capi_e68a64e18b96cb39"></a>
  **LMX example · `SDL_SaveFile`**

  Record the answer from `SaveFile` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := io\sdl\SaveFile(file data datasize)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SaveFile_IO
  sa: SDL_LoadFile

  </details>

  **C implementation:** [SDL_iostream.c:1375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1375)

  Source: [SDL_iostream.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-773) · [LMX adapter: io.lm2:4393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4393) · [SDL_iostream.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-790) · [LMX adapter: io.lm2:4393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4393)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e68a64e18b96cb39).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SaveFile](https://wiki.libsdl.org/SDL3/SDL_SaveFile) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\SaveFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4742)

  Save all the data into an SDL data stream.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SaveFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4742):**

  ```lm2
  io\sdl\SaveFile_IO(input_src input_data input_datasize input_closeio)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SaveFile
  sa: SDL_LoadFile_IO

  </details>

  **C implementation:** [SDL_iostream.c:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1332)

  Source: [SDL_iostream.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-752) · [LMX adapter: io.lm2:4729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4729) · [SDL_iostream.h:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-771) · [LMX adapter: io.lm2:4729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4729)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3bde34c37628f5b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SaveFile_IO](https://wiki.libsdl.org/SDL3/SDL_SaveFile_IO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\SignalAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5031)

  Wake up any threads that are blocking in SDL_WaitAsyncIOResult().

  **Call shape [`SDL_SignalAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5031):**

  ```lm2
  io\sdl\SignalAsyncIOQueue(input_queue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will unblock any threads that are sleeping in a call to
  SDL_WaitAsyncIOResult for the specified queue, and cause them to return
  from that function.

  This can be useful when destroying a queue to make sure nothing is touching
  it indefinitely. In this case, once this call completes, the caller should
  take measures to make sure any previously-blocked threads have returned
  from their wait and will not touch the queue again (perhaps by setting a
  flag to tell the threads to terminate and then using SDL_WaitThread() to
  make sure they've done so).

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_WaitAsyncIOResult

  </details>

  **C implementation:** [SDL_asyncio.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-277)

  Source: [SDL_asyncio.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-486) · [LMX adapter: io.lm2:5020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-5020) · [SDL_asyncio.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-508) · [LMX adapter: io.lm2:5020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-5020)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_340ba8b975637818).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SignalAsyncIOQueue](https://wiki.libsdl.org/SDL3/SDL_SignalAsyncIOQueue) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WaitAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L4478)

  Block until an async I/O task queue has a completed task.

  **Result:** true if task has completed, false otherwise.

  **Call shape [`SDL_WaitAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L4478):**

  ```lm2
  io\sdl\WaitAsyncIOResult(input_queue input_outcome input_timeoutMS)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function puts the calling thread to sleep until there a task assigned
  to the queue that has finished.

  If a task assigned to the queue has finished, this will return true and
  fill in `outcome` with the details of the task. If no task in the queue has
  finished, this function will return false.

  If a task has completed, this function will free its resources and the task
  pointer will no longer be valid. The task will be removed from the queue.

  It is safe for multiple threads to call this function on the same queue at
  once; a completed task will only go to one of the threads.

  Note that by the nature of various platforms, more than one waiting thread
  may wake to handle a single task, but only one will obtain it, so
  `timeoutMS` is a _maximum_ wait time, and this function may return false
  sooner.

  This function may return false if there was a system error, the OS
  inadvertently awoke multiple threads, or if SDL_SignalAsyncIOQueue() was
  called to wake up all waiting threads without a finished task.

  A timeout can be used to specify a maximum wait time, but rather than
  polling, it is possible to have a timeout of -1 to wait forever, and use
  SDL_SignalAsyncIOQueue() to wake up the waiting threads later.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SignalAsyncIOQueue

  </details>

  **C implementation:** [SDL_asyncio.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-269)

  Source: [SDL_asyncio.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-442) · [LMX adapter: io.lm2:4467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4467) · [SDL_asyncio.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-484) · [LMX adapter: io.lm2:4467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4467)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cdfb6343e805a832).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WaitAsyncIOResult](https://wiki.libsdl.org/SDL3/SDL_WaitAsyncIOResult) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

No arguments. Creates an AsyncIO queue for submitting operations and receiving their results.

- [`io\CreateAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L4992)

  Create a task queue for tracking multiple I/O operations.

  **Result:** a new task queue object or NULL if there was an error; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L4992):**

  ```lm2
  io\sdl\CreateAsyncIOQueue()
  ```

  <a id="worked-capi_dbc4643890281145"></a>
  **LMX example · `SDL_CreateAsyncIOQueue`**

  Save the address returned by `CreateAsyncIOQueue` and check it before accessing the data.

  ```lm2
  @io\sdl\SDL_AsyncIOQueue: address := io\sdl\CreateAsyncIOQueue()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  Async I/O operations are assigned to a queue when started. The queue can be
  checked for completed tasks thereafter.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_DestroyAsyncIOQueue
  sa: SDL_GetAsyncIOResult
  sa: SDL_WaitAsyncIOResult

  </details>

  **C implementation:** [SDL_asyncio.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-196)

  Source: [SDL_asyncio.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-367) · [LMX adapter: io.lm2:4985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4985) · [SDL_asyncio.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-384) · [LMX adapter: io.lm2:4985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4985)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dbc4643890281145).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateAsyncIOQueue](https://wiki.libsdl.org/SDL3/SDL_CreateAsyncIOQueue) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

Queue is a queue created by SDL_CreateAsyncIOQueue; DestroyAsyncIOQueue releases it.

- [`io\DestroyAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5025)

  Destroy a previously-created async I/O task queue.

  **Call shape [`SDL_DestroyAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5025):**

  ```lm2
  io\sdl\DestroyAsyncIOQueue(input_queue)
  ```

  <a id="worked-capi_48f81222c30eb0b6"></a>
  **LMX example · `SDL_DestroyAsyncIOQueue`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      io\sdl\DestroyAsyncIOQueue(queue)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `DestroyAsyncIOQueue`.

  <details>
  <summary>Details from the library documentation</summary>

  If there are still tasks pending for this queue, this call will block until
  those tasks are finished. All those tasks will be deallocated. Their
  results will be lost to the app.

  Any pending reads from SDL_LoadFileAsync() that are still in this queue
  will have their buffers deallocated by this function, to prevent a memory
  leak.

  Once this function is called, the queue is no longer valid and should not
  be used, including by other threads that might access it while destruction
  is blocking on pending tasks.

  Do not destroy a queue that still has threads waiting on it through
  SDL_WaitAsyncIOResult(). You can call SDL_SignalAsyncIOQueue() first to
  unblock those threads, and take measures (such as SDL_WaitThread()) to make
  sure they have finished their wait and won't wait on the queue again.

  threadsafety: It is safe to call this function from any thread, so long as
  no other thread is waiting on the queue with
  SDL_WaitAsyncIOResult.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_asyncio.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-284)

  Source: [SDL_asyncio.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-386) · [LMX adapter: io.lm2:5020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-5020) · [SDL_asyncio.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-414) · [LMX adapter: io.lm2:5020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-5020)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48f81222c30eb0b6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroyAsyncIOQueue](https://wiki.libsdl.org/SDL3/SDL_DestroyAsyncIOQueue) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `context` | The IOStream whose properties or last-operation status is queried. |
| `queue`, `outcome` | GetAsyncIOResult retrieves a completed result from queue without waiting and writes outcome; the bool result reports whether one was obtained. |

- [`io\GetAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L4462)

  Query an async I/O task queue for completed tasks.

  **Result:** true if a task has completed, false otherwise.

  **Call shape [`SDL_GetAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L4462):**

  ```lm2
  io\sdl\GetAsyncIOResult(input_queue input_outcome)
  ```

  <a id="worked-capi_518a57dd33e01ea1"></a>
  **LMX example · `SDL_GetAsyncIOResult`**

  Record the answer from `GetAsyncIOResult` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := io\sdl\GetAsyncIOResult(queue outcome)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  If a task assigned to this queue has finished, this will return true and
  fill in `outcome` with the details of the task. If no task in the queue has
  finished, this function will return false. This function does not block.

  If a task has completed, this function will free its resources and the task
  pointer will no longer be valid. The task will be removed from the queue.

  It is safe for multiple threads to call this function on the same queue at
  once; a completed task will only go to one of the threads.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_WaitAsyncIOResult

  </details>

  **C implementation:** [SDL_asyncio.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-261)

  Source: [SDL_asyncio.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-416) · [LMX adapter: io.lm2:4453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4453) · [SDL_asyncio.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_asyncio.h&lang=en#line-440) · [LMX adapter: io.lm2:4453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-4453)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_518a57dd33e01ea1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetAsyncIOResult](https://wiki.libsdl.org/SDL3/SDL_GetAsyncIOResult) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\GetIOProperties`](../../docs/core_catalog/bindings/io.lm2#L5054)

  Get the properties associated with an SDL_IOStream.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetIOProperties`](../../docs/core_catalog/bindings/io.lm2#L5054):**

  ```lm2
  io\sdl\GetIOProperties(input_context)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1384)

  Source: [SDL_iostream.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-480) · [LMX adapter: io.lm2:5047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-5047) · [SDL_iostream.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-491) · [LMX adapter: io.lm2:5047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-5047)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1bc748c494dd7282).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetIOProperties](https://wiki.libsdl.org/SDL3/SDL_GetIOProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\GetIOStatus`](../../docs/core_catalog/bindings/io.lm2#L5043)

  Query the stream status of an SDL_IOStream.

  **Result:** an SDL_IOStatus enum with the current state.

  **Call shape [`SDL_GetIOStatus`](../../docs/core_catalog/bindings/io.lm2#L5043):**

  ```lm2
  io\sdl\GetIOStatus(input_context)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This information can be useful to decide if a short read or write was due
  to an error, an EOF, or a non-blocking operation that isn't yet ready to
  complete.

  An SDL_IOStream's status is only expected to change after a SDL_ReadIO or
  SDL_WriteIO call; don't expect it to change if you just call this query
  function in a tight loop.

  threadsafety: Do not use the same SDL_IOStream from two threads at once.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_iostream.c:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1206)

  Source: [SDL_iostream.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-493) · [LMX adapter: io.lm2:5036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-5036) · [SDL_iostream.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_iostream.h&lang=en#line-511) · [LMX adapter: io.lm2:5036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-5036)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_da3536255ef7cc1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetIOStatus](https://wiki.libsdl.org/SDL3/SDL_GetIOStatus) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="base-output"></a>
## Output and diagnostics

| Method | Action |
| --- | --- |
| `print` | Output the supplied values under the output contract. |
| `log`, `error` | Record an observation or diagnostic under the selected contract. |

[All operator groups](../operators.en.md)
