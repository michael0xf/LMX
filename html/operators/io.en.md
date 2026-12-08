# Input and output

Input and output — the SDL 3 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `io`.

I/O connects a program to a stream or device. Open the source or destination, then read and write blocks while tracking the number of bytes actually transferred; close the resource after use.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/io.lm2#L4221) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`io\ReadAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4548)

  Start an async read.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ReadAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4548):**

  ```lm2
  io\sdl\ReadAsyncIO(input_asyncio input_ptr input_offset input_size input_queue input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_asyncio.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-143)

  Source: [SDL_asyncio.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L243) · [SDL_asyncio.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11cc620499327d45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadAsyncIO](https://wiki.libsdl.org/SDL3/SDL_ReadAsyncIO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadIO`](../../docs/core_catalog/bindings/io.lm2#L4965)

  Read from a data source.

  **Result:** the number of bytes read, or 0 on end of file or other failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_ReadIO`](../../docs/core_catalog/bindings/io.lm2#L4965):**

  ```lm2
  io\sdl\ReadIO(input_context input_ptr input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1438)

  Source: [SDL_iostream.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L576) · [SDL_iostream.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L604)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dedba7e0bab4929f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadIO](https://wiki.libsdl.org/SDL3/SDL_ReadIO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS16BE`](../../docs/core_catalog/bindings/io.lm2#L4802)

  Use this function to read 16 bits of big-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadS16BE`](../../docs/core_catalog/bindings/io.lm2#L4802):**

  ```lm2
  io\sdl\ReadS16BE(input_src input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1602)

  Source: [SDL_iostream.h:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L906) · [SDL_iostream.h:927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L927)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd037440135c9859).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadS16BE](https://wiki.libsdl.org/SDL3/SDL_ReadS16BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS16LE`](../../docs/core_catalog/bindings/io.lm2#L4810)

  Use this function to read 16 bits of little-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadS16LE`](../../docs/core_catalog/bindings/io.lm2#L4810):**

  ```lm2
  io\sdl\ReadS16LE(input_src input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1583)

  Source: [SDL_iostream.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L860) · [SDL_iostream.h:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L881)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d68c60bf8f91db9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadS16LE](https://wiki.libsdl.org/SDL3/SDL_ReadS16LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS32BE`](../../docs/core_catalog/bindings/io.lm2#L4824)

  Use this function to read 32 bits of big-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadS32BE`](../../docs/core_catalog/bindings/io.lm2#L4824):**

  ```lm2
  io\sdl\ReadS32BE(input_src input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1640)

  Source: [SDL_iostream.h:998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L998) · [SDL_iostream.h:1019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1019)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c720c815ef896f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadS32BE](https://wiki.libsdl.org/SDL3/SDL_ReadS32BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS32LE`](../../docs/core_catalog/bindings/io.lm2#L4832)

  Use this function to read 32 bits of little-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadS32LE`](../../docs/core_catalog/bindings/io.lm2#L4832):**

  ```lm2
  io\sdl\ReadS32LE(input_src input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1621)

  Source: [SDL_iostream.h:952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L952) · [SDL_iostream.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L973)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86b992e9f88aa2de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadS32LE](https://wiki.libsdl.org/SDL3/SDL_ReadS32LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS64BE`](../../docs/core_catalog/bindings/io.lm2#L4846)

  Use this function to read 64 bits of big-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadS64BE`](../../docs/core_catalog/bindings/io.lm2#L4846):**

  ```lm2
  io\sdl\ReadS64BE(input_src input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1678)

  Source: [SDL_iostream.h:1090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1090) · [SDL_iostream.h:1111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1111)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1f3ddc584bb9621).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadS64BE](https://wiki.libsdl.org/SDL3/SDL_ReadS64BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS64LE`](../../docs/core_catalog/bindings/io.lm2#L4854)

  Use this function to read 64 bits of little-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadS64LE`](../../docs/core_catalog/bindings/io.lm2#L4854):**

  ```lm2
  io\sdl\ReadS64LE(input_src input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1659)

  Source: [SDL_iostream.h:1044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1044) · [SDL_iostream.h:1065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1065)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_649f94bfa68e4eac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadS64LE](https://wiki.libsdl.org/SDL3/SDL_ReadS64LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadS8`](../../docs/core_catalog/bindings/io.lm2#L4868)

  Use this function to read a signed byte from an SDL_IOStream.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ReadS8`](../../docs/core_catalog/bindings/io.lm2#L4868):**

  ```lm2
  io\sdl\ReadS8(input_src input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1555)

  Source: [SDL_iostream.h:818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L818) · [SDL_iostream.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L835)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88633d986700ea3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadS8](https://wiki.libsdl.org/SDL3/SDL_ReadS8) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU16BE`](../../docs/core_catalog/bindings/io.lm2#L4882)

  Use this function to read 16 bits of big-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadU16BE`](../../docs/core_catalog/bindings/io.lm2#L4882):**

  ```lm2
  io\sdl\ReadU16BE(input_src input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1588)

  Source: [SDL_iostream.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L883) · [SDL_iostream.h:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L904)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_94624282ec7bc239).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadU16BE](https://wiki.libsdl.org/SDL3/SDL_ReadU16BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU16LE`](../../docs/core_catalog/bindings/io.lm2#L4890)

  Use this function to read 16 bits of little-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadU16LE`](../../docs/core_catalog/bindings/io.lm2#L4890):**

  ```lm2
  io\sdl\ReadU16LE(input_src input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1569)

  Source: [SDL_iostream.h:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L837) · [SDL_iostream.h:858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L858)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4bbed713f68a7d61).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadU16LE](https://wiki.libsdl.org/SDL3/SDL_ReadU16LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU32BE`](../../docs/core_catalog/bindings/io.lm2#L4904)

  Use this function to read 32 bits of big-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadU32BE`](../../docs/core_catalog/bindings/io.lm2#L4904):**

  ```lm2
  io\sdl\ReadU32BE(input_src input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1626)

  Source: [SDL_iostream.h:975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L975) · [SDL_iostream.h:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c0d467cfcd67a76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadU32BE](https://wiki.libsdl.org/SDL3/SDL_ReadU32BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU32LE`](../../docs/core_catalog/bindings/io.lm2#L4912)

  Use this function to read 32 bits of little-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadU32LE`](../../docs/core_catalog/bindings/io.lm2#L4912):**

  ```lm2
  io\sdl\ReadU32LE(input_src input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1607)

  Source: [SDL_iostream.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L929) · [SDL_iostream.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L950)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_37193cbd9f7fc12c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadU32LE](https://wiki.libsdl.org/SDL3/SDL_ReadU32LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU64BE`](../../docs/core_catalog/bindings/io.lm2#L4926)

  Use this function to read 64 bits of big-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadU64BE`](../../docs/core_catalog/bindings/io.lm2#L4926):**

  ```lm2
  io\sdl\ReadU64BE(input_src input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1664)

  Source: [SDL_iostream.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1067) · [SDL_iostream.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1088)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43b21d739d06e989).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadU64BE](https://wiki.libsdl.org/SDL3/SDL_ReadU64BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU64LE`](../../docs/core_catalog/bindings/io.lm2#L4934)

  Use this function to read 64 bits of little-endian data from an SDL_IOStream and return in native format.

  **Result:** true on successful read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadU64LE`](../../docs/core_catalog/bindings/io.lm2#L4934):**

  ```lm2
  io\sdl\ReadU64LE(input_src input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1645)

  Source: [SDL_iostream.h:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1021) · [SDL_iostream.h:1042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1042)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2caa22f9a1394211).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadU64LE](https://wiki.libsdl.org/SDL3/SDL_ReadU64LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\ReadU8`](../../docs/core_catalog/bindings/io.lm2#L4948)

  Use this function to read a byte from an SDL_IOStream.

  **Result:** true on success or false on failure or EOF; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadU8`](../../docs/core_catalog/bindings/io.lm2#L4948):**

  ```lm2
  io\sdl\ReadU8(input_src input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1541)

  Source: [SDL_iostream.c:1539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/io/SDL_iostream.c#L1539) · [SDL_iostream.h:799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L799)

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

- [`io\FlushIO`](../../docs/core_catalog/bindings/io.lm2#L5121)

  Flush any buffered data in the stream.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_FlushIO`](../../docs/core_catalog/bindings/io.lm2#L5121):**

  ```lm2
  io\sdl\FlushIO(input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1519)

  Source: [SDL_iostream.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L683) · [SDL_iostream.h:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ab739bef53a8ca6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_FlushIO](https://wiki.libsdl.org/SDL3/SDL_FlushIO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4560)

  Start an async write.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_WriteAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4560):**

  ```lm2
  io\sdl\WriteAsyncIO(input_asyncio input_ptr input_offset input_size input_queue input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_asyncio.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-148)

  Source: [SDL_asyncio.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L281) · [SDL_asyncio.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_52b4af241f4bee64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteAsyncIO](https://wiki.libsdl.org/SDL3/SDL_WriteAsyncIO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteIO`](../../docs/core_catalog/bindings/io.lm2#L4754)

  Write to an SDL_IOStream data stream.

  **Result:** the number of bytes written, which will be less than `size` on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_WriteIO`](../../docs/core_catalog/bindings/io.lm2#L4754):**

  ```lm2
  io\sdl\WriteIO(input_context input_ptr input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1461)

  Source: [SDL_iostream.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L606) · [SDL_iostream.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L640)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a7a2c024a8dd7a77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteIO](https://wiki.libsdl.org/SDL3/SDL_WriteIO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS16BE`](../../docs/core_catalog/bindings/io.lm2#L4574)

  Use this function to write 16 bits in native format to an SDL_IOStream as big-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteS16BE`](../../docs/core_catalog/bindings/io.lm2#L4574):**

  ```lm2
  io\sdl\WriteS16BE(input_dst input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1710)

  Source: [SDL_iostream.h:1205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1205) · [SDL_iostream.h:1221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1221)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8518e7b86c48efd8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteS16BE](https://wiki.libsdl.org/SDL3/SDL_WriteS16BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS16LE`](../../docs/core_catalog/bindings/io.lm2#L4582)

  Use this function to write 16 bits in native format to an SDL_IOStream as little-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteS16LE`](../../docs/core_catalog/bindings/io.lm2#L4582):**

  ```lm2
  io\sdl\WriteS16LE(input_dst input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1699)

  Source: [SDL_iostream.h:1168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1168) · [SDL_iostream.h:1185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1185)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87fa3289010eeea2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteS16LE](https://wiki.libsdl.org/SDL3/SDL_WriteS16LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS32BE`](../../docs/core_catalog/bindings/io.lm2#L4596)

  Use this function to write 32 bits in native format to an SDL_IOStream as big-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteS32BE`](../../docs/core_catalog/bindings/io.lm2#L4596):**

  ```lm2
  io\sdl\WriteS32BE(input_dst input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1732)

  Source: [SDL_iostream.h:1279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1279) · [SDL_iostream.h:1295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1295)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_46c12011a1ad195d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteS32BE](https://wiki.libsdl.org/SDL3/SDL_WriteS32BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS32LE`](../../docs/core_catalog/bindings/io.lm2#L4604)

  Use this function to write 32 bits in native format to an SDL_IOStream as little-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteS32LE`](../../docs/core_catalog/bindings/io.lm2#L4604):**

  ```lm2
  io\sdl\WriteS32LE(input_dst input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1721)

  Source: [SDL_iostream.h:1242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1242) · [SDL_iostream.h:1259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1259)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b53546b00ac1af6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteS32LE](https://wiki.libsdl.org/SDL3/SDL_WriteS32LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS64BE`](../../docs/core_catalog/bindings/io.lm2#L4618)

  Use this function to write 64 bits in native format to an SDL_IOStream as big-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteS64BE`](../../docs/core_catalog/bindings/io.lm2#L4618):**

  ```lm2
  io\sdl\WriteS64BE(input_dst input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1754)

  Source: [SDL_iostream.h:1353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1353) · [SDL_iostream.h:1369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1369)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7afe0cb5cb3b31f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteS64BE](https://wiki.libsdl.org/SDL3/SDL_WriteS64BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS64LE`](../../docs/core_catalog/bindings/io.lm2#L4626)

  Use this function to write 64 bits in native format to an SDL_IOStream as little-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteS64LE`](../../docs/core_catalog/bindings/io.lm2#L4626):**

  ```lm2
  io\sdl\WriteS64LE(input_dst input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1743)

  Source: [SDL_iostream.h:1316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1316) · [SDL_iostream.h:1333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1333)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80c80556ccff45f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteS64LE](https://wiki.libsdl.org/SDL3/SDL_WriteS64LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteS8`](../../docs/core_catalog/bindings/io.lm2#L4657)

  Use this function to write a signed byte to an SDL_IOStream.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteS8`](../../docs/core_catalog/bindings/io.lm2#L4657):**

  ```lm2
  io\sdl\WriteS8(input_dst input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1688)

  Source: [SDL_iostream.h:1135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1135) · [SDL_iostream.h:1147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1147)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c919777218a34b19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteS8](https://wiki.libsdl.org/SDL3/SDL_WriteS8) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU16BE`](../../docs/core_catalog/bindings/io.lm2#L4671)

  Use this function to write 16 bits in native format to an SDL_IOStream as big-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteU16BE`](../../docs/core_catalog/bindings/io.lm2#L4671):**

  ```lm2
  io\sdl\WriteU16BE(input_dst input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1704)

  Source: [SDL_iostream.h:1187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1187) · [SDL_iostream.h:1203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1203)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_454dd80b3b660f6c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteU16BE](https://wiki.libsdl.org/SDL3/SDL_WriteU16BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU16LE`](../../docs/core_catalog/bindings/io.lm2#L4679)

  Use this function to write 16 bits in native format to an SDL_IOStream as little-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteU16LE`](../../docs/core_catalog/bindings/io.lm2#L4679):**

  ```lm2
  io\sdl\WriteU16LE(input_dst input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1693)

  Source: [SDL_iostream.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1149) · [SDL_iostream.h:1166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1166)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3099b9412f0c01f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteU16LE](https://wiki.libsdl.org/SDL3/SDL_WriteU16LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU32BE`](../../docs/core_catalog/bindings/io.lm2#L4693)

  Use this function to write 32 bits in native format to an SDL_IOStream as big-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteU32BE`](../../docs/core_catalog/bindings/io.lm2#L4693):**

  ```lm2
  io\sdl\WriteU32BE(input_dst input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1726)

  Source: [SDL_iostream.h:1261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1261) · [SDL_iostream.h:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f65ea4d2c6d3d241).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteU32BE](https://wiki.libsdl.org/SDL3/SDL_WriteU32BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU32LE`](../../docs/core_catalog/bindings/io.lm2#L4701)

  Use this function to write 32 bits in native format to an SDL_IOStream as little-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteU32LE`](../../docs/core_catalog/bindings/io.lm2#L4701):**

  ```lm2
  io\sdl\WriteU32LE(input_dst input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1715)

  Source: [SDL_iostream.h:1223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1223) · [SDL_iostream.h:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1240)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57eb469431f940ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteU32LE](https://wiki.libsdl.org/SDL3/SDL_WriteU32LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU64BE`](../../docs/core_catalog/bindings/io.lm2#L4715)

  Use this function to write 64 bits in native format to an SDL_IOStream as big-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteU64BE`](../../docs/core_catalog/bindings/io.lm2#L4715):**

  ```lm2
  io\sdl\WriteU64BE(input_dst input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1748)

  Source: [SDL_iostream.h:1335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1335) · [SDL_iostream.h:1351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1351)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e6010b3f05944bf7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteU64BE](https://wiki.libsdl.org/SDL3/SDL_WriteU64BE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU64LE`](../../docs/core_catalog/bindings/io.lm2#L4723)

  Use this function to write 64 bits in native format to an SDL_IOStream as little-endian data.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteU64LE`](../../docs/core_catalog/bindings/io.lm2#L4723):**

  ```lm2
  io\sdl\WriteU64LE(input_dst input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1737)

  Source: [SDL_iostream.h:1297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1297) · [SDL_iostream.h:1314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1314)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90d504700062861e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteU64LE](https://wiki.libsdl.org/SDL3/SDL_WriteU64LE) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WriteU8`](../../docs/core_catalog/bindings/io.lm2#L4737)

  Use this function to write a byte to an SDL_IOStream.

  **Result:** true on successful write or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_WriteU8`](../../docs/core_catalog/bindings/io.lm2#L4737):**

  ```lm2
  io\sdl\WriteU8(input_dst input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1683)

  Source: [SDL_iostream.h:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1121) · [SDL_iostream.h:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L1133)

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

- [`io\CloseAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4526)

  Close and free any allocated resources for an async I/O object.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CloseAsyncIO`](../../docs/core_catalog/bindings/io.lm2#L4526):**

  ```lm2
  io\sdl\CloseAsyncIO(input_asyncio input_flush input_queue input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_asyncio.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-153)

  Source: [SDL_asyncio.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L318) · [SDL_asyncio.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L365)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad3e9ba91043c221).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CloseAsyncIO](https://wiki.libsdl.org/SDL3/SDL_CloseAsyncIO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\CloseIO`](../../docs/core_catalog/bindings/io.lm2#L5114)

  Close and free an allocated SDL_IOStream structure.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CloseIO`](../../docs/core_catalog/bindings/io.lm2#L5114):**

  ```lm2
  io\sdl\CloseIO(input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1235)

  Source: [SDL_iostream.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L448) · [SDL_iostream.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L478)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2891f35ac4ebef56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CloseIO](https://wiki.libsdl.org/SDL3/SDL_CloseIO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\GetAsyncIOSize`](../../docs/core_catalog/bindings/io.lm2#L5045)

  Use this function to get the size of the data stream in an SDL_AsyncIO.

  **Result:** the size of the data stream in the SDL_IOStream on success or a
  negative error code on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetAsyncIOSize`](../../docs/core_catalog/bindings/io.lm2#L5045):**

  ```lm2
  io\sdl\GetAsyncIOSize(input_asyncio)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_asyncio.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-86)

  Source: [SDL_asyncio.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L226) · [SDL_asyncio.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_36eb2ae2a864f6af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetAsyncIOSize](https://wiki.libsdl.org/SDL3/SDL_GetAsyncIOSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\GetIOSize`](../../docs/core_catalog/bindings/io.lm2#L5096)

  Use this function to get the size of the data stream in an SDL_IOStream.

  **Result:** the size of the data stream in the SDL_IOStream on success or a
  negative error code on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetIOSize`](../../docs/core_catalog/bindings/io.lm2#L5096):**

  ```lm2
  io\sdl\GetIOSize(input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1397)

  Source: [SDL_iostream.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L513) · [SDL_iostream.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L525)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f9582f3383d9db7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetIOSize](https://wiki.libsdl.org/SDL3/SDL_GetIOSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\OpenIO`](../../docs/core_catalog/bindings/io.lm2#L5011)

  Create a custom SDL_IOStream.

  **Result:** a pointer to the allocated memory on success or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_OpenIO`](../../docs/core_catalog/bindings/io.lm2#L5011):**

  ```lm2
  io\sdl\OpenIO(input_iface input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1215)

  Source: [SDL_iostream.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L419) · [SDL_iostream.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L446)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d90f2b80ca07355).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OpenIO](https://wiki.libsdl.org/SDL3/SDL_OpenIO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\SeekIO`](../../docs/core_catalog/bindings/io.lm2#L4643)

  Seek within an SDL_IOStream data stream.

  **Result:** the final offset in the data stream after the seek or -1 on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_SeekIO`](../../docs/core_catalog/bindings/io.lm2#L4643):**

  ```lm2
  io\sdl\SeekIO(input_context input_offset input_whence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1419)

  Source: [SDL_iostream.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L527) · [SDL_iostream.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fee001105d4a0842).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SeekIO](https://wiki.libsdl.org/SDL3/SDL_SeekIO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\TellIO`](../../docs/core_catalog/bindings/io.lm2#L5103)

  Determine the current read/write offset in an SDL_IOStream data stream.

  **Result:** the current offset in the stream, or -1 if the information can not
  be determined.

  **Call shape [`SDL_TellIO`](../../docs/core_catalog/bindings/io.lm2#L5103):**

  ```lm2
  io\sdl\TellIO(input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1433)

  Source: [SDL_iostream.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L556) · [SDL_iostream.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L574)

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

- [`io\AsyncIOFromFile`](../../docs/core_catalog/bindings/io.lm2#L4404)

  Use this function to create a new SDL_AsyncIO object for reading from and/or writing to a named file.

  **Result:** a pointer to the SDL_AsyncIO structure that is created or NULL on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_AsyncIOFromFile`](../../docs/core_catalog/bindings/io.lm2#L4404):**

  ```lm2
  io\sdl\AsyncIOFromFile(input_file input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_asyncio.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-46)

  Source: [SDL_asyncio.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L185) · [SDL_asyncio.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L224)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57c4c4a7748c39e1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_AsyncIOFromFile](https://wiki.libsdl.org/SDL3/SDL_AsyncIOFromFile) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOFromConstMem`](../../docs/core_catalog/bindings/io.lm2#L4478)

  Use this function to prepare a read-only memory buffer for use with SDL_IOStream.

  **Result:** a pointer to a new SDL_IOStream structure or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_IOFromConstMem`](../../docs/core_catalog/bindings/io.lm2#L4478):**

  ```lm2
  io\sdl\IOFromConstMem(input_mem input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1065)

  Source: [SDL_iostream.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L336) · [SDL_iostream.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L381)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_17c9c5cb28f93785).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_IOFromConstMem](https://wiki.libsdl.org/SDL3/SDL_IOFromConstMem) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOFromDynamicMem`](../../docs/core_catalog/bindings/io.lm2#L5032)

  Use this function to create an SDL_IOStream that is backed by dynamically allocated memory.

  **Result:** a pointer to a new SDL_IOStream structure or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_IOFromDynamicMem`](../../docs/core_catalog/bindings/io.lm2#L5032):**

  ```lm2
  io\sdl\IOFromDynamicMem()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_iostream.c:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1182)

  Source: [SDL_iostream.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L383) · [SDL_iostream.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L411)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9318dfcf68c9ca56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_IOFromDynamicMem](https://wiki.libsdl.org/SDL3/SDL_IOFromDynamicMem) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOFromFile`](../../docs/core_catalog/bindings/io.lm2#L4418)

  Use this function to create a new SDL_IOStream structure for reading from and/or writing to a named file.

  **Result:** a pointer to the SDL_IOStream structure that is created or NULL on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_IOFromFile`](../../docs/core_catalog/bindings/io.lm2#L4418):**

  ```lm2
  io\sdl\IOFromFile(input_file input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-873)

  Source: [SDL_iostream.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L192) · [SDL_iostream.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32e1add7349b3f3d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_IOFromFile](https://wiki.libsdl.org/SDL3/SDL_IOFromFile) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOFromMem`](../../docs/core_catalog/bindings/io.lm2#L4995)

  Use this function to prepare a read-write memory buffer for use with SDL_IOStream.

  **Result:** a pointer to a new SDL_IOStream structure or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_IOFromMem`](../../docs/core_catalog/bindings/io.lm2#L4995):**

  ```lm2
  io\sdl\IOFromMem(input_mem input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1027)

  Source: [SDL_iostream.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L285) · [SDL_iostream.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L330)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42dcd98a93f814d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_IOFromMem](https://wiki.libsdl.org/SDL3/SDL_IOFromMem) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5abb5d2c85545e9f)

  Print to an SDL_IOStream data stream.

  **Result:** the number of bytes written or 0 on failure; call SDL_GetError()
  for more information.

  **Call form `SDL_IOprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [SDL_iostream.c:1484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1484)

  Source: [SDL_iostream.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L642) · [SDL_iostream.h:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L661)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5abb5d2c85545e9f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_IOprintf](https://wiki.libsdl.org/SDL3/SDL_IOprintf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\IOvprintf`](../../docs/core_catalog/bindings/io.lm2#L4788)

  Print to an SDL_IOStream data stream.

  **Result:** the number of bytes written or 0 on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_IOvprintf`](../../docs/core_catalog/bindings/io.lm2#L4788):**

  ```lm2
  io\sdl\IOvprintf(input_context input_fmt input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1503)

  Source: [SDL_iostream.h:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L663) · [SDL_iostream.h:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L681)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e52326aac0c4136).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_IOvprintf](https://wiki.libsdl.org/SDL3/SDL_IOvprintf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\LoadFile`](../../docs/core_catalog/bindings/io.lm2#L4464)

  Load all the data from a file path.

  **Result:** the data or NULL on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_LoadFile`](../../docs/core_catalog/bindings/io.lm2#L4464):**

  ```lm2
  io\sdl\LoadFile(input_file input_datasize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1320)

  Source: [SDL_iostream.h:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L729) · [SDL_iostream.h:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L750)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d06c86e278006736).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LoadFile](https://wiki.libsdl.org/SDL3/SDL_LoadFile) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\LoadFileAsync`](../../docs/core_catalog/bindings/io.lm2#L4450)

  Load all the data from a file path, asynchronously.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_LoadFileAsync`](../../docs/core_catalog/bindings/io.lm2#L4450):**

  ```lm2
  io\sdl\LoadFileAsync(input_file input_queue input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_asyncio.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-310)

  Source: [SDL_asyncio.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L510) · [SDL_asyncio.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L542)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_427e13d6d7ec9b70).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LoadFileAsync](https://wiki.libsdl.org/SDL3/SDL_LoadFileAsync) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\LoadFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4981)

  Load all the data from an SDL data stream.

  **Result:** the data or NULL on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_LoadFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4981):**

  ```lm2
  io\sdl\LoadFile_IO(input_src input_datasize input_closeio)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1249)

  Source: [SDL_iostream.c:1248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/io/SDL_iostream.c#L1248) · [SDL_iostream.h:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L703)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f5f4773057cae72).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LoadFile_IO](https://wiki.libsdl.org/SDL3/SDL_LoadFile_IO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\SaveFile`](../../docs/core_catalog/bindings/io.lm2#L4434)

  Save all the data into a file path.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SaveFile`](../../docs/core_catalog/bindings/io.lm2#L4434):**

  ```lm2
  io\sdl\SaveFile(input_file input_data input_datasize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1375)

  Source: [SDL_iostream.h:773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L773) · [SDL_iostream.h:790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L790)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e68a64e18b96cb39).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SaveFile](https://wiki.libsdl.org/SDL3/SDL_SaveFile) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\SaveFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4772)

  Save all the data into an SDL data stream.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SaveFile_IO`](../../docs/core_catalog/bindings/io.lm2#L4772):**

  ```lm2
  io\sdl\SaveFile_IO(input_src input_data input_datasize input_closeio)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1332)

  Source: [SDL_iostream.h:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L752) · [SDL_iostream.h:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L771)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3bde34c37628f5b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SaveFile_IO](https://wiki.libsdl.org/SDL3/SDL_SaveFile_IO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\SignalAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5061)

  Wake up any threads that are blocking in SDL_WaitAsyncIOResult().

  **Call shape [`SDL_SignalAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5061):**

  ```lm2
  io\sdl\SignalAsyncIOQueue(input_queue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_asyncio.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-277)

  Source: [SDL_asyncio.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L486) · [SDL_asyncio.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L508)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_340ba8b975637818).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SignalAsyncIOQueue](https://wiki.libsdl.org/SDL3/SDL_SignalAsyncIOQueue) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\WaitAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L4508)

  Block until an async I/O task queue has a completed task.

  **Result:** true if task has completed, false otherwise.

  **Call shape [`SDL_WaitAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L4508):**

  ```lm2
  io\sdl\WaitAsyncIOResult(input_queue input_outcome input_timeoutMS)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_asyncio.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-269)

  Source: [SDL_asyncio.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L442) · [SDL_asyncio.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cdfb6343e805a832).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WaitAsyncIOResult](https://wiki.libsdl.org/SDL3/SDL_WaitAsyncIOResult) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

No arguments. Creates an AsyncIO queue for submitting operations and receiving their results.

- [`io\CreateAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5022)

  Create a task queue for tracking multiple I/O operations.

  **Result:** a new task queue object or NULL if there was an error; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5022):**

  ```lm2
  io\sdl\CreateAsyncIOQueue()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_asyncio.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-196)

  Source: [SDL_asyncio.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L367) · [SDL_asyncio.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L384)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dbc4643890281145).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateAsyncIOQueue](https://wiki.libsdl.org/SDL3/SDL_CreateAsyncIOQueue) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

Queue is a queue created by SDL_CreateAsyncIOQueue; DestroyAsyncIOQueue releases it.

- [`io\DestroyAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5055)

  Destroy a previously-created async I/O task queue.

  **Call shape [`SDL_DestroyAsyncIOQueue`](../../docs/core_catalog/bindings/io.lm2#L5055):**

  ```lm2
  io\sdl\DestroyAsyncIOQueue(input_queue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_asyncio.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-284)

  Source: [SDL_asyncio.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L386) · [SDL_asyncio.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L414)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48f81222c30eb0b6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroyAsyncIOQueue](https://wiki.libsdl.org/SDL3/SDL_DestroyAsyncIOQueue) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `context` | The IOStream whose properties or last-operation status is queried. |
| `queue`, `outcome` | GetAsyncIOResult retrieves a completed result from queue without waiting and writes outcome; the bool result reports whether one was obtained. |

- [`io\GetAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L4492)

  Query an async I/O task queue for completed tasks.

  **Result:** true if a task has completed, false otherwise.

  **Call shape [`SDL_GetAsyncIOResult`](../../docs/core_catalog/bindings/io.lm2#L4492):**

  ```lm2
  io\sdl\GetAsyncIOResult(input_queue input_outcome)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_asyncio.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_asyncio.c&lang=en#line-261)

  Source: [SDL_asyncio.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L416) · [SDL_asyncio.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_asyncio.h#L440)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_518a57dd33e01ea1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetAsyncIOResult](https://wiki.libsdl.org/SDL3/SDL_GetAsyncIOResult) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\GetIOProperties`](../../docs/core_catalog/bindings/io.lm2#L5084)

  Get the properties associated with an SDL_IOStream.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetIOProperties`](../../docs/core_catalog/bindings/io.lm2#L5084):**

  ```lm2
  io\sdl\GetIOProperties(input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1384)

  Source: [SDL_iostream.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L480) · [SDL_iostream.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L491)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1bc748c494dd7282).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetIOProperties](https://wiki.libsdl.org/SDL3/SDL_GetIOProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\GetIOStatus`](../../docs/core_catalog/bindings/io.lm2#L5073)

  Query the stream status of an SDL_IOStream.

  **Result:** an SDL_IOStatus enum with the current state.

  **Call shape [`SDL_GetIOStatus`](../../docs/core_catalog/bindings/io.lm2#L5073):**

  ```lm2
  io\sdl\GetIOStatus(input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_iostream.c:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fio%2FSDL_iostream.c&lang=en#line-1206)

  Source: [SDL_iostream.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L493) · [SDL_iostream.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_iostream.h#L511)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_da3536255ef7cc1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetIOStatus](https://wiki.libsdl.org/SDL3/SDL_GetIOStatus) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="base-output"></a>
## Output and diagnostics

| Method | Action |
| --- | --- |
| `print` | Output the supplied values under the output contract. |
| `log`, `error` | Record an observation or diagnostic under the selected contract. |

[All operator groups](../operators.en.md)
