# Types and values

Types and values — the CMP, MPack, QCBOR, SDL 3 and TinyCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_cmp.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L652) | Read and write MessagePack through caller-supplied I/O callbacks. |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_mpack.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L2788) | MessagePack readers, writers, tags and trees. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L15388) | Byte swapping for fixed-width numeric values. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) · [Example](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L8649) | CBOR encoding and decoding with semantic tags. |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2) · [Example](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L15475) | A compact CBOR encoder and decoder with caller-supplied memory buffers and explicit error results. |

<a id="purpose-values"></a>
## Types and values

A value has a type and the corresponding payload. Inspect the type before reading a number, string or container size; a MessagePack array tag is distinct from the array contents.

### Numeric values and byte order

| Arguments | Meaning and use |
| --- | --- |
| `node`, `value`, `obj`, `tag` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `buffer`, `buffer_size` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |
| `num`, `d`, `arg1`, `i`, `x`, `b`, `f`, `u` | A scalar used to build a tag, or a number whose bytes are swapped. For SDL_Swap*, arg1 is the number itself, not an array address. |

- [`document\binary\Swap16`](../../docs/core_catalog/bindings/document.lm2#L15408)

  **Call shape [`SDL_Swap16`](../../docs/core_catalog/bindings/document.lm2#L15408):**

  ```lm2
  document\binary\sdl\Swap16(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (6)</summary>

  - [SDL_endian.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-247) · [LMX adapter: document.lm2:15403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15403)
  - [SDL_endian.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-253) · [LMX adapter: document.lm2:15403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15403)
  - [SDL_endian.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-259) · [LMX adapter: document.lm2:15403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15403)
  - [SDL_endian.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-267) · [LMX adapter: document.lm2:15403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15403)
  - [SDL_endian.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-279) · [LMX adapter: document.lm2:15403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15403)
  - [SDL_endian.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-447) · [LMX adapter: document.lm2:15403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15403)

  </details>

  Source: [SDL_endian.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-273) · [LMX adapter: document.lm2:15403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15403) · [SDL_endian.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-401) · [LMX adapter: document.lm2:15403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15403)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dd0247853a9ed5b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_Swap16](https://wiki.libsdl.org/SDL3/SDL_Swap16) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`document\binary\Swap32`](../../docs/core_catalog/bindings/document.lm2#L15430)

  **Call shape [`SDL_Swap32`](../../docs/core_catalog/bindings/document.lm2#L15430):**

  ```lm2
  document\binary\sdl\Swap32(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (6)</summary>

  - [SDL_endian.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-294) · [LMX adapter: document.lm2:15425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15425)
  - [SDL_endian.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-300) · [LMX adapter: document.lm2:15425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15425)
  - [SDL_endian.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-306) · [LMX adapter: document.lm2:15425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15425)
  - [SDL_endian.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-316) · [LMX adapter: document.lm2:15425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15425)
  - [SDL_endian.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-328) · [LMX adapter: document.lm2:15425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15425)
  - [SDL_endian.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-468) · [LMX adapter: document.lm2:15425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15425)

  </details>

  Source: [SDL_endian.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-322) · [LMX adapter: document.lm2:15425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15425) · [SDL_endian.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-401) · [LMX adapter: document.lm2:15425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15425)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1c31924966645fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_Swap32](https://wiki.libsdl.org/SDL3/SDL_Swap32) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`document\binary\Swap64`](../../docs/core_catalog/bindings/document.lm2#L15452)

  **Call shape [`SDL_Swap64`](../../docs/core_catalog/bindings/document.lm2#L15452):**

  ```lm2
  document\binary\sdl\Swap64(input_arg1)
  ```

  **Implementation in header — source variants:** [SDL_endian.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-344) · [LMX adapter: document.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15447) · [SDL_endian.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-359) · [LMX adapter: document.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15447) · [SDL_endian.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-373) · [LMX adapter: document.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15447) · [SDL_endian.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-489) · [LMX adapter: document.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15447)

  Source: [SDL_endian.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-365) · [LMX adapter: document.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15447) · [SDL_endian.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-401) · [LMX adapter: document.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15447)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eaea77c5039271de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_Swap64](https://wiki.libsdl.org/SDL3/SDL_Swap64) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`document\binary\SwapFloat`](../../docs/core_catalog/bindings/document.lm2#L15464)

  Byte-swap a floating point number.

  **Result:** x, with its bytes in the opposite endian order.

  **Call shape [`SDL_SwapFloat`](../../docs/core_catalog/bindings/document.lm2#L15464):**

  ```lm2
  document\binary\sdl\SwapFloat(input_x)
  ```

  <a id="worked-capi_fe01c7bc3ced75fa"></a>
  **LMX example · `SDL_SwapFloat`**

  Measure how far the result of `SwapFloat` lies from `reference`.

  ```lm2
  float: observed := document\binary\sdl\SwapFloat(x), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  This will always byte-swap the value, whether it's currently in the native
  byteorder of the system or not. You should use SDL_SwapFloatLE or
  SDL_SwapFloatBE instead, in most cases.

  Note that this is a forced-inline function in a header, and not a public
  API function available in the SDL library (which is to say, the code is
  embedded in the calling program and the linker and dynamic loader will not
  be able to find this function inside SDL itself).

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **Implementation in header:** [SDL_endian.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-408) · [LMX adapter: document.lm2:15457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15457)

  Source: [SDL_endian.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-389) · [LMX adapter: document.lm2:15457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15457) · [SDL_endian.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-408) · [LMX adapter: document.lm2:15457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15457)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe01c7bc3ced75fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SwapFloat](https://wiki.libsdl.org/SDL3/SDL_SwapFloat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`document\binary\cbor_value_is_boolean`](../../docs/core_catalog/bindings/document.lm2#L16473)

  Booleans

  **Call shape [`cbor_value_is_boolean`](../../docs/core_catalog/bindings/document.lm2#L16473):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_boolean(input_value)
  ```

  **Implementation in header:** [cbor.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-391) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  Source: [cbor.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-390) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461) · [cbor.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-391) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2ac31514c16c4bb6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:391 (tinycbor: cbor_value_is_boolean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-391) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

- [`document\binary\cbor_value_is_double`](../../docs/core_catalog/bindings/document.lm2#L16484)

  **Call shape [`cbor_value_is_double`](../../docs/core_catalog/bindings/document.lm2#L16484):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_double(input_value)
  ```

  **Implementation in header:** [cbor.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-624) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  Source: [cbor.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-624) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_32d87554f8cac0c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:624 (tinycbor: cbor_value_is_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-624) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

- [`document\binary\cbor_value_is_float`](../../docs/core_catalog/bindings/document.lm2#L16489)

  **Call shape [`cbor_value_is_float`](../../docs/core_catalog/bindings/document.lm2#L16489):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_float(input_value)
  ```

  **Implementation in header:** [cbor.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-612) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  Source: [cbor.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-612) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_f2ffd961da556af2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:612 (tinycbor: cbor_value_is_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-612) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

- [`document\binary\cbor_value_is_half_float`](../../docs/core_catalog/bindings/document.lm2#L16495)

  Floating point

  **Call shape [`cbor_value_is_half_float`](../../docs/core_catalog/bindings/document.lm2#L16495):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_half_float(input_value)
  ```

  **Implementation in header:** [cbor.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-599) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  Source: [cbor.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-598) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461) · [cbor.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-599) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_0f41aa2e09f7fe52).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:599 (tinycbor: cbor_value_is_half_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-599) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

- [`document\binary\cbor_value_is_integer`](../../docs/core_catalog/bindings/document.lm2#L16501)

  Integers

  **Call shape [`cbor_value_is_integer`](../../docs/core_catalog/bindings/document.lm2#L16501):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_integer(input_value)
  ```

  **Implementation in header:** [cbor.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-411) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  Source: [cbor.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-410) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461) · [cbor.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-411) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_774c9801f967b7b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:411 (tinycbor: cbor_value_is_integer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-411) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

- [`document\binary\cbor_value_is_negative_integer`](../../docs/core_catalog/bindings/document.lm2#L16516)

  **Call shape [`cbor_value_is_negative_integer`](../../docs/core_catalog/bindings/document.lm2#L16516):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_negative_integer(input_value)
  ```

  **Implementation in header:** [cbor.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-415) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  Source: [cbor.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-415) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_21099cffbce46150).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:415 (tinycbor: cbor_value_is_negative_integer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-415) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

- [`document\binary\cbor_value_is_unsigned_integer`](../../docs/core_catalog/bindings/document.lm2#L16549)

  **Call shape [`cbor_value_is_unsigned_integer`](../../docs/core_catalog/bindings/document.lm2#L16549):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_unsigned_integer(input_value)
  ```

  **Implementation in header:** [cbor.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-413) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  Source: [cbor.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-413) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_a152960d8960cc9f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:413 (tinycbor: cbor_value_is_unsigned_integer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-413) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

- [`document\binary\cmp_object_as_bool`](../../docs/core_catalog/bindings/document.lm2#L2258)

  **Call shape [`cmp_object_as_bool`](../../docs/core_catalog/bindings/document.lm2#L2258):**

  ```lm2
  document\binary\cmp\cmp_object_as_bool(input_obj input_b)
  ```

  **C implementation:** [cmp.c:3429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3429)

  Source: [cmp.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-543) · [LMX adapter: document.lm2:2251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2251)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_20e4b5ec0be71f3b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:543 (cmp: cmp_object_as_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-543) · [LMX adapter: document.lm2:2251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2251)

- [`document\binary\cmp_object_as_double`](../../docs/core_catalog/bindings/document.lm2#L2161)

  **Call shape [`cmp_object_as_double`](../../docs/core_catalog/bindings/document.lm2#L2161):**

  ```lm2
  document\binary\cmp\cmp_object_as_double(input_obj input_d)
  ```

  **C implementation:** [cmp.c:3419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3419)

  Source: [cmp.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-542) · [LMX adapter: document.lm2:2154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2154)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_f663c09d77551222).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:542 (cmp: cmp_object_as_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-542) · [LMX adapter: document.lm2:2154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2154)

- [`document\binary\cmp_object_as_float`](../../docs/core_catalog/bindings/document.lm2#L2173)

  **Call shape [`cmp_object_as_float`](../../docs/core_catalog/bindings/document.lm2#L2173):**

  ```lm2
  document\binary\cmp\cmp_object_as_float(input_obj input_f)
  ```

  **C implementation:** [cmp.c:3410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3410)

  Source: [cmp.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-541) · [LMX adapter: document.lm2:2166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2166)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_6b360e7e2776082f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:541 (cmp: cmp_object_as_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-541) · [LMX adapter: document.lm2:2166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2166)

- [`document\binary\cmp_object_as_int`](../../docs/core_catalog/bindings/document.lm2#L2199)

  **Call shape [`cmp_object_as_int`](../../docs/core_catalog/bindings/document.lm2#L2199):**

  ```lm2
  document\binary\cmp\cmp_object_as_int(input_obj input_i)
  ```

  **C implementation:** [cmp.c:3269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3269)

  Source: [cmp.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-533) · [LMX adapter: document.lm2:2191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2191)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d80f076aa2057ba9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:533 (cmp: cmp_object_as_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-533) · [LMX adapter: document.lm2:2191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2191)

- [`document\binary\cmp_object_as_sinteger`](../../docs/core_catalog/bindings/document.lm2#L2219)

  **Call shape [`cmp_object_as_sinteger`](../../docs/core_catalog/bindings/document.lm2#L2219):**

  ```lm2
  document\binary\cmp\cmp_object_as_sinteger(input_obj input_d)
  ```

  **C implementation:** [cmp.c:3339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3339)

  Source: [cmp.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-535) · [LMX adapter: document.lm2:2204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2204)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_442eb744dfa1c7d2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:535 (cmp: cmp_object_as_sinteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-535) · [LMX adapter: document.lm2:2204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2204)

- [`document\binary\cmp_object_as_uint`](../../docs/core_catalog/bindings/document.lm2#L2284)

  **Call shape [`cmp_object_as_uint`](../../docs/core_catalog/bindings/document.lm2#L2284):**

  ```lm2
  document\binary\cmp\cmp_object_as_uint(input_obj input_i)
  ```

  **C implementation:** [cmp.c:3368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3368)

  Source: [cmp.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-538) · [LMX adapter: document.lm2:2276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2276)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_883053314cf11aa8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:538 (cmp: cmp_object_as_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-538) · [LMX adapter: document.lm2:2276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2276)

- [`document\binary\cmp_object_as_uinteger`](../../docs/core_catalog/bindings/document.lm2#L2326)

  **Call shape [`cmp_object_as_uinteger`](../../docs/core_catalog/bindings/document.lm2#L2326):**

  ```lm2
  document\binary\cmp\cmp_object_as_uinteger(input_obj input_u)
  ```

  **C implementation:** [cmp.c:3405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3405)

  Source: [cmp.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-540) · [LMX adapter: document.lm2:2318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2318)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_fdcd079d931ab1d3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:540 (cmp: cmp_object_as_uinteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-540) · [LMX adapter: document.lm2:2318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2318)

- [`document\binary\cmp_object_is_bool`](../../docs/core_catalog/bindings/document.lm2#L2433)

  **Call shape [`cmp_object_is_bool`](../../docs/core_catalog/bindings/document.lm2#L2433):**

  ```lm2
  document\binary\cmp\cmp_object_is_bool(input_obj)
  ```

  **C implementation:** [cmp.c:3155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3155)

  Source: [cmp.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-524) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_00fbcc382aa185d3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:524 (cmp: cmp_object_is_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-524) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

- [`document\binary\cmp_object_is_double`](../../docs/core_catalog/bindings/document.lm2#L2443)

  **Call shape [`cmp_object_is_double`](../../docs/core_catalog/bindings/document.lm2#L2443):**

  ```lm2
  document\binary\cmp\cmp_object_is_double(input_obj)
  ```

  **C implementation:** [cmp.c:3141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3141)

  Source: [cmp.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-522) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_56eefb40807336ef).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:522 (cmp: cmp_object_is_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-522) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

- [`document\binary\cmp_object_is_float`](../../docs/core_catalog/bindings/document.lm2#L2453)

  **Call shape [`cmp_object_is_float`](../../docs/core_catalog/bindings/document.lm2#L2453):**

  ```lm2
  document\binary\cmp\cmp_object_is_float(input_obj)
  ```

  **C implementation:** [cmp.c:3134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3134)

  Source: [cmp.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-521) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_92faedb4bd201a55).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:521 (cmp: cmp_object_is_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-521) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

- [`document\binary\cmp_object_is_int`](../../docs/core_catalog/bindings/document.lm2#L2458)

  **Call shape [`cmp_object_is_int`](../../docs/core_catalog/bindings/document.lm2#L2458):**

  ```lm2
  document\binary\cmp\cmp_object_is_int(input_obj)
  ```

  **C implementation:** [cmp.c:3054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3054)

  Source: [cmp.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-513) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_17b1de9630b7c7c5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:513 (cmp: cmp_object_is_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-513) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

- [`document\binary\cmp_object_is_sinteger`](../../docs/core_catalog/bindings/document.lm2#L2489)

  **Call shape [`cmp_object_is_sinteger`](../../docs/core_catalog/bindings/document.lm2#L2489):**

  ```lm2
  document\binary\cmp\cmp_object_is_sinteger(input_obj)
  ```

  **C implementation:** [cmp.c:3079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3079)

  Source: [cmp.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-515) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_41246de74ca34323).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:515 (cmp: cmp_object_is_sinteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-515) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

- [`document\binary\cmp_object_is_uint`](../../docs/core_catalog/bindings/document.lm2#L2504)

  **Call shape [`cmp_object_is_uint`](../../docs/core_catalog/bindings/document.lm2#L2504):**

  ```lm2
  document\binary\cmp\cmp_object_is_uint(input_obj)
  ```

  **C implementation:** [cmp.c:3105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3105)

  Source: [cmp.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-518) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_b0b69161659ae720).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:518 (cmp: cmp_object_is_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-518) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

- [`document\binary\cmp_object_is_uinteger`](../../docs/core_catalog/bindings/document.lm2#L2509)

  **Call shape [`cmp_object_is_uinteger`](../../docs/core_catalog/bindings/document.lm2#L2509):**

  ```lm2
  document\binary\cmp\cmp_object_is_uinteger(input_obj)
  ```

  **C implementation:** [cmp.c:3130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3130)

  Source: [cmp.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-520) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_a63029ee591e75fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:520 (cmp: cmp_object_is_uinteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-520) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

- [`document\binary\mpack_node_bool`](../../docs/core_catalog/bindings/document.lm2#L5975)

  Returns the bool value of the node. If this node is not of the correct type, false is returned and mpack_error_type is raised.

  **Call shape [`mpack_node_bool`](../../docs/core_catalog/bindings/document.lm2#L5975):**

  ```lm2
  document\binary\mpack\mpack_node_bool(input_node)
  ```

  **C implementation:** [mpack-node.c:1970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1970)

  Source: [mpack-node.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-733) · [LMX adapter: document.lm2:5968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5968) · [mpack-node.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-737) · [LMX adapter: document.lm2:5968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5968)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ce02b7a2c86b3c41).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:737 (mpack: mpack_node_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-737) · [LMX adapter: document.lm2:5968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5968)

- [`document\binary\mpack_node_double`](../../docs/core_catalog/bindings/document.lm2#L5833)

  Returns the double value of the node. The underlying value can be an integer, float or double; the value is converted to a double.

  **Call shape [`mpack_node_double`](../../docs/core_catalog/bindings/document.lm2#L5833):**

  ```lm2
  document\binary\mpack\mpack_node_double(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a float, double or integer.

  note: Reading a very large integer with this function can incur a
  loss of precision.

  </details>

  **C implementation:** [mpack-node.c:2173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2173)

  Source: [mpack-node.h:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-831) · [LMX adapter: document.lm2:5826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5826) · [mpack-node.h:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-840) · [LMX adapter: document.lm2:5826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5826)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6aac51c75d0f5278).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:840 (mpack: mpack_node_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-840) · [LMX adapter: document.lm2:5826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5826)

- [`document\binary\mpack_node_double_strict`](../../docs/core_catalog/bindings/document.lm2#L5840)

  Returns the double value of the node. The underlying value must be a float or double, not an integer. This ensures no loss of precision can occur.

  **Call shape [`mpack_node_double_strict`](../../docs/core_catalog/bindings/document.lm2#L5840):**

  ```lm2
  document\binary\mpack\mpack_node_double_strict(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a float or double.

  </details>

  **C implementation:** [mpack-node.c:2205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2205)

  Source: [mpack-node.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-854) · [LMX adapter: document.lm2:5826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5826) · [mpack-node.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-860) · [LMX adapter: document.lm2:5826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5826)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6bb53feff265e377).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:860 (mpack: mpack_node_double_strict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-860) · [LMX adapter: document.lm2:5826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5826)

- [`document\binary\mpack_node_float`](../../docs/core_catalog/bindings/document.lm2#L5851)

  Returns the float value of the node. The underlying value can be an integer, float or double; the value is converted to a float.

  **Call shape [`mpack_node_float`](../../docs/core_catalog/bindings/document.lm2#L5851):**

  ```lm2
  document\binary\mpack\mpack_node_float(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a float, double or integer.

  note: Reading a double or a large integer with this function can incur a
  loss of precision.

  </details>

  **C implementation:** [mpack-node.c:2148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2148)

  Source: [mpack-node.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-818) · [LMX adapter: document.lm2:5844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5844) · [mpack-node.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-827) · [LMX adapter: document.lm2:5844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5844)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_af0b15b7790bbe91).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:827 (mpack: mpack_node_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-827) · [LMX adapter: document.lm2:5844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5844)

- [`document\binary\mpack_node_float_strict`](../../docs/core_catalog/bindings/document.lm2#L5858)

  Returns the float value of the node. The underlying value must be a float, not a double or an integer. This ensures no loss of precision can occur.

  **Call shape [`mpack_node_float_strict`](../../docs/core_catalog/bindings/document.lm2#L5858):**

  ```lm2
  document\binary\mpack\mpack_node_float_strict(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a float.

  </details>

  **C implementation:** [mpack-node.c:2192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2192)

  Source: [mpack-node.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-844) · [LMX adapter: document.lm2:5844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5844) · [mpack-node.h:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-850) · [LMX adapter: document.lm2:5844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5844)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4b04ad0b331df716).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:850 (mpack: mpack_node_float_strict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-850) · [LMX adapter: document.lm2:5844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5844)

- [`document\binary\mpack_node_i16`](../../docs/core_catalog/bindings/document.lm2#L5879)

  Returns the 16-bit signed value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

  **Call shape [`mpack_node_i16`](../../docs/core_catalog/bindings/document.lm2#L5879):**

  ```lm2
  document\binary\mpack\mpack_node_i16(input_node)
  ```

  **C implementation:** [mpack-node.c:2039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2039)

  Source: [mpack-node.h:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-769) · [LMX adapter: document.lm2:5872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5872) · [mpack-node.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-773) · [LMX adapter: document.lm2:5872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5872)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a7ed9dadfaab1940).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:773 (mpack: mpack_node_i16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-773) · [LMX adapter: document.lm2:5872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5872)

- [`document\binary\mpack_node_i32`](../../docs/core_catalog/bindings/document.lm2#L5890)

  Returns the 32-bit signed value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

  **Call shape [`mpack_node_i32`](../../docs/core_catalog/bindings/document.lm2#L5890):**

  ```lm2
  document\binary\mpack\mpack_node_i32(input_node)
  ```

  **C implementation:** [mpack-node.c:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2071)

  Source: [mpack-node.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-781) · [LMX adapter: document.lm2:5883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5883) · [mpack-node.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-785) · [LMX adapter: document.lm2:5883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5883)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7630c3d72d5f80c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:785 (mpack: mpack_node_i32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-785) · [LMX adapter: document.lm2:5883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5883)

- [`document\binary\mpack_node_i64`](../../docs/core_catalog/bindings/document.lm2#L5901)

  Returns the 64-bit signed value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

  **Call shape [`mpack_node_i64`](../../docs/core_catalog/bindings/document.lm2#L5901):**

  ```lm2
  document\binary\mpack\mpack_node_i64(input_node)
  ```

  **C implementation:** [mpack-node.c:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2102)

  Source: [mpack-node.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-793) · [LMX adapter: document.lm2:5894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5894) · [mpack-node.h:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-797) · [LMX adapter: document.lm2:5894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5894)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_12a442d19496eb1d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:797 (mpack: mpack_node_i64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-797) · [LMX adapter: document.lm2:5894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5894)

- [`document\binary\mpack_node_i8`](../../docs/core_catalog/bindings/document.lm2#L5924)

  Returns the 8-bit signed value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

  **Call shape [`mpack_node_i8`](../../docs/core_catalog/bindings/document.lm2#L5924):**

  ```lm2
  document\binary\mpack\mpack_node_i8(input_node)
  ```

  **C implementation:** [mpack-node.c:2007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2007)

  Source: [mpack-node.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-757) · [LMX adapter: document.lm2:5911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5911) · [mpack-node.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-761) · [LMX adapter: document.lm2:5911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5911)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ae4c26f8b0f7656c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:761 (mpack: mpack_node_i8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-761) · [LMX adapter: document.lm2:5911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5911)

- [`document\binary\mpack_node_int`](../../docs/core_catalog/bindings/document.lm2#L5868)

  Returns the int value of the node.

  **Call shape [`mpack_node_int`](../../docs/core_catalog/bindings/document.lm2#L5868):**

  ```lm2
  document\binary\mpack\mpack_node_int(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns zero if an error occurs.

  mpack_error_type If the node is not an integer type or does not fit in the range of an int

  </details>

  **C implementation:** [mpack-node.c:2132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2132)

  Source: [mpack-node.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-808) · [LMX adapter: document.lm2:5862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5862) · [mpack-node.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-815) · [LMX adapter: document.lm2:5862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5862)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cd7a806da6e72490).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:815 (mpack: mpack_node_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-815) · [LMX adapter: document.lm2:5862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5862)

- [`document\binary\mpack_node_map_contains_int`](../../docs/core_catalog/bindings/document.lm2#L3265)

  Returns true if the given node map contains exactly one entry with the given integer key.

  **Call shape [`mpack_node_map_contains_int`](../../docs/core_catalog/bindings/document.lm2#L3265):**

  ```lm2
  document\binary\mpack\mpack_node_map_contains_int(input_node input_num)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The key must be unique. An error is flagged if the node has multiple
  entries with the given key.

  mpack_error_type If the node is not a map
  mpack_error_data If the node contains more than one entry with the given key

  </details>

  **C implementation:** [mpack-node.c:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1884)

  Source: [mpack-node.h:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1408) · [LMX adapter: document.lm2:3257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3257) · [mpack-node.h:1418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1418) · [LMX adapter: document.lm2:3257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3257)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_49d24221fa5ea29c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1418 (mpack: mpack_node_map_contains_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1418) · [LMX adapter: document.lm2:3257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3257)

- [`document\binary\mpack_node_map_contains_uint`](../../docs/core_catalog/bindings/document.lm2#L3472)

  Returns true if the given node map contains exactly one entry with the given unsigned integer key.

  **Call shape [`mpack_node_map_contains_uint`](../../docs/core_catalog/bindings/document.lm2#L3472):**

  ```lm2
  document\binary\mpack\mpack_node_map_contains_uint(input_node input_num)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The key must be unique. An error is flagged if the node has multiple
  entries with the given key.

  mpack_error_type If the node is not a map
  mpack_error_data If the node contains more than one entry with the given key

  </details>

  **C implementation:** [mpack-node.c:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1888)

  Source: [mpack-node.h:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1420) · [LMX adapter: document.lm2:3464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3464) · [mpack-node.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1430) · [LMX adapter: document.lm2:3464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3464)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cc8771a224cf82b3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1430 (mpack: mpack_node_map_contains_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1430) · [LMX adapter: document.lm2:3464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3464)

- [`document\binary\mpack_node_map_int`](../../docs/core_catalog/bindings/document.lm2#L3243)

  Returns the value node in the given map for the given integer key.

  **Result:** The value node for the given key, or a nil node in case of error

  **Call shape [`mpack_node_map_int`](../../docs/core_catalog/bindings/document.lm2#L3243):**

  ```lm2
  document\binary\mpack\mpack_node_map_int(input_node input_num)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The key must exist within the map. Use mpack_node_map_int_optional() to
  check for optional keys.

  The key must be unique. An error is flagged if the node has multiple
  entries with the given key.

  mpack_error_type If the node is not a map
  mpack_error_data If the node does not contain exactly one entry with the given key

  </details>

  **C implementation:** [mpack-node.c:1850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1850)

  Source: [mpack-node.h:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1275) · [LMX adapter: document.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3234) · [mpack-node.h:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1289) · [LMX adapter: document.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3234)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_267a029e11ae0277).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1289 (mpack: mpack_node_map_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1289) · [LMX adapter: document.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3234)

- [`document\binary\mpack_node_map_int_optional`](../../docs/core_catalog/bindings/document.lm2#L3253)

  Returns the value node in the given map for the given integer key, or a missing node if the map does not contain the given key.

  **Result:** The value node for the given key, or a missing node if the key does
  not exist, or a nil node in case of error

  **Call shape [`mpack_node_map_int_optional`](../../docs/core_catalog/bindings/document.lm2#L3253):**

  ```lm2
  document\binary\mpack\mpack_node_map_int_optional(input_node input_num)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The key must be unique. An error is flagged if the node has multiple
  entries with the given key.

  mpack_error_type If the node is not a map
  mpack_error_data If the node contains more than one entry with the given key

  see: mpack_node_is_missing()

  </details>

  **C implementation:** [mpack-node.c:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1854)

  Source: [mpack-node.h:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1291) · [LMX adapter: document.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3234) · [mpack-node.h:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1306) · [LMX adapter: document.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3234)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_14c75f56627f68b5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1306 (mpack: mpack_node_map_int_optional)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1306) · [LMX adapter: document.lm2:3234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3234)

- [`document\binary\mpack_node_map_uint`](../../docs/core_catalog/bindings/document.lm2#L3450)

  Returns the value node in the given map for the given unsigned integer key.

  **Result:** The value node for the given key, or a nil node in case of error

  **Call shape [`mpack_node_map_uint`](../../docs/core_catalog/bindings/document.lm2#L3450):**

  ```lm2
  document\binary\mpack\mpack_node_map_uint(input_node input_num)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The key must exist within the map. Use mpack_node_map_uint_optional() to
  check for optional keys.

  The key must be unique. An error is flagged if the node has multiple
  entries with the given key.

  mpack_error_type If the node is not a map
  mpack_error_data If the node does not contain exactly one entry with the given key

  </details>

  **C implementation:** [mpack-node.c:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1858)

  Source: [mpack-node.h:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1308) · [LMX adapter: document.lm2:3441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3441) · [mpack-node.h:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1322) · [LMX adapter: document.lm2:3441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3441)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_29dfc06e65708c01).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1322 (mpack: mpack_node_map_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1322) · [LMX adapter: document.lm2:3441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3441)

- [`document\binary\mpack_node_map_uint_optional`](../../docs/core_catalog/bindings/document.lm2#L3460)

  Returns the value node in the given map for the given unsigned integer key, or a missing node if the map does not contain the given key.

  **Result:** The value node for the given key, or a missing node if the key does
  not exist, or a nil node in case of error

  **Call shape [`mpack_node_map_uint_optional`](../../docs/core_catalog/bindings/document.lm2#L3460):**

  ```lm2
  document\binary\mpack\mpack_node_map_uint_optional(input_node input_num)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The key must be unique. An error is flagged if the node has multiple
  entries with the given key.

  mpack_error_type If the node is not a map
  mpack_error_data If the node contains more than one entry with the given key

  see: mpack_node_is_missing()

  </details>

  **C implementation:** [mpack-node.c:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1862)

  Source: [mpack-node.h:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1324) · [LMX adapter: document.lm2:3441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3441) · [mpack-node.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1339) · [LMX adapter: document.lm2:3441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3441)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_52ed19c92f1e2d73).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1339 (mpack: mpack_node_map_uint_optional)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1339) · [LMX adapter: document.lm2:3441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3441)

- [`document\binary\mpack_node_print`](../../docs/core_catalog/bindings/document.lm2#L6137)

  Deprecated.

  **Call shape [`mpack_node_print`](../../docs/core_catalog/bindings/document.lm2#L6137):**

  ```lm2
  document\binary\mpack\mpack_node_print(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to mpack_node_print_to_stdout().

  </details>

  **Implementation in header:** [mpack-node.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-680) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102)

  Source: [mpack-node.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-675) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102) · [mpack-node.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-680) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e76dfc26f5fe8800).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:680 (mpack: mpack_node_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-680) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102)

- [`document\binary\mpack_node_print_to_buffer`](../../docs/core_catalog/bindings/document.lm2#L3319)

  Converts a node to a pseudo-JSON string for debugging purposes, placing the result in the given buffer with a null-terminator.

  **Call shape [`mpack_node_print_to_buffer`](../../docs/core_catalog/bindings/document.lm2#L3319):**

  ```lm2
  document\binary\mpack\mpack_node_print_to_buffer(input_node input_buffer input_buffer_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the buffer does not have enough space, the result will be truncated (but
  it is guaranteed to be null-terminated.)

  This is only available in debug mode, and only if stdio is available (since
  it uses snprintf().) It's strictly for debugging purposes.

  </details>

  **C implementation:** [mpack-node.c:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1370)

  Source: [mpack-node.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-632) · [LMX adapter: document.lm2:3309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3309) · [mpack-node.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-642) · [LMX adapter: document.lm2:3309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3309)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2851b6ad43af7e3c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:642 (mpack: mpack_node_print_to_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-642) · [LMX adapter: document.lm2:3309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3309)

- [`document\binary\mpack_node_print_to_callback`](../../docs/core_catalog/bindings/document.lm2#L3292)

  Converts a node to pseudo-JSON for debugging purposes, calling the given callback as many times as is necessary to output the character data.

  **Call shape [`mpack_node_print_to_callback`](../../docs/core_catalog/bindings/document.lm2#L3292):**

  ```lm2
  document\binary\mpack\mpack_node_print_to_callback(input_node input_callback input_context)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  No null-terminator or trailing newline will be written.

  This is only available in debug mode, and only if stdio is available (since
  it uses snprintf().) It's strictly for debugging purposes.

  </details>

  **C implementation:** [mpack-node.c:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1389)

  Source: [mpack-node.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-644) · [LMX adapter: document.lm2:3282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3282) · [mpack-node.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-653) · [LMX adapter: document.lm2:3282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3282)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_3ba239ecef69a9a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:653 (mpack: mpack_node_print_to_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-653) · [LMX adapter: document.lm2:3282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3282)

- [`document\binary\mpack_node_print_to_file`](../../docs/core_catalog/bindings/document.lm2#L3304)

  Converts a node to pseudo-JSON for debugging purposes and pretty-prints it to the given file.

  **Call shape [`mpack_node_print_to_file`](../../docs/core_catalog/bindings/document.lm2#L3304):**

  ```lm2
  document\binary\mpack\mpack_node_print_to_file(input_node input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is only available in debug mode, and only if stdio is available (since
  it uses snprintf().) It's strictly for debugging purposes.

  </details>

  **C implementation:** [mpack-node.c:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1401)

  Source: [mpack-node.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-655) · [LMX adapter: document.lm2:3297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3297) · [mpack-node.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-662) · [LMX adapter: document.lm2:3297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3297)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2acf1e6dcb89e3d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:662 (mpack: mpack_node_print_to_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-662) · [LMX adapter: document.lm2:3297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3297)

- [`document\binary\mpack_node_print_to_stdout`](../../docs/core_catalog/bindings/document.lm2#L6143)

  Converts a node to pseudo-JSON for debugging purposes and pretty-prints it to stdout.

  **Call shape [`mpack_node_print_to_stdout`](../../docs/core_catalog/bindings/document.lm2#L6143):**

  ```lm2
  document\binary\mpack\mpack_node_print_to_stdout(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is only available in debug mode, and only if stdio is available (since
  it uses snprintf().) It's strictly for debugging purposes.

  </details>

  **Implementation in header:** [mpack-node.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-671) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102)

  Source: [mpack-node.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-664) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102) · [mpack-node.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-671) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_70c1eb797761d023).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:671 (mpack: mpack_node_print_to_stdout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-671) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102)

- [`document\binary\mpack_node_raw_double`](../../docs/core_catalog/bindings/document.lm2#L6080)

  Returns the double value of the node as a raw uint64_t. The underlying value must be a double, not a float or an integer.

  **Call shape [`mpack_node_raw_double`](../../docs/core_catalog/bindings/document.lm2#L6080):**

  ```lm2
  document\binary\mpack\mpack_node_raw_double(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a float or double.

  </details>

  **C implementation:** [mpack-node.c:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2233)

  Source: [mpack-node.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-874) · [LMX adapter: document.lm2:6073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6073) · [mpack-node.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-880) · [LMX adapter: document.lm2:6073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6073)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a819f082658d0cf9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:880 (mpack: mpack_node_raw_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-880) · [LMX adapter: document.lm2:6073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6073)

- [`document\binary\mpack_node_raw_float`](../../docs/core_catalog/bindings/document.lm2#L6055)

  Returns the float value of the node as a raw uint32_t. The underlying value must be a float, not a double or an integer.

  **Call shape [`mpack_node_raw_float`](../../docs/core_catalog/bindings/document.lm2#L6055):**

  ```lm2
  document\binary\mpack\mpack_node_raw_float(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a float.

  </details>

  **C implementation:** [mpack-node.c:2220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2220)

  Source: [mpack-node.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-864) · [LMX adapter: document.lm2:6042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6042) · [mpack-node.h:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-870) · [LMX adapter: document.lm2:6042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6042)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_20cdfb6b3cc0bdbd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:870 (mpack: mpack_node_raw_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-870) · [LMX adapter: document.lm2:6042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6042)

- [`document\binary\mpack_node_u16`](../../docs/core_catalog/bindings/document.lm2#L6038)

  Returns the 16-bit unsigned value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

  **Call shape [`mpack_node_u16`](../../docs/core_catalog/bindings/document.lm2#L6038):**

  ```lm2
  document\binary\mpack\mpack_node_u16(input_node)
  ```

  **C implementation:** [mpack-node.c:2023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2023)

  Source: [mpack-node.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-763) · [LMX adapter: document.lm2:6031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6031) · [mpack-node.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-767) · [LMX adapter: document.lm2:6031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6031)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_73c41ffaea13c991).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:767 (mpack: mpack_node_u16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-767) · [LMX adapter: document.lm2:6031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6031)

- [`document\binary\mpack_node_u32`](../../docs/core_catalog/bindings/document.lm2#L6069)

  Returns the 32-bit unsigned value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

  **Call shape [`mpack_node_u32`](../../docs/core_catalog/bindings/document.lm2#L6069):**

  ```lm2
  document\binary\mpack\mpack_node_u32(input_node)
  ```

  **C implementation:** [mpack-node.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2055)

  Source: [mpack-node.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-775) · [LMX adapter: document.lm2:6042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6042) · [mpack-node.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-779) · [LMX adapter: document.lm2:6042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6042)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_73cc9837de91176b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:779 (mpack: mpack_node_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-779) · [LMX adapter: document.lm2:6042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6042)

- [`document\binary\mpack_node_u64`](../../docs/core_catalog/bindings/document.lm2#L6087)

  Returns the 64-bit unsigned value of the node. If this node is not of a compatible type, `mpack_error_type` is raised, and zero is returned.

  **Call shape [`mpack_node_u64`](../../docs/core_catalog/bindings/document.lm2#L6087):**

  ```lm2
  document\binary\mpack\mpack_node_u64(input_node)
  ```

  **C implementation:** [mpack-node.c:2087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2087)

  Source: [mpack-node.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-787) · [LMX adapter: document.lm2:6073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6073) · [mpack-node.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-791) · [LMX adapter: document.lm2:6073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6073)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fa11fb96ebcf9c2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:791 (mpack: mpack_node_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-791) · [LMX adapter: document.lm2:6073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6073)

- [`document\binary\mpack_node_u8`](../../docs/core_catalog/bindings/document.lm2#L6098)

  Returns the 8-bit unsigned value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

  **Call shape [`mpack_node_u8`](../../docs/core_catalog/bindings/document.lm2#L6098):**

  ```lm2
  document\binary\mpack\mpack_node_u8(input_node)
  ```

  **C implementation:** [mpack-node.c:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1991)

  Source: [mpack-node.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-751) · [LMX adapter: document.lm2:6091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6091) · [mpack-node.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-755) · [LMX adapter: document.lm2:6091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6091)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5e5a3dff5f1d9352).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:755 (mpack: mpack_node_u8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-755) · [LMX adapter: document.lm2:6091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6091)

- [`document\binary\mpack_node_uint`](../../docs/core_catalog/bindings/document.lm2#L6027)

  Returns the unsigned int value of the node.

  **Call shape [`mpack_node_uint`](../../docs/core_catalog/bindings/document.lm2#L6027):**

  ```lm2
  document\binary\mpack\mpack_node_uint(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns zero if an error occurs.

  mpack_error_type If the node is not an integer type or does not fit in the range of an unsigned int

  </details>

  **C implementation:** [mpack-node.c:2117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2117)

  Source: [mpack-node.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-799) · [LMX adapter: document.lm2:6021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6021) · [mpack-node.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-806) · [LMX adapter: document.lm2:6021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6021)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9b568e7f7aa5d815).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:806 (mpack: mpack_node_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-806) · [LMX adapter: document.lm2:6021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6021)

- [`document\binary\mpack_shorten_raw_double_to_float`](../../docs/core_catalog/bindings/document.lm2#L7191)

  Performs a manual shortening conversion on the raw 64-bit representation of a double. This is useful for parsing doubles on platforms that only support floats (such as AVR.)

  **Call shape [`mpack_shorten_raw_double_to_float`](../../docs/core_catalog/bindings/document.lm2#L7191):**

  ```lm2
  document\binary\mpack\mpack_shorten_raw_double_to_float(input_d)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The significand is truncated rather than rounded and subnormal numbers are
  set to 0 so this may not be quite as accurate as a real double-to-float
  conversion.

  </details>

  **Implementation in header:** [mpack-common.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1007) · [LMX adapter: document.lm2:7184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7184)

  Source: [mpack-common.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-998) · [LMX adapter: document.lm2:7184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7184) · [mpack-common.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1007) · [LMX adapter: document.lm2:7184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7184)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_847b2dbd2ac695ee).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1007 (mpack: mpack_shorten_raw_double_to_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1007) · [LMX adapter: document.lm2:7184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7184)

- [`document\binary\mpack_tag_bool`](../../docs/core_catalog/bindings/document.lm2#L6435)

  **Call shape [`mpack_tag_bool`](../../docs/core_catalog/bindings/document.lm2#L6435):**

  ```lm2
  document\binary\mpack\mpack_tag_bool(input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to mpack_tag_make_bool().

  </details>

  **Implementation in header:** [mpack-common.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-767) · [LMX adapter: document.lm2:6430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6430)

  Source: [mpack-common.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-766) · [LMX adapter: document.lm2:6430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6430) · [mpack-common.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-767) · [LMX adapter: document.lm2:6430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6430)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_caf86b5385a99251).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:767 (mpack: mpack_tag_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-767) · [LMX adapter: document.lm2:6430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6430)

- [`document\binary\mpack_tag_bool_value`](../../docs/core_catalog/bindings/document.lm2#L6838)

  Gets the boolean value of a bool-type tag. The tag must be of type @ref mpack_type_bool.

  **Call shape [`mpack_tag_bool_value`](../../docs/core_catalog/bindings/document.lm2#L6838):**

  ```lm2
  document\binary\mpack\mpack_tag_bool_value(input_tag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This asserts that the type in the tag is `mpack_type_bool`. (No check is
  performed if MPACK_DEBUG is not set.)

  </details>

  **Implementation in header:** [mpack-common.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-443) · [LMX adapter: document.lm2:6832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6832)

  Source: [mpack-common.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-436) · [LMX adapter: document.lm2:6832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6832) · [mpack-common.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-443) · [LMX adapter: document.lm2:6832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6832)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5d1fbdd6b9a35e90).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:443 (mpack: mpack_tag_bool_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-443) · [LMX adapter: document.lm2:6832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6832)

- [`document\binary\mpack_tag_double`](../../docs/core_catalog/bindings/document.lm2#L2938)

  **Call shape [`mpack_tag_double`](../../docs/core_catalog/bindings/document.lm2#L2938):**

  ```lm2
  document\binary\mpack\mpack_tag_double(input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to mpack_tag_make_double().

  </details>

  **Implementation in header:** [mpack-common.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-800) · [LMX adapter: document.lm2:2933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2933)

  Source: [mpack-common.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-799) · [LMX adapter: document.lm2:2933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2933) · [mpack-common.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-800) · [LMX adapter: document.lm2:2933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2933)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_62a311f8283fbbd0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:800 (mpack: mpack_tag_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-800) · [LMX adapter: document.lm2:2933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2933)

- [`document\binary\mpack_tag_float`](../../docs/core_catalog/bindings/document.lm2#L2948)

  **Call shape [`mpack_tag_float`](../../docs/core_catalog/bindings/document.lm2#L2948):**

  ```lm2
  document\binary\mpack\mpack_tag_float(input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to mpack_tag_make_float().

  </details>

  **Implementation in header:** [mpack-common.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-793) · [LMX adapter: document.lm2:2943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2943)

  Source: [mpack-common.h:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-792) · [LMX adapter: document.lm2:2943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2943) · [mpack-common.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-793) · [LMX adapter: document.lm2:2943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2943)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f2a08b00038e367b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:793 (mpack: mpack_tag_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-793) · [LMX adapter: document.lm2:2943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2943)

- [`document\binary\mpack_tag_int`](../../docs/core_catalog/bindings/document.lm2#L2987)

  **Call shape [`mpack_tag_int`](../../docs/core_catalog/bindings/document.lm2#L2987):**

  ```lm2
  document\binary\mpack\mpack_tag_int(input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to mpack_tag_make_int().

  </details>

  **Implementation in header:** [mpack-common.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-782) · [LMX adapter: document.lm2:2982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2982)

  Source: [mpack-common.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-781) · [LMX adapter: document.lm2:2982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2982) · [mpack-common.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-782) · [LMX adapter: document.lm2:2982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2982)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4e55c5905d5c51a7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:782 (mpack: mpack_tag_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-782) · [LMX adapter: document.lm2:2982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2982)

- [`document\binary\mpack_tag_int_value`](../../docs/core_catalog/bindings/document.lm2#L6808)

  Gets the signed integer value of an int-type tag.

  **Call shape [`mpack_tag_int_value`](../../docs/core_catalog/bindings/document.lm2#L6808):**

  ```lm2
  document\binary\mpack\mpack_tag_int_value(input_tag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This asserts that the type in the tag is `mpack_type_int`. (No check is
  performed if MPACK_DEBUG is not set.)

  warning: This does not convert between signed and unsigned tags! A positive
  integer may be stored in a tag as either `mpack_type_int` or @ref
  mpack_type_uint. You must check the type first; this can only be used if the
  type is `mpack_type_int`.

  see: mpack_type_int

  </details>

  **Implementation in header:** [mpack-common.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-461) · [LMX adapter: document.lm2:6802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6802)

  Source: [mpack-common.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-448) · [LMX adapter: document.lm2:6802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6802) · [mpack-common.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-461) · [LMX adapter: document.lm2:6802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6802)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_3ba1f55bc3aebff7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:461 (mpack: mpack_tag_int_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-461) · [LMX adapter: document.lm2:6802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6802)

- [`document\binary\mpack_tag_make_bool`](../../docs/core_catalog/bindings/document.lm2#L6441)

  Generates a bool tag.

  **Call shape [`mpack_tag_make_bool`](../../docs/core_catalog/bindings/document.lm2#L6441):**

  ```lm2
  document\binary\mpack\mpack_tag_make_bool(input_value)
  ```

  **Implementation in header:** [mpack-common.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-306) · [LMX adapter: document.lm2:6430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6430)

  Source: [mpack-common.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-305) · [LMX adapter: document.lm2:6430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6430) · [mpack-common.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-306) · [LMX adapter: document.lm2:6430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6430)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_dc4fb3e1a2c63181).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:306 (mpack: mpack_tag_make_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-306) · [LMX adapter: document.lm2:6430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6430)

- [`document\binary\mpack_tag_make_int`](../../docs/core_catalog/bindings/document.lm2#L2993)

  Generates a signed int tag.

  **Call shape [`mpack_tag_make_int`](../../docs/core_catalog/bindings/document.lm2#L2993):**

  ```lm2
  document\binary\mpack\mpack_tag_make_int(input_value)
  ```

  **Implementation in header:** [mpack-common.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-330) · [LMX adapter: document.lm2:2982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2982)

  Source: [mpack-common.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-329) · [LMX adapter: document.lm2:2982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2982) · [mpack-common.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-330) · [LMX adapter: document.lm2:2982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2982)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_debd1056f7a2c2dc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:330 (mpack: mpack_tag_make_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-330) · [LMX adapter: document.lm2:2982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2982)

- [`document\binary\mpack_tag_make_raw_double`](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0c7a5455d2d7880a)

  Generates a double tag from a raw uint64_t.

  **Call form `mpack_tag_make_raw_double`:** result: compound C declarator needs source resolution

  **Implementation in header:** [mpack-common.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-364) · [LMX description: archives_mpack.lmx:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-399)

  Source: [mpack-common.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-363) · [LMX description: archives_mpack.lmx:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-399) · [mpack-common.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-364) · [LMX description: archives_mpack.lmx:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-399)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0c7a5455d2d7880a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:364 (mpack: mpack_tag_make_raw_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-364) · [LMX description: archives_mpack.lmx:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-399)

- [`document\binary\mpack_tag_make_raw_float`](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d228c55915d190b9)

  Generates a float tag from a raw uint32_t.

  **Call form `mpack_tag_make_raw_float`:** result: compound C declarator needs source resolution

  **Implementation in header:** [mpack-common.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-350) · [LMX description: archives_mpack.lmx:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-400)

  Source: [mpack-common.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-349) · [LMX description: archives_mpack.lmx:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-400) · [mpack-common.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-350) · [LMX description: archives_mpack.lmx:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-400)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d228c55915d190b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:350 (mpack: mpack_tag_make_raw_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-350) · [LMX description: archives_mpack.lmx:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-400)

- [`document\binary\mpack_tag_make_uint`](../../docs/core_catalog/bindings/document.lm2#L7201)

  Generates an unsigned int tag.

  **Call shape [`mpack_tag_make_uint`](../../docs/core_catalog/bindings/document.lm2#L7201):**

  ```lm2
  document\binary\mpack\mpack_tag_make_uint(input_value)
  ```

  **Implementation in header:** [mpack-common.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-338) · [LMX adapter: document.lm2:7195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7195)

  Source: [mpack-common.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-337) · [LMX adapter: document.lm2:7195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7195) · [mpack-common.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-338) · [LMX adapter: document.lm2:7195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7195)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0ad0428cfda1f04f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:338 (mpack: mpack_tag_make_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-338) · [LMX adapter: document.lm2:7195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7195)

- [`document\binary\mpack_tag_raw_double_value`](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_69d5efcc0ccbab75)

  **Call form `mpack_tag_raw_double_value`:** result: parenthesized declarator has no target

  **Implementation in header:** [mpack-common.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-521) · [LMX description: archives_mpack.lmx:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-407)

  Source: [mpack-common.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-521) · [LMX description: archives_mpack.lmx:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-407)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_69d5efcc0ccbab75).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:521 (mpack: mpack_tag_raw_double_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-521) · [LMX description: archives_mpack.lmx:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-407)

- [`document\binary\mpack_tag_raw_float_value`](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_035698215d372cec)

  **Call form `mpack_tag_raw_float_value`:** result: parenthesized declarator has no target

  **Implementation in header:** [mpack-common.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-499) · [LMX description: archives_mpack.lmx:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-408)

  Source: [mpack-common.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-499) · [LMX description: archives_mpack.lmx:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-408)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_035698215d372cec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:499 (mpack: mpack_tag_raw_float_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-499) · [LMX description: archives_mpack.lmx:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-408)

- [`document\binary\mpack_tag_uint`](../../docs/core_catalog/bindings/document.lm2#L7206)

  **Call shape [`mpack_tag_uint`](../../docs/core_catalog/bindings/document.lm2#L7206):**

  ```lm2
  document\binary\mpack\mpack_tag_uint(input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to mpack_tag_make_uint().

  </details>

  **Implementation in header:** [mpack-common.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-787) · [LMX adapter: document.lm2:7195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7195)

  Source: [mpack-common.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-786) · [LMX adapter: document.lm2:7195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7195) · [mpack-common.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-787) · [LMX adapter: document.lm2:7195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7195)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0e5fb588f15ceb00).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:787 (mpack: mpack_tag_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-787) · [LMX adapter: document.lm2:7195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7195)

- [`document\binary\mpack_tag_uint_value`](../../docs/core_catalog/bindings/document.lm2#L6888)

  Gets the unsigned integer value of a uint-type tag.

  **Call shape [`mpack_tag_uint_value`](../../docs/core_catalog/bindings/document.lm2#L6888):**

  ```lm2
  document\binary\mpack\mpack_tag_uint_value(input_tag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This asserts that the type in the tag is `mpack_type_uint`. (No check is
  performed if MPACK_DEBUG is not set.)

  warning: This does not convert between signed and unsigned tags! A positive
  integer may be stored in a tag as either `mpack_type_int` or @ref
  mpack_type_uint. You must check the type first; this can only be used if the
  type is `mpack_type_uint`.

  see: mpack_type_uint

  </details>

  **Implementation in header:** [mpack-common.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-479) · [LMX adapter: document.lm2:6882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6882)

  Source: [mpack-common.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-466) · [LMX adapter: document.lm2:6882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6882) · [mpack-common.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-479) · [LMX adapter: document.lm2:6882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6882)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7f439a9d3cd40603).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:479 (mpack: mpack_tag_uint_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-479) · [LMX adapter: document.lm2:6882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6882)

### Arrays, maps and node traversal

| Arguments | Meaning and use |
| --- | --- |
| `it` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `node`, `it`, `obj`, `value`, `tag`, `map`, `element`, `child` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `count`, `size`, `buffer`, `index`, `maxsize`, `length`, `bufsize`, `out` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |

- [`document\binary\cbor_value_advance`](../../docs/core_catalog/bindings/document.lm2#L16368)

  Advances the CBOR value `it` by one element, skipping over containers. Unlike cbor_value_advance_fixed(), this function can be called on a CBOR value of any type. However, if the type is a container (map or array) or a string with a chunked payload, this function will not run in constant time and will recurse into itself (it will run on O(n) time for the number of elements or chunks and will use O(n) memory for the number of nested containers).

  **Call shape [`cbor_value_advance`](../../docs/core_catalog/bindings/document.lm2#L16368):**

  ```lm2
  document\binary\tinycbor\cbor_value_advance(input_it)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The number of recursions can be limited at compile time to avoid stack
  exhaustion in constrained systems.

  sa: cbor_value_at_end(), cbor_value_advance_fixed(), cbor_value_enter_container(), cbor_value_leave_container()

  </details>

  **C implementation:** [cborparser.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-506)

  Source: [cborparser.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-492) · [cbor.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-366) · [LMX adapter: document.lm2:16359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16359)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2937b388cc5104b3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:366 (tinycbor: cbor_value_advance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-366) · [LMX adapter: document.lm2:16359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16359)

- [`document\binary\cbor_value_advance_fixed`](../../docs/core_catalog/bindings/document.lm2#L16375)

  Advances the CBOR value `it` by one fixed-size position. Fixed-size types are: integers, tags, simple types (including boolean, null and undefined values) and floating point types.

  **Call shape [`cbor_value_advance_fixed`](../../docs/core_catalog/bindings/document.lm2#L16375):**

  ```lm2
  document\binary\tinycbor\cbor_value_advance_fixed(input_it)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the type is not of fixed size, this function has undefined behavior. Code
  must be sure that the current type is one of the fixed-size types before
  calling this function. This function is provided because it can guarantee
  that it runs in constant time (O(1)).

  If the caller is not able to determine whether the type is fixed or not, code
  can use the cbor_value_advance() function instead.

  sa: cbor_value_at_end(), cbor_value_advance(), cbor_value_enter_container(), cbor_value_leave_container()

  </details>

  **C implementation:** [cborparser.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-454)

  Source: [cborparser.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-439) · [cbor.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-365) · [LMX adapter: document.lm2:16359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16359)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_784ecb09187f3ec5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:365 (tinycbor: cbor_value_advance_fixed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-365) · [LMX adapter: document.lm2:16359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16359)

- [`document\binary\cbor_value_enter_container`](../../docs/core_catalog/bindings/document.lm2#L16078)

  Creates a CborValue iterator pointing to the first element of the container represented by `it` and saves it in `recursed.` The `it` container object needs to be kept and passed again to cbor_value_leave_container() in order to continue iterating past this container.

  **Call shape [`cbor_value_enter_container`](../../docs/core_catalog/bindings/document.lm2#L16078):**

  ```lm2
  document\binary\tinycbor\cbor_value_enter_container(input_it input_recursed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `it` CborValue iterator must point to a container.

  sa: cbor_value_is_container(), cbor_value_leave_container(), cbor_value_advance()

  </details>

  **C implementation:** [cborparser.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-569)

  Source: [cborparser.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-559) · [cbor.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-369) · [LMX adapter: document.lm2:16068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16068)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2c632f573490ee80).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:369 (tinycbor: cbor_value_enter_container)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-369) · [LMX adapter: document.lm2:16068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16068)

- [`document\binary\cbor_value_is_array`](../../docs/core_catalog/bindings/document.lm2#L16467)

  Maps and arrays

  **Call shape [`cbor_value_is_array`](../../docs/core_catalog/bindings/document.lm2#L16467):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_array(input_value)
  ```

  **Implementation in header:** [cbor.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-565) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  Source: [cbor.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-564) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461) · [cbor.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-565) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_8f3aa4c4a6a23c81).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:565 (tinycbor: cbor_value_is_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-565) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

- [`document\binary\cbor_value_is_container`](../../docs/core_catalog/bindings/document.lm2#L16448)

  **Call shape [`cbor_value_is_container`](../../docs/core_catalog/bindings/document.lm2#L16448):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_container(input_it)
  ```

  **Implementation in header:** [cbor.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-367) · [LMX adapter: document.lm2:16438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16438)

  Source: [cbor.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-367) · [LMX adapter: document.lm2:16438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16438)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_3aa2c0b16a842617).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:367 (tinycbor: cbor_value_is_container)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-367) · [LMX adapter: document.lm2:16438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16438)

- [`document\binary\cbor_value_is_map`](../../docs/core_catalog/bindings/document.lm2#L16511)

  **Call shape [`cbor_value_is_map`](../../docs/core_catalog/bindings/document.lm2#L16511):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_map(input_value)
  ```

  **Implementation in header:** [cbor.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-567) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  Source: [cbor.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-567) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_abfe3251c653b054).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:567 (tinycbor: cbor_value_is_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-567) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

- [`document\binary\cbor_value_leave_container`](../../docs/core_catalog/bindings/document.lm2#L15920)

  Updates `it` to point to the next element after the container. The \a recursed object needs to point to the element obtained either by advancing the last element of the container (via cbor_value_advance(), cbor_value_advance_fixed(), a nested cbor_value_leave_container(), or the \c next pointer from cbor_value_copy_string() or cbor_value_dup_string()).

  **Call shape [`cbor_value_leave_container`](../../docs/core_catalog/bindings/document.lm2#L15920):**

  ```lm2
  document\binary\tinycbor\cbor_value_leave_container(input_it input_recursed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `it` and `recursed` parameters must be the exact same as passed to
  cbor_value_enter_container().

  sa: cbor_value_enter_container(), cbor_value_at_end()

  </details>

  **C implementation:** [cborparser.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-618)

  Source: [cborparser.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-606) · [cbor.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-370) · [LMX adapter: document.lm2:15909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15909)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_76f4677539275bad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:370 (tinycbor: cbor_value_leave_container)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-370) · [LMX adapter: document.lm2:15909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15909)

- [`document\binary\cbor_value_map_find_value`](../../docs/core_catalog/bindings/document.lm2#L16006)

  Attempts to find the value in map `map` that corresponds to the text string entry `string.` If the iterator `value` does not point to a CBOR map, the behaviour is undefined, so checking with `cbor_value_get_type` or \ref cbor_value_is_map is recommended.

  **Call shape [`cbor_value_map_find_value`](../../docs/core_catalog/bindings/document.lm2#L16006):**

  ```lm2
  document\binary\tinycbor\cbor_value_map_find_value(input_map input_string input_element)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the item is found, it is stored in `element.` If no item is found
  matching the key, then `element` will contain an element of type \ref
  CborInvalidType. Matching is performed using
  cbor_value_text_string_equals(), so tagged strings will also match.

  This function has a time complexity of O(n) where n is the number of
  elements in the map to be searched. In addition, this function is has O(n)
  memory requirement based on the number of nested containers (maps or arrays)
  found as elements of this map.

  sa: cbor_value_is_valid(), cbor_value_text_string_equals(), cbor_value_advance()

  </details>

  **C implementation:** [cborparser.c:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-1402)

  Source: [cborparser.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-1384) · [cbor.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-596) · [LMX adapter: document.lm2:15994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15994)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_1d91494299aeb24a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:596 (tinycbor: cbor_value_map_find_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-596) · [LMX adapter: document.lm2:15994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15994)

- [`document\binary\cbor_value_to_pretty_advance`](../../docs/core_catalog/bindings/document.lm2#L15934)

  Converts the current CBOR type pointed to by `value` to its textual representation and writes it to the `out` stream. If an error occurs, this function returns an error code similar to CborParsing.

  **Call shape [`cbor_value_to_pretty_advance`](../../docs/core_catalog/bindings/document.lm2#L15934):**

  ```lm2
  document\binary\tinycbor\cbor_value_to_pretty_advance(input_out input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If no error ocurred, this function advances `value` to the next element.
  Often, concatenating the text representation of multiple elements can be
  done by appending a comma to the output stream in between calls to this
  function.

  sa: cbor_value_to_pretty(), cbor_value_to_pretty_stream(), cbor_value_to_json_advance()

  </details>

  **C implementation:** [cborpretty_stdio.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=en#line-63)

  Source: [cborpretty_stdio.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=en#line-51) · [cbor.h:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-711) · [LMX adapter: document.lm2:15925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15925)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_e28bd8f6a1c33db7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:711 (tinycbor: cbor_value_to_pretty_advance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-711) · [LMX adapter: document.lm2:15925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15925)

- [`document\binary\cbor_value_to_pretty_advance_flags`](../../docs/core_catalog/bindings/document.lm2#L15949)

  The following API requires a hosted C implementation (uses FILE*)

  **Call shape [`cbor_value_to_pretty_advance_flags`](../../docs/core_catalog/bindings/document.lm2#L15949):**

  ```lm2
  document\binary\tinycbor\cbor_value_to_pretty_advance_flags(input_out input_value input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Converts the current CBOR type pointed to by `value` to its textual
  representation and writes it to the `out` stream. If an error occurs, this
  function returns an error code similar to CborParsing.

  The textual representation can be controlled by the `flags` parameter (see
  CborPrettyFlags for more information).

  If no error ocurred, this function advances `value` to the next element.
  Often, concatenating the text representation of multiple elements can be
  done by appending a comma to the output stream in between calls to this
  function.

  sa: cbor_value_to_pretty_stream(), cbor_value_to_pretty(), cbor_value_to_json_advance()

  </details>

  **C implementation:** [cborpretty_stdio.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=en#line-83)

  Source: [cborpretty_stdio.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=en#line-68) · [cbor.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-708) · [LMX adapter: document.lm2:15939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15939)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_4a8e7fb84e3628b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:710 (tinycbor: cbor_value_to_pretty_advance_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-710) · [LMX adapter: document.lm2:15939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15939)

- [`document\binary\cmp_object_as_array`](../../docs/core_catalog/bindings/document.lm2#L2295)

  **Call shape [`cmp_object_as_array`](../../docs/core_catalog/bindings/document.lm2#L2295):**

  ```lm2
  document\binary\cmp\cmp_object_as_array(input_obj input_size)
  ```

  **C implementation:** [cmp.c:3467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3467)

  Source: [cmp.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-546) · [LMX adapter: document.lm2:2288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2288)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_a349d6df85ff3434).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:546 (cmp: cmp_object_as_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-546) · [LMX adapter: document.lm2:2288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2288)

- [`document\binary\cmp_object_as_map`](../../docs/core_catalog/bindings/document.lm2#L2307)

  **Call shape [`cmp_object_as_map`](../../docs/core_catalog/bindings/document.lm2#L2307):**

  ```lm2
  document\binary\cmp\cmp_object_as_map(input_obj input_size)
  ```

  **C implementation:** [cmp.c:3479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3479)

  Source: [cmp.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-547) · [LMX adapter: document.lm2:2288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2288)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1b573a2e8fa7660f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:547 (cmp: cmp_object_as_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-547) · [LMX adapter: document.lm2:2288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2288)

- [`document\binary\cmp_object_is_array`](../../docs/core_catalog/bindings/document.lm2#L2423)

  **Call shape [`cmp_object_is_array`](../../docs/core_catalog/bindings/document.lm2#L2423):**

  ```lm2
  document\binary\cmp\cmp_object_is_array(input_obj)
  ```

  **C implementation:** [cmp.c:3185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3185)

  Source: [cmp.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-527) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_91b77528e98c2eed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:527 (cmp: cmp_object_is_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-527) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

- [`document\binary\cmp_object_is_map`](../../docs/core_catalog/bindings/document.lm2#L2474)

  **Call shape [`cmp_object_is_map`](../../docs/core_catalog/bindings/document.lm2#L2474):**

  ```lm2
  document\binary\cmp\cmp_object_is_map(input_obj)
  ```

  **C implementation:** [cmp.c:3196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3196)

  Source: [cmp.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-528) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_21d879cc75dcaa27).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:528 (cmp: cmp_object_is_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-528) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

- [`document\binary\mpack_node_array_at`](../../docs/core_catalog/bindings/document.lm2#L3393)

  Returns the node in the given array at the given index. If the node is not an array, `mpack_error_type` is raised and a nil node is returned. If the given index is out of bounds, `mpack_error_data` is raised and a nil node is returned.

  **Call shape [`mpack_node_array_at`](../../docs/core_catalog/bindings/document.lm2#L3393):**

  ```lm2
  document\binary\mpack\mpack_node_array_at(input_node input_index)
  ```

  **C implementation:** [mpack-node.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2347)

  Source: [mpack-node.h:1241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1241) · [LMX adapter: document.lm2:3383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3383) · [mpack-node.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1247) · [LMX adapter: document.lm2:3383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3383)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_79df40cf6e596f3c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1247 (mpack: mpack_node_array_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1247) · [LMX adapter: document.lm2:3383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3383)

- [`document\binary\mpack_node_array_length`](../../docs/core_catalog/bindings/document.lm2#L5998)

  Returns the length of the given array node. Raises mpack_error_type and returns 0 if the given node is not an array.

  **Call shape [`mpack_node_array_length`](../../docs/core_catalog/bindings/document.lm2#L5998):**

  ```lm2
  document\binary\mpack\mpack_node_array_length(input_node)
  ```

  **C implementation:** [mpack-node.c:2335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2335)

  Source: [mpack-node.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1235) · [LMX adapter: document.lm2:5991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5991) · [mpack-node.h:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1239) · [LMX adapter: document.lm2:5991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5991)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7dae45329ca425ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1239 (mpack: mpack_node_array_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1239) · [LMX adapter: document.lm2:5991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5991)

- [`document\binary\mpack_node_bin_data`](../../docs/core_catalog/bindings/document.lm2#L5810)

  Returns a pointer to the data contained by this bin node.

  **Call shape [`mpack_node_bin_data`](../../docs/core_catalog/bindings/document.lm2#L5810):**

  ```lm2
  document\binary\mpack\mpack_node_bin_data(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The pointer is valid as long as the data backing the tree is valid.

  If this node is not a bin, `mpack_error_type` is raised and `NULL` is
  returned.

  </details>

  **C implementation:** [mpack-node.c:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2313)

  Source: [mpack-node.h:1037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1037) · [LMX adapter: document.lm2:5804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5804) · [mpack-node.h:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1045) · [LMX adapter: document.lm2:5804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5804)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_93f14c8e733b5d77).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1045 (mpack: mpack_node_bin_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1045) · [LMX adapter: document.lm2:5804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5804)

- [`document\binary\mpack_node_bin_size`](../../docs/core_catalog/bindings/document.lm2#L6004)

  Returns the number of bytes in the given bin node.

  **Call shape [`mpack_node_bin_size`](../../docs/core_catalog/bindings/document.lm2#L6004):**

  ```lm2
  document\binary\mpack\mpack_node_bin_size(input_node)
  ```

  <a id="worked-capi_af3c39b2306fc97e"></a>
  **LMX example · `mpack_node_bin_size`**

  Compare the result of `mpack_node_bin_size` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := document\binary\mpack\mpack_node_bin_size(givenNode)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  This returns zero if the tree is in an error state.

  If this node is not a bin, `mpack_error_type` is raised and zero is returned.

  </details>

  **C implementation:** [mpack-node.c:2324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2324)

  Source: [mpack-node.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-974) · [LMX adapter: document.lm2:5991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5991) · [mpack-node.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-981) · [LMX adapter: document.lm2:5991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5991)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_af3c39b2306fc97e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:981 (mpack: mpack_node_bin_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-981) · [LMX adapter: document.lm2:5991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5991)

- [`document\binary\mpack_node_check_utf8`](../../docs/core_catalog/bindings/document.lm2#L6107)

  Checks that the given node contains a valid UTF-8 string.

  **Call shape [`mpack_node_check_utf8`](../../docs/core_catalog/bindings/document.lm2#L6107):**

  ```lm2
  document\binary\mpack\mpack_node_check_utf8(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the string is invalid, this flags an error, which would cause subsequent calls
  to mpack_node_str() to return NULL and mpack_node_strlen() to return zero. So you
  can check the node for error immediately after calling this, or you can call those
  functions to use the data anyway and check for errors later.

  mpack_error_type If this node is not a string or does not contain valid UTF-8.

  Node Data Functions

  see: mpack_node_str()
  see: mpack_node_strlen()

  </details>

  **C implementation:** [mpack-node.c:1488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1488)

  Source: [mpack-node.c:1484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1484) · [mpack-node.h:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-923) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b2b9103f80b2e8fb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:938 (mpack: mpack_node_check_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-938) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102)

- [`document\binary\mpack_node_check_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L6113)

  Checks that the given node contains a valid UTF-8 string with no NUL bytes.

  **Call shape [`mpack_node_check_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L6113):**

  ```lm2
  document\binary\mpack\mpack_node_check_utf8_cstr(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This does not check that the string has a null-terminator! It only checks whether
  the string could safely be represented as a C-string by appending a null-terminator.
  (If the string does already contain a null-terminator, this will flag an error.)

  This is performed automatically by other UTF-8 cstr helper functions. Only
  call this if you will do something else with the data directly, but you still
  want to ensure it will be valid as a UTF-8 C-string.

  mpack_error_type If this node is not a string, does not contain valid UTF-8,
  or contains a NUL byte.

  see: mpack_node_str()
  see: mpack_node_strlen()
  see: mpack_node_copy_utf8_cstr()
  see: mpack_node_utf8_cstr_alloc()

  </details>

  **C implementation:** [mpack-node.c:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1496)

  Source: [mpack-node.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-940) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102) · [mpack-node.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-961) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cb484e513fece29f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:961 (mpack: mpack_node_check_utf8_cstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-961) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102)

- [`document\binary\mpack_node_child`](../../docs/core_catalog/bindings/document.lm2#L3379)

  **Call shape [`mpack_node_child`](../../docs/core_catalog/bindings/document.lm2#L3379):**

  ```lm2
  document\binary\mpack\mpack_node_child(input_node input_child)
  ```

  **Implementation in header:** [mpack-node.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-284) · [LMX adapter: document.lm2:3372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3372)

  Source: [mpack-node.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-284) · [LMX adapter: document.lm2:3372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3372)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_00d8b877bd248087).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:284 (mpack: mpack_node_child)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-284) · [LMX adapter: document.lm2:3372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3372)

- [`document\binary\mpack_node_copy_cstr`](../../docs/core_catalog/bindings/document.lm2#L3358)

  Checks that the given node contains a string with no NUL bytes, copies the string into the given buffer, and adds a null terminator.

  **Call shape [`mpack_node_copy_cstr`](../../docs/core_catalog/bindings/document.lm2#L3358):**

  ```lm2
  document\binary\mpack\mpack_node_copy_cstr(input_node input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If this node is not of a string type, `mpack_error_type` is raised. If the string
  does not fit, `mpack_error_data` is raised.

  If any error occurs, the buffer will contain an empty null-terminated string.

  </details>

  **C implementation:** [mpack-node.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1555)

  Source: [mpack-node.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1077) · [LMX adapter: document.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3348) · [mpack-node.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1090) · [LMX adapter: document.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3348)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ffdfde5972b41143).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1090 (mpack: mpack_node_copy_cstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1090) · [LMX adapter: document.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3348)

- [`document\binary\mpack_node_copy_data`](../../docs/core_catalog/bindings/document.lm2#L3334)

  Copies the bytes contained by this node into the given buffer, returning the number of bytes in the node.

  **Result:** The number of bytes in the node, or zero if an error occurs.

  **Call shape [`mpack_node_copy_data`](../../docs/core_catalog/bindings/document.lm2#L3334):**

  ```lm2
  document\binary\mpack\mpack_node_copy_data(input_node input_buffer input_bufsize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type If this node is not a str, bin or ext type
  mpack_error_too_big If the string does not fit in the given buffer

  </details>

  **C implementation:** [mpack-node.c:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1504)

  Source: [mpack-node.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1047) · [LMX adapter: document.lm2:3323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3323) · [mpack-node.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1060) · [LMX adapter: document.lm2:3323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3323)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c8a4f37271c30ed7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1060 (mpack: mpack_node_copy_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1060) · [LMX adapter: document.lm2:3323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3323)

- [`document\binary\mpack_node_copy_utf8`](../../docs/core_catalog/bindings/document.lm2#L3344)

  Checks that the given node contains a valid UTF-8 string and copies the string into the given buffer, returning the number of bytes in the string.

  **Result:** The number of bytes in the node, or zero if an error occurs.

  **Call shape [`mpack_node_copy_utf8`](../../docs/core_catalog/bindings/document.lm2#L3344):**

  ```lm2
  document\binary\mpack\mpack_node_copy_utf8(input_node input_buffer input_bufsize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type If this node is not a string
  mpack_error_too_big If the string does not fit in the given buffer

  </details>

  **C implementation:** [mpack-node.c:1529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1529)

  Source: [mpack-node.h:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1062) · [LMX adapter: document.lm2:3323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3323) · [mpack-node.h:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1075) · [LMX adapter: document.lm2:3323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3323)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8f9c982eb98e40a3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1075 (mpack: mpack_node_copy_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1075) · [LMX adapter: document.lm2:3323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3323)

- [`document\binary\mpack_node_copy_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L3367)

  Checks that the given node contains a valid UTF-8 string with no NUL bytes, copies the string into the given buffer, and adds a null terminator.

  **Call shape [`mpack_node_copy_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L3367):**

  ```lm2
  document\binary\mpack\mpack_node_copy_utf8_cstr(input_node input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If this node is not of a string type, `mpack_error_type` is raised. If the string
  does not fit, `mpack_error_data` is raised.

  If any error occurs, the buffer will contain an empty null-terminated string.

  </details>

  **C implementation:** [mpack-node.c:1589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1589)

  Source: [mpack-node.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1092) · [LMX adapter: document.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3348) · [mpack-node.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1105) · [LMX adapter: document.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3348)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_480aa80db5d7062f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1105 (mpack: mpack_node_copy_utf8_cstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1105) · [LMX adapter: document.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3348)

- [`document\binary\mpack_node_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L3420)

  Allocates a new null-terminated string using MPACK_MALLOC() with the string contained by this node.

  **Result:** The allocated string, or NULL if any error occurs.

  **Call shape [`mpack_node_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L3420):**

  ```lm2
  document\binary\mpack\mpack_node_cstr_alloc(input_node input_maxsize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The allocated string must be freed with MPACK_FREE() (or simply free()
  if MPack's allocator hasn't been customized.)

  mpack_error_type If this node is not a string or contains NUL bytes
  mpack_error_too_big If the size of the string plus null-terminator
  is larger than the given maximum size
  mpack_error_memory If an allocation failure occurs

  </details>

  **C implementation:** [mpack-node.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1654)

  Source: [mpack-node.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1127) · [LMX adapter: document.lm2:3411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3411) · [mpack-node.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1144) · [LMX adapter: document.lm2:3411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3411)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8d0c2fe08085358d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1144 (mpack: mpack_node_cstr_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1144) · [LMX adapter: document.lm2:3411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3411)

- [`document\binary\mpack_node_data`](../../docs/core_catalog/bindings/document.lm2#L5816)

  Returns a pointer to the data contained by this node.

  **Call shape [`mpack_node_data`](../../docs/core_catalog/bindings/document.lm2#L5816):**

  ```lm2
  document\binary\mpack\mpack_node_data(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL is returned.

  note: Strings are not null-terminated! Use one of the cstr functions
  to get a null-terminated string.

  The pointer is valid as long as the data backing the tree is valid.

  If this node is not of a str, bin or ext, `mpack_error_type` is raised, and
  see: mpack_node_copy_cstr()
  see: mpack_node_cstr_alloc()
  see: mpack_node_utf8_cstr_alloc()

  </details>

  **C implementation:** [mpack-node.c:2297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2297)

  Source: [mpack-node.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1020) · [LMX adapter: document.lm2:5804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5804) · [mpack-node.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1035) · [LMX adapter: document.lm2:5804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5804)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f4196c915908a2a7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1035 (mpack: mpack_node_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1035) · [LMX adapter: document.lm2:5804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5804)

- [`document\binary\mpack_node_data_alloc`](../../docs/core_catalog/bindings/document.lm2#L3428)

  Allocates a new chunk of data using MPACK_MALLOC() with the bytes contained by this node.

  **Result:** The allocated data, or NULL if any error occurs.

  **Call shape [`mpack_node_data_alloc`](../../docs/core_catalog/bindings/document.lm2#L3428):**

  ```lm2
  document\binary\mpack\mpack_node_data_alloc(input_node input_maxsize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The allocated data must be freed with MPACK_FREE() (or simply free()
  if MPack's allocator hasn't been customized.)

  mpack_error_type If this node is not a str, bin or ext type
  mpack_error_too_big If the size of the data is larger than the
  given maximum size
  mpack_error_memory If an allocation failure occurs

  </details>

  **C implementation:** [mpack-node.c:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1624)

  Source: [mpack-node.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1108) · [LMX adapter: document.lm2:3411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3411) · [mpack-node.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1125) · [LMX adapter: document.lm2:3411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3411)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ccd7288e2051b7f7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1125 (mpack: mpack_node_data_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1125) · [LMX adapter: document.lm2:3411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3411)

- [`document\binary\mpack_node_data_len`](../../docs/core_catalog/bindings/document.lm2#L6048)

  Returns the length of the given str, bin or ext node.

  **Call shape [`mpack_node_data_len`](../../docs/core_catalog/bindings/document.lm2#L6048):**

  ```lm2
  document\binary\mpack\mpack_node_data_len(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This returns zero if the tree is in an error state.

  If this node is not a str, bin or ext, `mpack_error_type` is raised and zero
  is returned.

  </details>

  **C implementation:** [mpack-node.c:2258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2258)

  Source: [mpack-node.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-983) · [LMX adapter: document.lm2:6042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6042) · [mpack-node.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-991) · [LMX adapter: document.lm2:6042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6042)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_20f98a896add7a56).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:991 (mpack: mpack_node_data_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-991) · [LMX adapter: document.lm2:6042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6042)

- [`document\binary\mpack_node_enum`](../../docs/core_catalog/bindings/document.lm2#L3178)

  Searches the given string array for a string matching the given node and returns its index.

  **Result:** The index of the matched string, or `count` in case of error

  **Upstream example:**

  ```c
  typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
  const char* fruits[] = {"apple", "banana", "orange"};

  fruit_t fruit = (fruit_t)mpack_node_enum(node, fruits, COUNT);
  ```

  **Call shape [`mpack_node_enum`](../../docs/core_catalog/bindings/document.lm2#L3178):**

  ```lm2
  document\binary\mpack\mpack_node_enum(input_node input_strings input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the node does not match any of the given strings,
  mpack_error_type is flagged. Use mpack_node_enum_optional()
  if you want to allow values other than the given strings.

  If any error occurs or if the tree is in an error state, `count`
  is returned.

  This can be used to quickly parse a string into an enum when the
  enum values range from 0 to `count`-1. If the last value in the
  enum is a special "count" value, it can be passed as the count,
  and the return value can be cast directly to the enum type.

  </details>

  **C implementation:** [mpack-node.c:1927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1927)

  Source: [mpack-node.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1167) · [LMX adapter: document.lm2:3167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3167) · [mpack-node.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1195) · [LMX adapter: document.lm2:3167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3167)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_16ca5f6cda78d682).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1195 (mpack: mpack_node_enum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1195) · [LMX adapter: document.lm2:3167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3167)

- [`document\binary\mpack_node_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L3188)

  Searches the given string array for a string matching the given node, returning its index or `count` if no strings match.

  **Result:** The index of the matched string, or `count` in case of error

  **Upstream example:**

  ```c
  typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
  const char* fruits[] = {"apple", "banana", "orange"};

  fruit_t fruit = (fruit_t)mpack_node_enum_optional(node, fruits, COUNT);
  ```

  **Call shape [`mpack_node_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L3188):**

  ```lm2
  document\binary\mpack\mpack_node_enum_optional(input_node input_strings input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the value is not a string, or it does not match any of the
  given strings, `count` is returned and no error is flagged.

  If any error occurs or if the tree is in an error state, `count`
  is returned.

  This can be used to quickly parse a string into an enum when the
  enum values range from 0 to `count`-1. If the last value in the
  enum is a special "count" value, it can be passed as the count,
  and the return value can be cast directly to the enum type.

  </details>

  **C implementation:** [mpack-node.c:1901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1901)

  Source: [mpack-node.h:1197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1197) · [LMX adapter: document.lm2:3167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3167) · [mpack-node.h:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1224) · [LMX adapter: document.lm2:3167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3167)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6f94fe316114a355).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1224 (mpack: mpack_node_enum_optional)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1224) · [LMX adapter: document.lm2:3167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3167)

- [`document\binary\mpack_node_error`](../../docs/core_catalog/bindings/document.lm2#L5934)

  Returns the error state of the node's tree.

  **Call shape [`mpack_node_error`](../../docs/core_catalog/bindings/document.lm2#L5934):**

  ```lm2
  document\binary\mpack\mpack_node_error(input_node)
  ```

  **Implementation in header:** [mpack-node.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-619) · [LMX adapter: document.lm2:5928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5928)

  Source: [mpack-node.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-616) · [LMX adapter: document.lm2:5928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5928) · [mpack-node.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-619) · [LMX adapter: document.lm2:5928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5928)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_530e32f60811d25b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:619 (mpack: mpack_node_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-619) · [LMX adapter: document.lm2:5928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5928)

- [`document\binary\mpack_node_exttype`](../../docs/core_catalog/bindings/document.lm2#L5917)

  Returns the extension type of the given ext node.

  **Call shape [`mpack_node_exttype`](../../docs/core_catalog/bindings/document.lm2#L5917):**

  ```lm2
  document\binary\mpack\mpack_node_exttype(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This returns zero if the tree is in an error state.

  note: This requires `MPACK_EXTENSIONS`.

  </details>

  **C implementation:** [mpack-node.c:2246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2246)

  Source: [mpack-node.h:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-964) · [LMX adapter: document.lm2:5911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5911) · [mpack-node.h:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-971) · [LMX adapter: document.lm2:5911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5911)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_16da897cde454de5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:971 (mpack: mpack_node_exttype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-971) · [LMX adapter: document.lm2:5911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5911)

- [`document\binary\mpack_node_false`](../../docs/core_catalog/bindings/document.lm2#L6119)

  Checks if the given node is of bool type with value false, raising mpack_error_type otherwise.

  **Call shape [`mpack_node_false`](../../docs/core_catalog/bindings/document.lm2#L6119):**

  ```lm2
  document\binary\mpack\mpack_node_false(input_node)
  ```

  **C implementation:** [mpack-node.c:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1986)

  Source: [mpack-node.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-745) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102) · [mpack-node.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-749) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_164f4814c9a716d7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:749 (mpack: mpack_node_false)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-749) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102)

- [`document\binary\mpack_node_flag_error`](../../docs/core_catalog/bindings/document.lm2#L3277)

  Places the node's tree in the given error state, calling the error callback if one is set.

  **Call shape [`mpack_node_flag_error`](../../docs/core_catalog/bindings/document.lm2#L3277):**

  ```lm2
  document\binary\mpack\mpack_node_flag_error(input_node input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This allows you to externally flag errors, for example if you are validating
  data as you read it.

  If the tree is already in an error state, this call is ignored and no
  error callback is called.

  Node misc functions

  </details>

  **C implementation:** [mpack-node.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1249)

  Source: [mpack-node.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1245) · [mpack-node.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-604) · [LMX adapter: document.lm2:3270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3270)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_287311ae38ac5d6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:614 (mpack: mpack_node_flag_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-614) · [LMX adapter: document.lm2:3270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3270)

- [`document\binary\mpack_node_is_missing`](../../docs/core_catalog/bindings/document.lm2#L5981)

  Returns true if the given node handle indicates a missing node; false otherwise.

  **Call shape [`mpack_node_is_missing`](../../docs/core_catalog/bindings/document.lm2#L5981):**

  ```lm2
  document\binary\mpack\mpack_node_is_missing(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  To ensure that a node is missing and flag an error otherwise, use
  mpack_node_missing().

  </details>

  **C implementation:** [mpack-node.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1948)

  Source: [mpack-node.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-709) · [LMX adapter: document.lm2:5968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5968) · [mpack-node.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-715) · [LMX adapter: document.lm2:5968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5968)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_80aa5a21cf072030).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:715 (mpack: mpack_node_is_missing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-715) · [LMX adapter: document.lm2:5968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5968)

- [`document\binary\mpack_node_is_nil`](../../docs/core_catalog/bindings/document.lm2#L5987)

  Returns true if the given node is a nil node; false otherwise.

  **Call shape [`mpack_node_is_nil`](../../docs/core_catalog/bindings/document.lm2#L5987):**

  ```lm2
  document\binary\mpack\mpack_node_is_nil(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  To ensure that a node is nil and flag an error otherwise, use
  mpack_node_nil().

  </details>

  **C implementation:** [mpack-node.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1940)

  Source: [mpack-node.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-701) · [LMX adapter: document.lm2:5968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5968) · [mpack-node.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-707) · [LMX adapter: document.lm2:5968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5968)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e215a315c702297c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:707 (mpack: mpack_node_is_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-707) · [LMX adapter: document.lm2:5968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5968)

- [`document\binary\mpack_node_map_contains_cstr`](../../docs/core_catalog/bindings/document.lm2#L3162)

  Returns true if the given node map contains exactly one entry with the given null-terminated string key.

  **Call shape [`mpack_node_map_contains_cstr`](../../docs/core_catalog/bindings/document.lm2#L3162):**

  ```lm2
  document\binary\mpack\mpack_node_map_contains_cstr(input_node input_cstr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The key must be unique. An error is flagged if the node has multiple
  entries with the given key.

  mpack_error_type If the node is not a map
  mpack_error_data If the node contains more than one entry with the given key

  </details>

  **C implementation:** [mpack-node.c:1896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1896)

  Source: [mpack-node.h:1444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1444) · [LMX adapter: document.lm2:3154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3154) · [mpack-node.h:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1454) · [LMX adapter: document.lm2:3154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3154)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7aee2ef055431f3a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1454 (mpack: mpack_node_map_contains_cstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1454) · [LMX adapter: document.lm2:3154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3154)

- [`document\binary\mpack_node_map_contains_str`](../../docs/core_catalog/bindings/document.lm2#L3229)

  Returns true if the given node map contains exactly one entry with the given string key.

  **Call shape [`mpack_node_map_contains_str`](../../docs/core_catalog/bindings/document.lm2#L3229):**

  ```lm2
  document\binary\mpack\mpack_node_map_contains_str(input_node input_str input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The key must be unique. An error is flagged if the node has multiple
  entries with the given key.

  mpack_error_type If the node is not a map
  mpack_error_data If the node contains more than one entry with the given key

  </details>

  **C implementation:** [mpack-node.c:1892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1892)

  Source: [mpack-node.h:1432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1432) · [LMX adapter: document.lm2:3219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3219) · [mpack-node.h:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1442) · [LMX adapter: document.lm2:3219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3219)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9b48f7ccf16fea57).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1442 (mpack: mpack_node_map_contains_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1442) · [LMX adapter: document.lm2:3219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3219)

- [`document\binary\mpack_node_map_count`](../../docs/core_catalog/bindings/document.lm2#L6011)

  Returns the number of key/value pairs in the given map node. Raises mpack_error_type and returns 0 if the given node is not a map.

  **Call shape [`mpack_node_map_count`](../../docs/core_catalog/bindings/document.lm2#L6011):**

  ```lm2
  document\binary\mpack\mpack_node_map_count(input_node)
  ```

  **C implementation:** [mpack-node.c:2364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2364)

  Source: [mpack-node.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1249) · [LMX adapter: document.lm2:5991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5991) · [mpack-node.h:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1253) · [LMX adapter: document.lm2:5991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5991)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e1688af0beb96e2f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1253 (mpack: mpack_node_map_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1253) · [LMX adapter: document.lm2:5991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5991)

- [`document\binary\mpack_node_map_cstr`](../../docs/core_catalog/bindings/document.lm2#L3140)

  Returns the value node in the given map for the given null-terminated string key.

  **Result:** The value node for the given key, or a nil node in case of error

  **Call shape [`mpack_node_map_cstr`](../../docs/core_catalog/bindings/document.lm2#L3140):**

  ```lm2
  document\binary\mpack\mpack_node_map_cstr(input_node input_cstr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The key must exist within the map. Use mpack_node_map_cstr_optional() to
  check for optional keys.

  The key must be unique. An error is flagged if the node has multiple
  entries with the given key.

  mpack_error_type If the node is not a map
  mpack_error_data If the node does not contain exactly one entry with the given key

  </details>

  **C implementation:** [mpack-node.c:1874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1874)

  Source: [mpack-node.h:1374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1374) · [LMX adapter: document.lm2:3131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3131) · [mpack-node.h:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1389) · [LMX adapter: document.lm2:3131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3131)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_62e5d3015c2fde2a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1389 (mpack: mpack_node_map_cstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1389) · [LMX adapter: document.lm2:3131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3131)

  <a id="scenario-data_mpack_record"></a>
  **Write and read a MessagePack record**

  Encode a name and retry count as a MessagePack map. Finish writing, parse the binary buffer into a tree and retrieve the values by their string keys.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"
  include: "../bindings/extensions/mpack.lm2"

  MpackRecord:
      return: int
      run:
          []char:
              nameKey := "name\0"
              personName := "Ada\0"
              retriesKey := "retries\0"
          document\binary\mpack\mpack_writer_t: writer
          document\binary\mpack\mpack_tree_t: tree
          @char: data := 0
          size_t: bytes := 0
          document\binary\mpack_writer_init_growable(@writer, @data, @bytes)
          document\binary\mpack_start_map(@writer, 2)
          document\binary\mpack_write_cstr(@writer, @nameKey[0])
          document\binary\mpack_write_cstr(@writer, @personName[0])
          document\binary\mpack_write_cstr(@writer, @retriesKey[0])
          document\binary\mpack_write_u32(@writer, 4)
          document\binary\mpack_finish_map(@writer)
          Standard\assert(document\binary\mpack_writer_destroy(@writer) = MpackNative\mpack_ok())
          Standard\assert(data != 0 && bytes > 0)
          document\binary\mpack_tree_init_data(@tree, data, bytes)
          document\binary\mpack_tree_parse(@tree)
          Standard\assert(document\binary\mpack_tree_error(@tree) = MpackNative\mpack_ok())
          document\binary\mpack\mpack_node_t:
              root := document\binary\mpack_tree_root(@tree)
              name := document\binary\mpack_node_map_cstr(root, @nameKey[0])
          Standard\assert(document\binary\mpack_node_strlen(name) = 3)
          Standard\assert(Standard\memcmp(document\binary\mpack_node_str(name), "Ada", 3) = 0)
          Standard\assert(document\binary\mpack_node_u32(document\binary\mpack_node_map_cstr(root, @retriesKey[0])) = 4)
          Standard\assert(document\binary\mpack_tree_destroy(@tree) = MpackNative\mpack_ok())
          Standard\free(data)
          Standard\puts("record: Ada, retries: 4")
          return: 0
  ```

  The decoded record contains Ada and a retry count of 4. Destroy the tree before freeing the binary buffer it reads from.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_mpack_record.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_mpack_record.lm3&lang=en&ref=main#line-1)

- [`document\binary\mpack_node_map_cstr_optional`](../../docs/core_catalog/bindings/document.lm2#L3150)

  Returns the value node in the given map for the given null-terminated string key, or a missing node if the map does not contain the given key.

  **Result:** The value node for the given key, or a missing node if the key does
  not exist, or a nil node in case of error

  **Call shape [`mpack_node_map_cstr_optional`](../../docs/core_catalog/bindings/document.lm2#L3150):**

  ```lm2
  document\binary\mpack\mpack_node_map_cstr_optional(input_node input_cstr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The key must be unique. An error is flagged if the node has multiple
  entries with the given key.

  mpack_error_type If the node is not a map
  mpack_error_data If the node contains more than one entry with the given key

  see: mpack_node_is_missing()

  </details>

  **C implementation:** [mpack-node.c:1879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1879)

  Source: [mpack-node.h:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1391) · [LMX adapter: document.lm2:3131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3131) · [mpack-node.h:1406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1406) · [LMX adapter: document.lm2:3131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3131)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5dbf72629ba11efd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1406 (mpack: mpack_node_map_cstr_optional)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1406) · [LMX adapter: document.lm2:3131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3131)

- [`document\binary\mpack_node_map_key_at`](../../docs/core_catalog/bindings/document.lm2#L3400)

  Returns the key node in the given map at the given index.

  **Call shape [`mpack_node_map_key_at`](../../docs/core_catalog/bindings/document.lm2#L3400):**

  ```lm2
  document\binary\mpack\mpack_node_map_key_at(input_node input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A nil node is returned in case of error.

  mpack_error_type if the node is not a map
  mpack_error_data if the given index is out of bounds

  </details>

  **C implementation:** [mpack-node.c:2394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2394)

  Source: [mpack-node.h:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1255) · [LMX adapter: document.lm2:3383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3383) · [mpack-node.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1263) · [LMX adapter: document.lm2:3383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3383)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_50280feed42a49a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1263 (mpack: mpack_node_map_key_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1263) · [LMX adapter: document.lm2:3383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3383)

- [`document\binary\mpack_node_map_str`](../../docs/core_catalog/bindings/document.lm2#L3204)

  Returns the value node in the given map for the given string key.

  **Result:** The value node for the given key, or a nil node in case of error

  **Call shape [`mpack_node_map_str`](../../docs/core_catalog/bindings/document.lm2#L3204):**

  ```lm2
  document\binary\mpack\mpack_node_map_str(input_node input_str input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The key must exist within the map. Use mpack_node_map_str_optional() to
  check for optional keys.

  The key must be unique. An error is flagged if the node has multiple
  entries with the given key.

  mpack_error_type If the node is not a map
  mpack_error_data If the node does not contain exactly one entry with the given key

  </details>

  **C implementation:** [mpack-node.c:1866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1866)

  Source: [mpack-node.h:1341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1341) · [LMX adapter: document.lm2:3193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3193) · [mpack-node.h:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1355) · [LMX adapter: document.lm2:3193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3193)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_be5967df3d5709d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1355 (mpack: mpack_node_map_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1355) · [LMX adapter: document.lm2:3193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3193)

- [`document\binary\mpack_node_map_str_optional`](../../docs/core_catalog/bindings/document.lm2#L3215)

  Returns the value node in the given map for the given string key, or a missing node if the map does not contain the given key.

  **Result:** The value node for the given key, or a missing node if the key does
  not exist, or a nil node in case of error

  **Call shape [`mpack_node_map_str_optional`](../../docs/core_catalog/bindings/document.lm2#L3215):**

  ```lm2
  document\binary\mpack\mpack_node_map_str_optional(input_node input_str input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The key must be unique. An error is flagged if the node has multiple
  entries with the given key.

  mpack_error_type If the node is not a map
  mpack_error_data If the node contains more than one entry with the given key

  see: mpack_node_is_missing()

  </details>

  **C implementation:** [mpack-node.c:1870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1870)

  Source: [mpack-node.h:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1357) · [LMX adapter: document.lm2:3193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3193) · [mpack-node.h:1372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1372) · [LMX adapter: document.lm2:3193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3193)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_3bc6b4d00a11c600).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1372 (mpack: mpack_node_map_str_optional)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1372) · [LMX adapter: document.lm2:3193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3193)

- [`document\binary\mpack_node_map_value_at`](../../docs/core_catalog/bindings/document.lm2#L3407)

  Returns the value node in the given map at the given index.

  **Call shape [`mpack_node_map_value_at`](../../docs/core_catalog/bindings/document.lm2#L3407):**

  ```lm2
  document\binary\mpack\mpack_node_map_value_at(input_node input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A nil node is returned in case of error.

  mpack_error_type if the node is not a map
  mpack_error_data if the given index is out of bounds

  </details>

  **C implementation:** [mpack-node.c:2398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2398)

  Source: [mpack-node.h:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1265) · [LMX adapter: document.lm2:3383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3383) · [mpack-node.h:1273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1273) · [LMX adapter: document.lm2:3383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3383)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7e696fc0231a534e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1273 (mpack: mpack_node_map_value_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1273) · [LMX adapter: document.lm2:3383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3383)

- [`document\binary\mpack_node_missing`](../../docs/core_catalog/bindings/document.lm2#L6125)

  Checks that the given node indicates a missing node, raising @ref mpack_error_type otherwise.

  **Call shape [`mpack_node_missing`](../../docs/core_catalog/bindings/document.lm2#L6125):**

  ```lm2
  document\binary\mpack\mpack_node_missing(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Use mpack_node_is_missing() to return whether the node is missing.

  </details>

  **C implementation:** [mpack-node.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1963)

  Source: [mpack-node.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-725) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102) · [mpack-node.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-731) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2ac2e5d68a7d174d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:731 (mpack: mpack_node_missing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-731) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102)

- [`document\binary\mpack_node_nil`](../../docs/core_catalog/bindings/document.lm2#L6131)

  Checks that the given node is of nil type, raising `mpack_error_type` otherwise.

  **Call shape [`mpack_node_nil`](../../docs/core_catalog/bindings/document.lm2#L6131):**

  ```lm2
  document\binary\mpack\mpack_node_nil(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Use mpack_node_is_nil() to return whether the node is nil.

  </details>

  **C implementation:** [mpack-node.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1956)

  Source: [mpack-node.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-717) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102) · [mpack-node.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-723) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_33554f47e6c5a28f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:723 (mpack: mpack_node_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-723) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102)

- [`document\binary\mpack_node_str`](../../docs/core_catalog/bindings/document.lm2#L5822)

  Returns a pointer to the data contained by this node, ensuring the node is a string.

  **Call shape [`mpack_node_str`](../../docs/core_catalog/bindings/document.lm2#L5822):**

  ```lm2
  document\binary\mpack\mpack_node_str(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Strings are not null-terminated! Use one of the cstr functions
  to get a null-terminated string.

  The pointer is valid as long as the data backing the tree is valid.

  If this node is not a string, `mpack_error_type` is raised and `NULL` is returned.

  see: mpack_node_copy_cstr()
  see: mpack_node_cstr_alloc()
  see: mpack_node_utf8_cstr_alloc()

  </details>

  **C implementation:** [mpack-node.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2285)

  Source: [mpack-node.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1003) · [LMX adapter: document.lm2:5804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5804) · [mpack-node.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1018) · [LMX adapter: document.lm2:5804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5804)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2a24971eefa6d957).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1018 (mpack: mpack_node_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1018) · [LMX adapter: document.lm2:5804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5804)

- [`document\binary\mpack_node_strlen`](../../docs/core_catalog/bindings/document.lm2#L6017)

  Returns the length in bytes of the given string node. This does not include any null-terminator.

  **Call shape [`mpack_node_strlen`](../../docs/core_catalog/bindings/document.lm2#L6017):**

  ```lm2
  document\binary\mpack\mpack_node_strlen(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This returns zero if the tree is in an error state.

  If this node is not a str, `mpack_error_type` is raised and zero is returned.

  </details>

  **C implementation:** [mpack-node.c:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2274)

  Source: [mpack-node.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-993) · [LMX adapter: document.lm2:5991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5991) · [mpack-node.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1001) · [LMX adapter: document.lm2:5991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5991)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f0d4c2e1e347c765).

  **Further reading:** [DevDocs: strlen (related C operation)](https://devdocs.io/c/string/byte/strlen) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1001 (mpack: mpack_node_strlen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1001) · [LMX adapter: document.lm2:5991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5991)

- [`document\binary\mpack_node_tag`](../../docs/core_catalog/bindings/document.lm2#L5944)

  Returns a tag describing the given node, or a nil tag if the tree is in an error state.

  **Call shape [`mpack_node_tag`](../../docs/core_catalog/bindings/document.lm2#L5944):**

  ```lm2
  document\binary\mpack\mpack_node_tag(input_node)
  ```

  **C implementation:** [mpack-node.c:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1253)

  Source: [mpack-node.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-623) · [LMX adapter: document.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5938) · [mpack-node.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-627) · [LMX adapter: document.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5938)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7656a7bc88de37c1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:627 (mpack: mpack_node_tag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-627) · [LMX adapter: document.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5938)

- [`document\binary\mpack_node_timestamp`](../../docs/core_catalog/bindings/document.lm2#L5954)

  Returns a timestamp.

  **Call shape [`mpack_node_timestamp`](../../docs/core_catalog/bindings/document.lm2#L5954):**

  ```lm2
  document\binary\mpack\mpack_node_timestamp(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a timestamp.

  Node Value Functions

  note: This requires `MPACK_EXTENSIONS`.

  </details>

  **C implementation:** [mpack-node.c:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1429)

  Source: [mpack-node.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1424) · [mpack-node.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-885) · [LMX adapter: document.lm2:5948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5948)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f6d20468db03edfc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:892 (mpack: mpack_node_timestamp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-892) · [LMX adapter: document.lm2:5948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5948)

- [`document\binary\mpack_node_timestamp_nanoseconds`](../../docs/core_catalog/bindings/document.lm2#L6062)

  Returns a timestamp's additional nanoseconds.

  **Result:** A nanosecond count between 0 and 999,999,999 inclusive.

  **Call shape [`mpack_node_timestamp_nanoseconds`](../../docs/core_catalog/bindings/document.lm2#L6062):**

  ```lm2
  document\binary\mpack\mpack_node_timestamp_nanoseconds(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a timestamp.

  note: This requires `MPACK_EXTENSIONS`.

  </details>

  **C implementation:** [mpack-node.c:1477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1477)

  Source: [mpack-node.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-903) · [LMX adapter: document.lm2:6042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6042) · [mpack-node.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-911) · [LMX adapter: document.lm2:6042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6042)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0a65e8900c78fc0e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:911 (mpack: mpack_node_timestamp_nanoseconds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-911) · [LMX adapter: document.lm2:6042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6042)

- [`document\binary\mpack_node_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L5907)

  Returns a timestamp's (signed) seconds since 1970-01-01T00:00:00Z.

  **Call shape [`mpack_node_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L5907):**

  ```lm2
  document\binary\mpack\mpack_node_timestamp_seconds(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a timestamp.

  note: This requires `MPACK_EXTENSIONS`.

  </details>

  **C implementation:** [mpack-node.c:1473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1473)

  Source: [mpack-node.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-894) · [LMX adapter: document.lm2:5894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5894) · [mpack-node.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-901) · [LMX adapter: document.lm2:5894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5894)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6aa02392b4941388).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:901 (mpack: mpack_node_timestamp_seconds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-901) · [LMX adapter: document.lm2:5894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5894)

- [`document\binary\mpack_node_true`](../../docs/core_catalog/bindings/document.lm2#L6149)

  Checks if the given node is of bool type with value true, raising mpack_error_type otherwise.

  **Call shape [`mpack_node_true`](../../docs/core_catalog/bindings/document.lm2#L6149):**

  ```lm2
  document\binary\mpack\mpack_node_true(input_node)
  ```

  **C implementation:** [mpack-node.c:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1981)

  Source: [mpack-node.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-739) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102) · [mpack-node.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-743) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1fb98c999c4a5648).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:743 (mpack: mpack_node_true)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-743) · [LMX adapter: document.lm2:6102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6102)

- [`document\binary\mpack_node_type`](../../docs/core_catalog/bindings/document.lm2#L5964)

  Returns the type of the node.

  **Call shape [`mpack_node_type`](../../docs/core_catalog/bindings/document.lm2#L5964):**

  ```lm2
  document\binary\mpack\mpack_node_type(input_node)
  ```

  **C implementation:** [mpack-node.c:1934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1934)

  Source: [mpack-node.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-696) · [LMX adapter: document.lm2:5958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5958) · [mpack-node.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-699) · [LMX adapter: document.lm2:5958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5958)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7de0e2ff9825e9f5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:699 (mpack: mpack_node_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-699) · [LMX adapter: document.lm2:5958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5958)

- [`document\binary\mpack_node_utf8_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L3436)

  Allocates a new null-terminated string using MPACK_MALLOC() with the UTF-8 string contained by this node.

  **Result:** The allocated string, or NULL if any error occurs.

  **Call shape [`mpack_node_utf8_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L3436):**

  ```lm2
  document\binary\mpack\mpack_node_utf8_cstr_alloc(input_node input_maxsize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The allocated string must be freed with MPACK_FREE() (or simply free()
  if MPack's allocator hasn't been customized.)

  mpack_error_type If this node is not a string, is not valid UTF-8,
  or contains NUL bytes
  mpack_error_too_big If the size of the string plus null-terminator
  is larger than the given maximum size
  mpack_error_memory If an allocation failure occurs

  </details>

  **C implementation:** [mpack-node.c:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1691)

  Source: [mpack-node.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1146) · [LMX adapter: document.lm2:3411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3411) · [mpack-node.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1164) · [LMX adapter: document.lm2:3411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3411)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b23aef466c03bc40).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1164 (mpack: mpack_node_utf8_cstr_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1164) · [LMX adapter: document.lm2:3411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3411)

- [`document\binary\mpack_tag_array`](../../docs/core_catalog/bindings/document.lm2#L2958)

  **Call shape [`mpack_tag_array`](../../docs/core_catalog/bindings/document.lm2#L2958):**

  ```lm2
  document\binary\mpack\mpack_tag_array(input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to mpack_tag_make_array().

  </details>

  **Implementation in header:** [mpack-common.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-806) · [LMX adapter: document.lm2:2953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2953)

  Source: [mpack-common.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-805) · [LMX adapter: document.lm2:2953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2953) · [mpack-common.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-806) · [LMX adapter: document.lm2:2953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2953)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ab0a9b87d158aeeb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:806 (mpack: mpack_tag_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-806) · [LMX adapter: document.lm2:2953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2953)

- [`document\binary\mpack_tag_array_count`](../../docs/core_catalog/bindings/document.lm2#L6848)

  Gets the number of elements in an array tag.

  **Call shape [`mpack_tag_array_count`](../../docs/core_catalog/bindings/document.lm2#L6848):**

  ```lm2
  document\binary\mpack\mpack_tag_array_count(input_tag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This asserts that the type in the tag is `mpack_type_array`. (No check is
  performed if MPACK_DEBUG is not set.)

  see: mpack_type_array

  </details>

  **Implementation in header:** [mpack-common.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-536) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842)

  Source: [mpack-common.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-528) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842) · [mpack-common.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-536) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_16462462601c975c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:536 (mpack: mpack_tag_array_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-536) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842)

- [`document\binary\mpack_tag_make_array`](../../docs/core_catalog/bindings/document.lm2#L7157)

  Generates an array tag.

  **Call shape [`mpack_tag_make_array`](../../docs/core_catalog/bindings/document.lm2#L7157):**

  ```lm2
  document\binary\mpack\mpack_tag_make_array(input_count)
  ```

  **Implementation in header:** [mpack-common.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-374) · [LMX adapter: document.lm2:7151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7151)

  Source: [mpack-common.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-373) · [LMX adapter: document.lm2:7151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7151) · [mpack-common.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-374) · [LMX adapter: document.lm2:7151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7151)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_25667c6f7a638ca4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:374 (mpack: mpack_tag_make_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-374) · [LMX adapter: document.lm2:7151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7151)

- [`document\binary\mpack_tag_make_map`](../../docs/core_catalog/bindings/document.lm2#L7163)

  Generates a map tag.

  **Call shape [`mpack_tag_make_map`](../../docs/core_catalog/bindings/document.lm2#L7163):**

  ```lm2
  document\binary\mpack\mpack_tag_make_map(input_count)
  ```

  **Implementation in header:** [mpack-common.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-382) · [LMX adapter: document.lm2:7151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7151)

  Source: [mpack-common.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-381) · [LMX adapter: document.lm2:7151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7151) · [mpack-common.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-382) · [LMX adapter: document.lm2:7151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7151)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fa7175142e48da1b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:382 (mpack: mpack_tag_make_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-382) · [LMX adapter: document.lm2:7151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7151)

- [`document\binary\mpack_tag_map`](../../docs/core_catalog/bindings/document.lm2#L2963)

  **Call shape [`mpack_tag_map`](../../docs/core_catalog/bindings/document.lm2#L2963):**

  ```lm2
  document\binary\mpack\mpack_tag_map(input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to mpack_tag_make_map().

  </details>

  **Implementation in header:** [mpack-common.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-811) · [LMX adapter: document.lm2:2953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2953)

  Source: [mpack-common.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-810) · [LMX adapter: document.lm2:2953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2953) · [mpack-common.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-811) · [LMX adapter: document.lm2:2953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2953)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d8276d3be225a146).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:811 (mpack: mpack_tag_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-811) · [LMX adapter: document.lm2:2953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2953)

- [`document\binary\mpack_tag_map_count`](../../docs/core_catalog/bindings/document.lm2#L6872)

  Gets the number of key-value pairs in a map tag.

  **Call shape [`mpack_tag_map_count`](../../docs/core_catalog/bindings/document.lm2#L6872):**

  ```lm2
  document\binary\mpack\mpack_tag_map_count(input_tag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This asserts that the type in the tag is `mpack_type_map`. (No check is
  performed if MPACK_DEBUG is not set.)

  see: mpack_type_map

  </details>

  **Implementation in header:** [mpack-common.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-549) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842)

  Source: [mpack-common.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-541) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842) · [mpack-common.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-549) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_20d93423fcb376bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:549 (mpack: mpack_tag_map_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-549) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842)

<a id="example-capi_16462462601c975c"></a>
#### LMX example · `mpack_tag_array_count`

Read an array header from MessagePack. Once the tag is known to describe an array, use it to count items before reading their values.

```lm2
HasThreeItems:
    @document\binary\mpack\mpack_tag_t: arrayTag
    return: int
    run:
        uint32_t: count := document\binary\mpack\mpack_tag_array_count(arrayTag)
        return: count = 3
```

Three items satisfy the check regardless of their sizes. A string tag requires a different accessor.

[`mpack_tag_array_count`](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_16462462601c975c) · [Reference inputs](../../docs/core_catalog/bindings/archives_mpack.help.lm2#L53) · [Call check](../../docs/core_catalog/bindings/archives_mpack.help.lm2#L67)

**Practical examples**

- [Preserve a zero byte in a binary value](../../docs/core_catalog/bindings/help/archives_mpack.md#scenario-data_mpack_binary)
- [Write and read a MessagePack record](../../docs/core_catalog/bindings/help/archives_mpack.md#scenario-data_mpack_record)

### Strings and binary values

| Arguments | Meaning and use |
| --- | --- |
| `ctx` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `value`, `obj`, `tag` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `length`, `buffer`, `buflen`, `next`, `size`, `result` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |
| `data`, `type`, `exttype`, `string`, `flags` | Text/bytes and their type, extension code or semantic tag. Flags and limits select representation and the permitted range. |

- [`document\binary\cbor_value_begin_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L16397)

  **Call shape [`cbor_value_begin_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L16397):**

  ```lm2
  document\binary\tinycbor\cbor_value_begin_string_iteration(input_value)
  ```

  **Implementation in header:** [cbor.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-533) · [LMX adapter: document.lm2:16392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16392)

  Source: [cbor.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-533) · [LMX adapter: document.lm2:16392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16392)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_aad7518bc060bdde).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:533 (tinycbor: cbor_value_begin_string_iteration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-533) · [LMX adapter: document.lm2:16392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16392)

- [`document\binary\cbor_value_calculate_string_length`](../../docs/core_catalog/bindings/document.lm2#L16241)

  Calculates the length of the byte or text string that `value` points to and stores it in `len.` If the iterator `value` does not point to a text string or a byte string, the behaviour is undefined, so checking with \ref cbor_value_get_type, with `cbor_value_is_text_string` or \ref cbor_value_is_byte_string is recommended.

  **Call shape [`cbor_value_calculate_string_length`](../../docs/core_catalog/bindings/document.lm2#L16241):**

  ```lm2
  document\binary\tinycbor\cbor_value_calculate_string_length(input_value input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is different from cbor_value_get_string_length() in that it
  calculates the length even for strings sent in chunks. For that reason, this
  function may not run in constant time (it will run in O(n) time on the
  number of chunks). It does use constant memory (O(1)).

  note: On 32-bit platforms, this function will return error condition of \ref
  CborErrorDataTooLarge if the stream indicates a length that is too big to
  fit in 32-bit.

  sa: cbor_value_get_string_length(), cbor_value_copy_text_string(), cbor_value_copy_byte_string(), cbor_value_is_length_known()

  </details>

  **C implementation:** [cborparser.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-954)

  Source: [cborparser.c:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-936) · [cbor.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-491) · [LMX adapter: document.lm2:16231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16231)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_096c8c82958c03c6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:491 (tinycbor: cbor_value_calculate_string_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-491) · [LMX adapter: document.lm2:16231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16231)

- [`document\binary\cbor_value_copy_byte_string`](../../docs/core_catalog/bindings/document.lm2#L16306)

  **Call shape [`cbor_value_copy_byte_string`](../../docs/core_catalog/bindings/document.lm2#L16306):**

  ```lm2
  document\binary\tinycbor\cbor_value_copy_byte_string(input_value input_buffer input_buflen input_next)
  ```

  **Implementation in header:** [cbor.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-499) · [LMX adapter: document.lm2:16294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16294)

  Source: [cbor.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-499) · [LMX adapter: document.lm2:16294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16294)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_05cab97bd7031e86).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:499 (tinycbor: cbor_value_copy_byte_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-499) · [LMX adapter: document.lm2:16294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16294)

- [`document\binary\cbor_value_copy_text_string`](../../docs/core_catalog/bindings/document.lm2#L16095)

  **Call shape [`cbor_value_copy_text_string`](../../docs/core_catalog/bindings/document.lm2#L16095):**

  ```lm2
  document\binary\tinycbor\cbor_value_copy_text_string(input_value input_buffer input_buflen input_next)
  ```

  **Implementation in header:** [cbor.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-493) · [LMX adapter: document.lm2:16083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16083)

  Source: [cbor.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-493) · [LMX adapter: document.lm2:16083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16083)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_d0c93f6cd720fd8a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:493 (tinycbor: cbor_value_copy_text_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-493) · [LMX adapter: document.lm2:16083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16083)

- [`document\binary\cbor_value_dup_byte_string`](../../docs/core_catalog/bindings/document.lm2#L16215)

  **Call shape [`cbor_value_dup_byte_string`](../../docs/core_catalog/bindings/document.lm2#L16215):**

  ```lm2
  document\binary\tinycbor\cbor_value_dup_byte_string(input_value input_buffer input_buflen input_next)
  ```

  **Implementation in header:** [cbor.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-512) · [LMX adapter: document.lm2:16204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16204)

  Source: [cbor.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-512) · [LMX adapter: document.lm2:16204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16204)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_e9508f1d1f19ca9e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:512 (tinycbor: cbor_value_dup_byte_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-512) · [LMX adapter: document.lm2:16204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16204)

- [`document\binary\cbor_value_dup_text_string`](../../docs/core_catalog/bindings/document.lm2#L16199)

  **Call shape [`cbor_value_dup_text_string`](../../docs/core_catalog/bindings/document.lm2#L16199):**

  ```lm2
  document\binary\tinycbor\cbor_value_dup_text_string(input_value input_buffer input_buflen input_next)
  ```

  **Implementation in header:** [cbor.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-506) · [LMX adapter: document.lm2:16188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16188)

  Source: [cbor.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-506) · [LMX adapter: document.lm2:16188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16188)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_02b53f8dda3c1959).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:506 (tinycbor: cbor_value_dup_text_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-506) · [LMX adapter: document.lm2:16188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16188)

- [`document\binary\cbor_value_is_byte_string`](../../docs/core_catalog/bindings/document.lm2#L16479)

  Strings

  **Call shape [`cbor_value_is_byte_string`](../../docs/core_catalog/bindings/document.lm2#L16479):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_byte_string(input_value)
  ```

  **Implementation in header:** [cbor.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-468) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  Source: [cbor.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-467) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461) · [cbor.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-468) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_a67b2cea9c83f642).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:468 (tinycbor: cbor_value_is_byte_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-468) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

- [`document\binary\cbor_value_is_text_string`](../../docs/core_catalog/bindings/document.lm2#L16539)

  **Call shape [`cbor_value_is_text_string`](../../docs/core_catalog/bindings/document.lm2#L16539):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_text_string(input_value)
  ```

  **Implementation in header:** [cbor.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-470) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  Source: [cbor.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-470) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_ca664bb3647a78a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:470 (tinycbor: cbor_value_is_text_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-470) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

- [`document\binary\cbor_value_string_iteration_at_end`](../../docs/core_catalog/bindings/document.lm2#L16559)

  **Call shape [`cbor_value_string_iteration_at_end`](../../docs/core_catalog/bindings/document.lm2#L16559):**

  ```lm2
  document\binary\tinycbor\cbor_value_string_iteration_at_end(input_value)
  ```

  **Implementation in header:** [cbor.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-526) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  Source: [cbor.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-526) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_015f229ff25f7b26).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:526 (tinycbor: cbor_value_string_iteration_at_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-526) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

- [`document\binary\cbor_value_text_string_equals`](../../docs/core_catalog/bindings/document.lm2#L16022)

  Compares the entry `value` with the string `string` and stores the result in `result.` If the value is different from `string` `result` will contain `false.`

  **Call shape [`cbor_value_text_string_equals`](../../docs/core_catalog/bindings/document.lm2#L16022):**

  ```lm2
  document\binary\tinycbor\cbor_value_text_string_equals(input_value input_string input_result)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The entry at `value` may be a tagged string. If `value` is not a string or
  a tagged string, the comparison result will be false.

  CBOR requires text strings to be encoded in UTF-8, but this function does
  not validate either the strings in the stream or the string `string` to be
  matched. Moreover, comparison is done on strict codepoint comparison,
  without any Unicode normalization.

  This function may not run in constant time (it will run in O(n) time on the
  number of chunks). It requires constant memory (O(1)).

  sa: cbor_value_skip_tag(), cbor_value_copy_text_string()

  </details>

  **C implementation:** [cborparser.c:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-1314)

  Source: [cborparser.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-1296) · [cbor.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-562) · [LMX adapter: document.lm2:16011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16011)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_71903a288229a3c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:562 (tinycbor: cbor_value_text_string_equals)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-562) · [LMX adapter: document.lm2:16011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16011)

- [`document\binary\cbor_value_to_pretty_stream`](../../docs/core_catalog/bindings/document.lm2#L15599)

  Converts the current CBOR type pointed by `value` to its textual representation and writes it to the stream by calling the `streamFunction.` If an error occurs, this function returns an error code similar to CborParsing.

  **Call shape [`cbor_value_to_pretty_stream`](../../docs/core_catalog/bindings/document.lm2#L15599):**

  ```lm2
  document\binary\tinycbor\cbor_value_to_pretty_stream(input_streamFunction input_token input_value input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The textual representation can be controlled by the `flags` parameter (see
  CborPrettyFlags for more information).

  If no error ocurred, this function advances `value` to the next element.
  Often, concatenating the text representation of multiple elements can be
  done by appending a comma to the output stream in between calls to this
  function.

  The `streamFunction` function will be called with the `token` value as the
  first parameter and a printf-style format string as the second, with a variable
  number of further parameters.

  sa: cbor_value_to_pretty(), cbor_value_to_json_advance()

  </details>

  **C implementation:** [cborpretty.c:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty.c&lang=en#line-578)

  Source: [cborpretty.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty.c&lang=en#line-558) · [cbor.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-706) · [LMX adapter: document.lm2:15584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15584)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2074081b3bf81f81).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:706 (tinycbor: cbor_value_to_pretty_stream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-706) · [LMX adapter: document.lm2:15584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15584)

- [`document\binary\cmp_object_as_bin`](../../docs/core_catalog/bindings/document.lm2#L2301)

  **Call shape [`cmp_object_as_bin`](../../docs/core_catalog/bindings/document.lm2#L2301):**

  ```lm2
  document\binary\cmp\cmp_object_as_bin(input_obj input_size)
  ```

  **C implementation:** [cmp.c:3455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3455)

  Source: [cmp.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-545) · [LMX adapter: document.lm2:2288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2288)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3f4e9f8a777e8c8f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:545 (cmp: cmp_object_as_bin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-545) · [LMX adapter: document.lm2:2288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2288)

- [`document\binary\cmp_object_as_ext`](../../docs/core_catalog/bindings/document.lm2#L2246)

  **Call shape [`cmp_object_as_ext`](../../docs/core_catalog/bindings/document.lm2#L2246):**

  ```lm2
  document\binary\cmp\cmp_object_as_ext(input_obj input_type input_size)
  ```

  **C implementation:** [cmp.c:3491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3491)

  Source: [cmp.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-548) · [LMX adapter: document.lm2:2237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2237)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_099616cade140962).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:548 (cmp: cmp_object_as_ext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-548) · [LMX adapter: document.lm2:2237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2237)

- [`document\binary\cmp_object_as_str`](../../docs/core_catalog/bindings/document.lm2#L2313)

  **Call shape [`cmp_object_as_str`](../../docs/core_catalog/bindings/document.lm2#L2313):**

  ```lm2
  document\binary\cmp\cmp_object_as_str(input_obj input_size)
  ```

  **C implementation:** [cmp.c:3442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3442)

  Source: [cmp.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-544) · [LMX adapter: document.lm2:2288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2288)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_fa39518565586329).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:544 (cmp: cmp_object_as_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-544) · [LMX adapter: document.lm2:2288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2288)

- [`document\binary\cmp_object_is_bin`](../../docs/core_catalog/bindings/document.lm2#L2428)

  **Call shape [`cmp_object_is_bin`](../../docs/core_catalog/bindings/document.lm2#L2428):**

  ```lm2
  document\binary\cmp\cmp_object_is_bin(input_obj)
  ```

  **C implementation:** [cmp.c:3174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3174)

  Source: [cmp.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-526) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_f72b4aa6c9a1cfce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:526 (cmp: cmp_object_is_bin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-526) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

- [`document\binary\cmp_object_is_ext`](../../docs/core_catalog/bindings/document.lm2#L2448)

  **Call shape [`cmp_object_is_ext`](../../docs/core_catalog/bindings/document.lm2#L2448):**

  ```lm2
  document\binary\cmp\cmp_object_is_ext(input_obj)
  ```

  **C implementation:** [cmp.c:3207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3207)

  Source: [cmp.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-529) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_01aefe347850432f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:529 (cmp: cmp_object_is_ext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-529) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

- [`document\binary\cmp_object_is_str`](../../docs/core_catalog/bindings/document.lm2#L2494)

  **Call shape [`cmp_object_is_str`](../../docs/core_catalog/bindings/document.lm2#L2494):**

  ```lm2
  document\binary\cmp\cmp_object_is_str(input_obj)
  ```

  **C implementation:** [cmp.c:3162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3162)

  Source: [cmp.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-525) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1ac5dff37f26a81e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:525 (cmp: cmp_object_is_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-525) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

- [`document\binary\cmp_object_to_bin`](../../docs/core_catalog/bindings/document.lm2#L1330)

  **Call shape [`cmp_object_to_bin`](../../docs/core_catalog/bindings/document.lm2#L1330):**

  ```lm2
  document\binary\cmp\cmp_object_to_bin(input_ctx input_obj input_data input_buf_size)
  ```

  **C implementation:** [cmp.c:3536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3536)

  Source: [cmp.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-551) · [LMX adapter: document.lm2:1318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1318)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_e546ee344773b4e7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:551 (cmp: cmp_object_to_bin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-551) · [LMX adapter: document.lm2:1318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1318)

- [`document\binary\cmp_object_to_str`](../../docs/core_catalog/bindings/document.lm2#L1347)

  **Call shape [`cmp_object_to_str`](../../docs/core_catalog/bindings/document.lm2#L1347):**

  ```lm2
  document\binary\cmp\cmp_object_to_str(input_ctx input_obj input_data input_buf_size)
  ```

  **C implementation:** [cmp.c:3509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3509)

  Source: [cmp.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-550) · [LMX adapter: document.lm2:1335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1335)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_052002edec359ef7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:550 (cmp: cmp_object_to_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-550) · [LMX adapter: document.lm2:1335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1335)

- [`document\binary\mpack_tag_bin`](../../docs/core_catalog/bindings/document.lm2#L2972)

  **Call shape [`mpack_tag_bin`](../../docs/core_catalog/bindings/document.lm2#L2972):**

  ```lm2
  document\binary\mpack\mpack_tag_bin(input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to mpack_tag_make_bin().

  </details>

  **Implementation in header:** [mpack-common.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-821) · [LMX adapter: document.lm2:2967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2967)

  Source: [mpack-common.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-820) · [LMX adapter: document.lm2:2967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2967) · [mpack-common.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-821) · [LMX adapter: document.lm2:2967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2967)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_45a6f9a1a3683af5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:821 (mpack: mpack_tag_bin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-821) · [LMX adapter: document.lm2:2967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2967)

- [`document\binary\mpack_tag_bin_length`](../../docs/core_catalog/bindings/document.lm2#L6854)

  Gets the length in bytes of a bin-type tag.

  **Call shape [`mpack_tag_bin_length`](../../docs/core_catalog/bindings/document.lm2#L6854):**

  ```lm2
  document\binary\mpack\mpack_tag_bin_length(input_tag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This asserts that the type in the tag is `mpack_type_bin`. (No check is
  performed if MPACK_DEBUG is not set.)

  see: mpack_type_bin

  </details>

  **Implementation in header:** [mpack-common.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-575) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842)

  Source: [mpack-common.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-567) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842) · [mpack-common.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-575) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ddda060de90c8e35).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:575 (mpack: mpack_tag_bin_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-575) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842)

- [`document\binary\mpack_tag_bytes`](../../docs/core_catalog/bindings/document.lm2#L6860)

  Gets the length in bytes of a str-, bin- or ext-type tag.

  **Call shape [`mpack_tag_bytes`](../../docs/core_catalog/bindings/document.lm2#L6860):**

  ```lm2
  document\binary\mpack\mpack_tag_bytes(input_tag)
  ```

  <a id="worked-capi_11dc1d7811d71460"></a>
  **LMX example · `mpack_tag_bytes`**

  Compare the result of `mpack_tag_bytes` with a threshold of 16, including the boundary.

  ```lm2
  uint32_t: measured := document\binary\mpack\mpack_tag_bytes(tag)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  This asserts that the type in the tag is `mpack_type_str`, @ref
  mpack_type_bin or `mpack_type_ext`. (No check is performed if MPACK_DEBUG
  is not set.)

  see: mpack_type_str
  see: mpack_type_bin
  see: mpack_type_ext

  </details>

  **Implementation in header:** [mpack-common.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-623) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842)

  Source: [mpack-common.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-612) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842) · [mpack-common.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-623) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_11dc1d7811d71460).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:623 (mpack: mpack_tag_bytes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-623) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842)

- [`document\binary\mpack_tag_ext`](../../docs/core_catalog/bindings/document.lm2#L3113)

  **Call shape [`mpack_tag_ext`](../../docs/core_catalog/bindings/document.lm2#L3113):**

  ```lm2
  document\binary\mpack\mpack_tag_ext(input_exttype input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to mpack_tag_make_ext().

  </details>

  **Implementation in header:** [mpack-common.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-827) · [LMX adapter: document.lm2:3106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3106)

  Source: [mpack-common.h:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-826) · [LMX adapter: document.lm2:3106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3106) · [mpack-common.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-827) · [LMX adapter: document.lm2:3106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3106)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cc52c2d0211f2529).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:827 (mpack: mpack_tag_ext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-827) · [LMX adapter: document.lm2:3106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3106)

- [`document\binary\mpack_tag_ext_exttype`](../../docs/core_catalog/bindings/document.lm2#L6818)

  Gets the extension type (exttype) of an ext-type tag.

  **Call shape [`mpack_tag_ext_exttype`](../../docs/core_catalog/bindings/document.lm2#L6818):**

  ```lm2
  document\binary\mpack\mpack_tag_ext_exttype(input_tag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This asserts that the type in the tag is `mpack_type_ext`. (No check is
  performed if MPACK_DEBUG is not set.)

  note: This requires `MPACK_EXTENSIONS`.

  see: mpack_type_ext

  </details>

  **Implementation in header:** [mpack-common.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-606) · [LMX adapter: document.lm2:6812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6812)

  Source: [mpack-common.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-596) · [LMX adapter: document.lm2:6812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6812) · [mpack-common.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-606) · [LMX adapter: document.lm2:6812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6812)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_45c40b305d178bf6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:606 (mpack: mpack_tag_ext_exttype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-606) · [LMX adapter: document.lm2:6812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6812)

- [`document\binary\mpack_tag_ext_length`](../../docs/core_catalog/bindings/document.lm2#L6866)

  Gets the length in bytes of an ext-type tag.

  **Call shape [`mpack_tag_ext_length`](../../docs/core_catalog/bindings/document.lm2#L6866):**

  ```lm2
  document\binary\mpack\mpack_tag_ext_length(input_tag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This asserts that the type in the tag is `mpack_type_ext`. (No check is
  performed if MPACK_DEBUG is not set.)

  note: This requires `MPACK_EXTENSIONS`.

  see: mpack_type_ext

  </details>

  **Implementation in header:** [mpack-common.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-591) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842)

  Source: [mpack-common.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-581) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842) · [mpack-common.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-591) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b413c11326296a00).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:591 (mpack: mpack_tag_ext_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-591) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842)

- [`document\binary\mpack_tag_make_bin`](../../docs/core_catalog/bindings/document.lm2#L7173)

  Generates a bin tag.

  **Call shape [`mpack_tag_make_bin`](../../docs/core_catalog/bindings/document.lm2#L7173):**

  ```lm2
  document\binary\mpack\mpack_tag_make_bin(input_length)
  ```

  **Implementation in header:** [mpack-common.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-398) · [LMX adapter: document.lm2:7167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7167)

  Source: [mpack-common.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-397) · [LMX adapter: document.lm2:7167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7167) · [mpack-common.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-398) · [LMX adapter: document.lm2:7167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7167)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6fa76d440c8a4648).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:398 (mpack: mpack_tag_make_bin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-398) · [LMX adapter: document.lm2:7167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7167)

- [`document\binary\mpack_tag_make_ext`](../../docs/core_catalog/bindings/document.lm2#L3126)

  Generates an ext tag.

  **Call shape [`mpack_tag_make_ext`](../../docs/core_catalog/bindings/document.lm2#L3126):**

  ```lm2
  document\binary\mpack\mpack_tag_make_ext(input_exttype input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This requires `MPACK_EXTENSIONS`.

  </details>

  **Implementation in header:** [mpack-common.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-411) · [LMX adapter: document.lm2:3118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3118)

  Source: [mpack-common.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-406) · [LMX adapter: document.lm2:3118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3118) · [mpack-common.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-411) · [LMX adapter: document.lm2:3118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3118)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e42ccc50ac8d0c5c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:411 (mpack: mpack_tag_make_ext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-411) · [LMX adapter: document.lm2:3118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3118)

- [`document\binary\mpack_tag_make_str`](../../docs/core_catalog/bindings/document.lm2#L7179)

  Generates a str tag.

  **Call shape [`mpack_tag_make_str`](../../docs/core_catalog/bindings/document.lm2#L7179):**

  ```lm2
  document\binary\mpack\mpack_tag_make_str(input_length)
  ```

  **Implementation in header:** [mpack-common.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-390) · [LMX adapter: document.lm2:7167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7167)

  Source: [mpack-common.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-389) · [LMX adapter: document.lm2:7167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7167) · [mpack-common.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-390) · [LMX adapter: document.lm2:7167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7167)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9e5a20e66dc63617).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:390 (mpack: mpack_tag_make_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-390) · [LMX adapter: document.lm2:7167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7167)

- [`document\binary\mpack_tag_str`](../../docs/core_catalog/bindings/document.lm2#L2977)

  **Call shape [`mpack_tag_str`](../../docs/core_catalog/bindings/document.lm2#L2977):**

  ```lm2
  document\binary\mpack\mpack_tag_str(input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to mpack_tag_make_str().

  </details>

  **Implementation in header:** [mpack-common.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-816) · [LMX adapter: document.lm2:2967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2967)

  Source: [mpack-common.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-815) · [LMX adapter: document.lm2:2967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2967) · [mpack-common.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-816) · [LMX adapter: document.lm2:2967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2967)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_28f0124a4cd12f88).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:816 (mpack: mpack_tag_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-816) · [LMX adapter: document.lm2:2967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2967)

- [`document\binary\mpack_tag_str_length`](../../docs/core_catalog/bindings/document.lm2#L6878)

  Gets the length in bytes of a str-type tag.

  **Call shape [`mpack_tag_str_length`](../../docs/core_catalog/bindings/document.lm2#L6878):**

  ```lm2
  document\binary\mpack\mpack_tag_str_length(input_tag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This asserts that the type in the tag is `mpack_type_str`. (No check is
  performed if MPACK_DEBUG is not set.)

  see: mpack_type_str

  </details>

  **Implementation in header:** [mpack-common.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-562) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842)

  Source: [mpack-common.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-554) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842) · [mpack-common.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-562) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_525e780db4f15c6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:562 (mpack: mpack_tag_str_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-562) · [LMX adapter: document.lm2:6842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6842)

- [`document\binary\mpack_type_to_string`](../../docs/core_catalog/bindings/document.lm2#L6365)

  Converts an MPack type to a string. This function returns an empty string when MPACK_DEBUG is not set.

  **Call shape [`mpack_type_to_string`](../../docs/core_catalog/bindings/document.lm2#L6365):**

  ```lm2
  document\binary\mpack\mpack_type_to_string(input_type)
  ```

  **C implementation:** [mpack-common.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-52)

  Source: [mpack-common.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-210) · [LMX adapter: document.lm2:6359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6359) · [mpack-common.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-214) · [LMX adapter: document.lm2:6359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6359)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fc0210441f572c98).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:214 (mpack: mpack_type_to_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-214) · [LMX adapter: document.lm2:6359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6359)

### Types, tags and empty values

| Arguments | Meaning and use |
| --- | --- |
| `it`, `ctx`, `tree`, `pUOutBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `obj`, `value`, `it`, `tag` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `buffer`, `buffer_size`, `out` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |
| `data`, `uValue`, `prefix`, `prefix_size`, `limit`, `flags` | Text/bytes and their type, extension code or semantic tag. Flags and limits select representation and the permitted range. |

- [`document\binary\UsefulBuf_IsEmpty`](../../docs/core_catalog/bindings/document.lm2#L8882)

  Check if a `UsefulBuf` is empty or not.

  **Result:** 1 if it is empty, 0 if not.

  An "empty" `UsefulBuf` is one that has a value and can be
  considered to be set, but that value is of zero length.  It is
  empty when `len` is zero. It doesn't matter what the `ptr` is.

  Many uses will not need to clearly distinguish a `NULL` @ref
  UsefulBuf from an empty one and can have the `ptr` `NULL` and the

  **Call shape [`UsefulBuf_IsEmpty`](../../docs/core_catalog/bindings/document.lm2#L8882):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsEmpty(input_UB)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  len 0.  However if a use of `UsefulBuf` needs to make a
  distinction then `ptr` should not be `NULL` when the @ref
  UsefulBuf is considered empty, but not `NULL.`

  </details>

  **Implementation in header:** [UsefulBuf.h:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1794) · [LMX adapter: document.lm2:8872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8872)

  Source: [UsefulBuf.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-355) · [LMX adapter: document.lm2:8872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8872) · [UsefulBuf.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-372) · [LMX adapter: document.lm2:8872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8872)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_240580e68d9c26ab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:372 (qcbor: UsefulBuf_IsEmpty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-372) · [LMX adapter: document.lm2:8872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8872)

- [`document\binary\UsefulBuf_IsEmptyC`](../../docs/core_catalog/bindings/document.lm2#L8853)

  Check if a `UsefulBufC` is empty or not.

  **Result:** 1 if it is empty, 0 if not.

  **Call shape [`UsefulBuf_IsEmptyC`](../../docs/core_catalog/bindings/document.lm2#L8853):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsEmptyC(input_UB)
  ```

  **Implementation in header:** [UsefulBuf.h:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1800) · [LMX adapter: document.lm2:8846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8846)

  Source: [UsefulBuf.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-375) · [LMX adapter: document.lm2:8846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8846) · [UsefulBuf.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-382) · [LMX adapter: document.lm2:8846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8846)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e14c215edcdfe043).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:382 (qcbor: UsefulBuf_IsEmptyC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-382) · [LMX adapter: document.lm2:8846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8846)

- [`document\binary\UsefulBuf_IsNULL`](../../docs/core_catalog/bindings/document.lm2#L8889)

  Check if a `UsefulBuf` is `NULLUsefulBuf` or not.

  **Result:** 1 if it is `NULLUsefulBuf`, 0 if not.

  **Call shape [`UsefulBuf_IsNULL`](../../docs/core_catalog/bindings/document.lm2#L8889):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsNULL(input_UB)
  ```

  **Implementation in header:** [UsefulBuf.h:1782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1782) · [LMX adapter: document.lm2:8872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8872)

  Source: [UsefulBuf.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-335) · [LMX adapter: document.lm2:8872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8872) · [UsefulBuf.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-342) · [LMX adapter: document.lm2:8872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8872)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ff1bab28f9e7be11).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:342 (qcbor: UsefulBuf_IsNULL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-342) · [LMX adapter: document.lm2:8872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8872)

- [`document\binary\UsefulBuf_IsNULLC`](../../docs/core_catalog/bindings/document.lm2#L8860)

  Check if a `UsefulBufC` is `NULLUsefulBufC` or not.

  **Result:** 1 if it is `NULLUsefulBufC`, 0 if not.

  **Call shape [`UsefulBuf_IsNULLC`](../../docs/core_catalog/bindings/document.lm2#L8860):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsNULLC(input_UB)
  ```

  **Implementation in header:** [UsefulBuf.h:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1788) · [LMX adapter: document.lm2:8846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8846)

  Source: [UsefulBuf.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-345) · [LMX adapter: document.lm2:8846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8846) · [UsefulBuf.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-352) · [LMX adapter: document.lm2:8846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8846)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c1c0284a609bdf33).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:352 (qcbor: UsefulBuf_IsNULLC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-352) · [LMX adapter: document.lm2:8846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8846)

- [`document\binary\UsefulBuf_IsNULLOrEmpty`](../../docs/core_catalog/bindings/document.lm2#L8896)

  Check if a `UsefulBuf` is `NULLUsefulBuf` or empty.

  **Result:** 1 if it is either `NULLUsefulBuf` or empty, 0 if not.

  **Call shape [`UsefulBuf_IsNULLOrEmpty`](../../docs/core_catalog/bindings/document.lm2#L8896):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsNULLOrEmpty(input_UB)
  ```

  **Implementation in header:** [UsefulBuf.h:1806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1806) · [LMX adapter: document.lm2:8872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8872)

  Source: [UsefulBuf.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-385) · [LMX adapter: document.lm2:8872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8872) · [UsefulBuf.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-392) · [LMX adapter: document.lm2:8872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8872)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d8e717f5f0a78fda).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:392 (qcbor: UsefulBuf_IsNULLOrEmpty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-392) · [LMX adapter: document.lm2:8872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8872)

- [`document\binary\UsefulBuf_IsNULLOrEmptyC`](../../docs/core_catalog/bindings/document.lm2#L8867)

  Check if a `UsefulBufC` is `NULLUsefulBufC` or empty.

  **Result:** 1 if it is either `NULLUsefulBufC` or empty, 0 if not.

  **Call shape [`UsefulBuf_IsNULLOrEmptyC`](../../docs/core_catalog/bindings/document.lm2#L8867):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsNULLOrEmptyC(input_UB)
  ```

  **Implementation in header:** [UsefulBuf.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1812) · [LMX adapter: document.lm2:8846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8846)

  Source: [UsefulBuf.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-395) · [LMX adapter: document.lm2:8846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8846) · [UsefulBuf.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-402) · [LMX adapter: document.lm2:8846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8846)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_4958fcbcba68b184).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:402 (qcbor: UsefulBuf_IsNULLOrEmptyC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-402) · [LMX adapter: document.lm2:8846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8846)

- [`document\binary\UsefulBuf_IsValue`](../../docs/core_catalog/bindings/document.lm2#L9161)

  Find first byte that is not a particular byte value.

  **Result:** Offset of first byte that isn't `uValue` or

  **Call shape [`UsefulBuf_IsValue`](../../docs/core_catalog/bindings/document.lm2#L9161):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsValue(input_UB input_uValue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SIZE_MAX if all bytes are `uValue.`

  Note that unlike most comparison functions, 0
  does not indicate a successful comparison, so the
  test for match is:

  UsefulBuf_IsValue(...) == SIZE_MAX

  If `UB` is null or empty, there is no match
  and 0 is returned.

  Public function -- see UsefulBuf.h

  </details>

  **C implementation:** [UsefulBuf.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-113)

  Source: [UsefulBuf.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-110) · [UsefulBuf.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-629) · [LMX adapter: document.lm2:9152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9152)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_740c9239e8013182).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:647 (qcbor: UsefulBuf_IsValue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-647) · [LMX adapter: document.lm2:9152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-9152)

- [`document\binary\UsefulOutBuf_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L14560)

  Returns 1 if buffer given to UsefulOutBuf_Init() was `NULL.`

  **Result:** 1 if buffer given to UsefulOutBuf_Init() was `NULL.`

  Giving a `NULL` output buffer to UsefulOutBuf_Init() is used when
  just calculating the length of the encoded data.

  **Call shape [`UsefulOutBuf_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L14560):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_IsBufferNULL(input_pUOutBuf)
  ```

  **Implementation in header:** [UsefulBuf.h:2260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2260) · [LMX adapter: document.lm2:14534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14534)

  Source: [UsefulBuf.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1301) · [LMX adapter: document.lm2:14534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14534) · [UsefulBuf.h:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1311) · [LMX adapter: document.lm2:14534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14534)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_18ecc524cbac5131).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: UsefulBuf.h:1311 (qcbor: UsefulOutBuf_IsBufferNULL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1311) · [LMX adapter: document.lm2:14534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-14534)

- [`document\binary\cbor_value_at_end`](../../docs/core_catalog/bindings/document.lm2#L16443)

  **Call shape [`cbor_value_at_end`](../../docs/core_catalog/bindings/document.lm2#L16443):**

  ```lm2
  document\binary\tinycbor\cbor_value_at_end(input_it)
  ```

  **Implementation in header:** [cbor.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-360) · [LMX adapter: document.lm2:16438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16438)

  Source: [cbor.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-360) · [LMX adapter: document.lm2:16438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16438)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_1af0653482f65322).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:360 (tinycbor: cbor_value_at_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-360) · [LMX adapter: document.lm2:16438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16438)

- [`document\binary\cbor_value_is_length_known`](../../docs/core_catalog/bindings/document.lm2#L16506)

  **Call shape [`cbor_value_is_length_known`](../../docs/core_catalog/bindings/document.lm2#L16506):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_length_known(input_value)
  ```

  **Implementation in header:** [cbor.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-453) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  Source: [cbor.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-453) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_c1957140e474c03a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:453 (tinycbor: cbor_value_is_length_known)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-453) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

- [`document\binary\cbor_value_is_null`](../../docs/core_catalog/bindings/document.lm2#L16522)

  Null & undefined type

  **Call shape [`cbor_value_is_null`](../../docs/core_catalog/bindings/document.lm2#L16522):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_null(input_value)
  ```

  **Implementation in header:** [cbor.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-385) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  Source: [cbor.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-384) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461) · [cbor.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-385) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_af63011461e99dd4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:385 (tinycbor: cbor_value_is_null)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-385) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

- [`document\binary\cbor_value_is_simple_type`](../../docs/core_catalog/bindings/document.lm2#L16528)

  Simple types

  **Call shape [`cbor_value_is_simple_type`](../../docs/core_catalog/bindings/document.lm2#L16528):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_simple_type(input_value)
  ```

  **Implementation in header:** [cbor.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-401) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  Source: [cbor.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-400) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461) · [cbor.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-401) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_ebcbf7e0173784de).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:401 (tinycbor: cbor_value_is_simple_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-401) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

- [`document\binary\cbor_value_is_tag`](../../docs/core_catalog/bindings/document.lm2#L16534)

  Tags

  **Call shape [`cbor_value_is_tag`](../../docs/core_catalog/bindings/document.lm2#L16534):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_tag(input_value)
  ```

  **Implementation in header:** [cbor.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-457) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  Source: [cbor.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-456) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461) · [cbor.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-457) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_71b4abcc695ccfdd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:457 (tinycbor: cbor_value_is_tag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-457) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

- [`document\binary\cbor_value_is_undefined`](../../docs/core_catalog/bindings/document.lm2#L16544)

  **Call shape [`cbor_value_is_undefined`](../../docs/core_catalog/bindings/document.lm2#L16544):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_undefined(input_value)
  ```

  **Implementation in header:** [cbor.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-387) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  Source: [cbor.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-387) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_c9809536c609ebe4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:387 (tinycbor: cbor_value_is_undefined)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-387) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

- [`document\binary\cbor_value_is_valid`](../../docs/core_catalog/bindings/document.lm2#L16554)

  **Call shape [`cbor_value_is_valid`](../../docs/core_catalog/bindings/document.lm2#L16554):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_valid(input_value)
  ```

  **Implementation in header:** [cbor.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-379) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  Source: [cbor.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-379) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_e5d715e8e5b394f8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:379 (tinycbor: cbor_value_is_valid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-379) · [LMX adapter: document.lm2:16461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16461)

- [`document\binary\cbor_value_reparse`](../../docs/core_catalog/bindings/document.lm2#L16381)

  const uint8_t *cbor_value_get_next_byte(const CborValue *it)

  **Call shape [`cbor_value_reparse`](../../docs/core_catalog/bindings/document.lm2#L16381):**

  ```lm2
  document\binary\tinycbor\cbor_value_reparse(input_it)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns a pointer to the next byte that would be decoded if this CborValue
  object were advanced.

  This function is useful if cbor_value_at_end() returns true for the
  outermost CborValue: the pointer returned is the first byte of the data
  remaining in the buffer, if any. Code can decide whether to begin decoding a
  new CBOR data stream from this point, or parse some other data appended to
  the same buffer.

  This function may be used even after a parsing error. If that occurred,
  then this function returns a pointer to where the parsing error occurred.
  Note that the error recovery is not precise and the pointer may not indicate
  the exact byte containing bad data.

  This function makes sense only when using a linear buffer (that is, when the
  parser is initialize by cbor_parser_init()). If using an external source,
  this function may return garbage; instead, consult the external source itself
  to find out more details about the presence of more data.

  sa: cbor_value_at_end()

  </details>

  **C implementation:** [cborparser.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-397)

  Source: [cborparser.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-372) · [cbor.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-364) · [LMX adapter: document.lm2:16359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16359)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_fe7dea9d4c6a1870).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:364 (tinycbor: cbor_value_reparse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-364) · [LMX adapter: document.lm2:16359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16359)

- [`document\binary\cbor_value_skip_tag`](../../docs/core_catalog/bindings/document.lm2#L16388)

  Advances the CBOR value `it` until it no longer points to a tag. If `it` is already not pointing to a tag, then this function returns it unchanged.

  **Call shape [`cbor_value_skip_tag`](../../docs/core_catalog/bindings/document.lm2#L16388):**

  ```lm2
  document\binary\tinycbor\cbor_value_skip_tag(input_it)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function does not run in constant time: it will run on O(n) for n being
  the number of tags. It does use constant memory (O(1) memory requirements).

  sa: cbor_value_advance_fixed(), cbor_value_advance()

  </details>

  **C implementation:** [cborparser.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-542)

  Source: [cborparser.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-533) · [cbor.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-465) · [LMX adapter: document.lm2:16359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16359)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_87b6c7149ae690cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:465 (tinycbor: cbor_value_skip_tag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-465) · [LMX adapter: document.lm2:16359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16359)

- [`document\binary\cbor_value_to_pretty`](../../docs/core_catalog/bindings/document.lm2#L15961)

  **Call shape [`cbor_value_to_pretty`](../../docs/core_catalog/bindings/document.lm2#L15961):**

  ```lm2
  document\binary\tinycbor\cbor_value_to_pretty(input_out input_value)
  ```

  **Implementation in header:** [cbor.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-712) · [LMX adapter: document.lm2:15954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15954)

  Source: [cbor.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-712) · [LMX adapter: document.lm2:15954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15954)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_49b1d2618442d29d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:712 (tinycbor: cbor_value_to_pretty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-712) · [LMX adapter: document.lm2:15954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15954)

- [`document\binary\cbor_value_validate`](../../docs/core_catalog/bindings/document.lm2#L16321)

  Performs a full validation, controlled by the `flags` options, of the CBOR stream pointed by `it` and returns the error it found. If no error was found, it returns CborNoError and the application can iterate over the items with certainty that no errors will appear during parsing.

  **Call shape [`cbor_value_validate`](../../docs/core_catalog/bindings/document.lm2#L16321):**

  ```lm2
  document\binary\tinycbor\cbor_value_validate(input_it input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `flags` is CborValidateBasic, the result should be the same as
  cbor_value_validate_basic().

  This function has the same timing and memory requirements as
  cbor_value_advance() and cbor_value_validate_basic().

  sa: CborValidationFlags, cbor_value_validate_basic(), cbor_value_advance()

  </details>

  **C implementation:** [cborvalidation.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborvalidation.c&lang=en#line-640)

  Source: [cborvalidation.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborvalidation.c&lang=en#line-626) · [cbor.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-680) · [LMX adapter: document.lm2:16311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16311)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_d1d1b3736292a29c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:680 (tinycbor: cbor_value_validate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-680) · [LMX adapter: document.lm2:16311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16311)

- [`document\binary\cbor_value_validate_basic`](../../docs/core_catalog/bindings/document.lm2#L16425)

  Performs a basic validation of the CBOR stream pointed by `it` and returns the error it found. If no error was found, it returns CborNoError and the application can iterate over the items with certainty that no other errors will appear during parsing.

  **Call shape [`cbor_value_validate_basic`](../../docs/core_catalog/bindings/document.lm2#L16425):**

  ```lm2
  document\binary\tinycbor\cbor_value_validate_basic(input_it)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A basic validation checks for:
  - absence of undefined additional information bytes;
  - well-formedness of all numbers, lengths, and simple values;
  - string contents match reported sizes;
  - arrays and maps contain the number of elements they are reported to have;

  For further checks, see cbor_value_validate().

  This function has the same timing and memory requirements as
  cbor_value_advance().

  sa: cbor_value_validate(), cbor_value_advance()

  </details>

  **C implementation:** [cborparser.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-433)

  Source: [cborparser.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-414) · [cbor.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-358) · [LMX adapter: document.lm2:16417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16417)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_f6842a0b06e031f2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cbor.h:358 (tinycbor: cbor_value_validate_basic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-358) · [LMX adapter: document.lm2:16417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-16417)

- [`document\binary\cmp_object_as_char`](../../docs/core_catalog/bindings/document.lm2#L2232)

  **Call shape [`cmp_object_as_char`](../../docs/core_catalog/bindings/document.lm2#L2232):**

  ```lm2
  document\binary\cmp\cmp_object_as_char(input_obj input_c)
  ```

  **C implementation:** [cmp.c:3223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3223)

  Source: [cmp.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-531) · [LMX adapter: document.lm2:2224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2224)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_b55fc75e15ec4e10).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:531 (cmp: cmp_object_as_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-531) · [LMX adapter: document.lm2:2224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2224)

- [`document\binary\cmp_object_as_long`](../../docs/core_catalog/bindings/document.lm2#L2212)

  **Call shape [`cmp_object_as_long`](../../docs/core_catalog/bindings/document.lm2#L2212):**

  ```lm2
  document\binary\cmp\cmp_object_as_long(input_obj input_d)
  ```

  **C implementation:** [cmp.c:3301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3301)

  Source: [cmp.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-534) · [LMX adapter: document.lm2:2204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2204)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_0fc31368ad0faa54).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:534 (cmp: cmp_object_as_long)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-534) · [LMX adapter: document.lm2:2204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2204)

- [`document\binary\cmp_object_as_short`](../../docs/core_catalog/bindings/document.lm2#L2186)

  **Call shape [`cmp_object_as_short`](../../docs/core_catalog/bindings/document.lm2#L2186):**

  ```lm2
  document\binary\cmp\cmp_object_as_short(input_obj input_s)
  ```

  **C implementation:** [cmp.c:3243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3243)

  Source: [cmp.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-532) · [LMX adapter: document.lm2:2178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2178)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d654b1afb8f02b91).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:532 (cmp: cmp_object_as_short)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-532) · [LMX adapter: document.lm2:2178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2178)

- [`document\binary\cmp_object_as_uchar`](../../docs/core_catalog/bindings/document.lm2#L2346)

  **Call shape [`cmp_object_as_uchar`](../../docs/core_catalog/bindings/document.lm2#L2346):**

  ```lm2
  document\binary\cmp\cmp_object_as_uchar(input_obj input_c)
  ```

  **C implementation:** [cmp.c:3343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3343)

  Source: [cmp.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-536) · [LMX adapter: document.lm2:2338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2338)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3007fc834a02c3ff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:536 (cmp: cmp_object_as_uchar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-536) · [LMX adapter: document.lm2:2338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2338)

- [`document\binary\cmp_object_as_ulong`](../../docs/core_catalog/bindings/document.lm2#L2333)

  **Call shape [`cmp_object_as_ulong`](../../docs/core_catalog/bindings/document.lm2#L2333):**

  ```lm2
  document\binary\cmp\cmp_object_as_ulong(input_obj input_u)
  ```

  **C implementation:** [cmp.c:3385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3385)

  Source: [cmp.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-539) · [LMX adapter: document.lm2:2318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2318)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_6d6babbc95cdf40b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:539 (cmp: cmp_object_as_ulong)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-539) · [LMX adapter: document.lm2:2318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2318)

- [`document\binary\cmp_object_as_ushort`](../../docs/core_catalog/bindings/document.lm2#L2271)

  **Call shape [`cmp_object_as_ushort`](../../docs/core_catalog/bindings/document.lm2#L2271):**

  ```lm2
  document\binary\cmp\cmp_object_as_ushort(input_obj input_s)
  ```

  **C implementation:** [cmp.c:3354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3354)

  Source: [cmp.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-537) · [LMX adapter: document.lm2:2263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2263)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_6a6599d19c1ae86e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:537 (cmp: cmp_object_as_ushort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-537) · [LMX adapter: document.lm2:2263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2263)

- [`document\binary\cmp_object_is_char`](../../docs/core_catalog/bindings/document.lm2#L2438)

  **Call shape [`cmp_object_is_char`](../../docs/core_catalog/bindings/document.lm2#L2438):**

  ```lm2
  document\binary\cmp\cmp_object_is_char(input_obj)
  ```

  **C implementation:** [cmp.c:3033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3033)

  Source: [cmp.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-511) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_ad8d08967e7cc141).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:511 (cmp: cmp_object_is_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-511) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

- [`document\binary\cmp_object_is_long`](../../docs/core_catalog/bindings/document.lm2#L2469)

  Inspect the type tag of an already decoded MessagePack object. The predicate accepts the signed integer encodings NEGATIVE_FIXNUM, SINT8, SINT16, SINT32 and SINT64. It does not read bytes from a stream or convert the stored value.

  **Result:** true for the five signed integer encodings listed above; false for every other type tag, including unsigned encodings.

  **C usage example:**

  ```c
  cmp_object_t object = {0};
  object.type = CMP_TYPE_SINT32;
  object.as.s32 = 42;
  bool is_signed = cmp_object_is_long(&object); /* true */
  ```

  Initialize all fields used by the example before reading them.

  **Call shape [`cmp_object_is_long`](../../docs/core_catalog/bindings/document.lm2#L2469):**

  ```lm2
  document\binary\cmp\cmp_object_is_long(input_obj)
  ```

  <a id="worked-capi_46221a274e9be8e1"></a>
  **LMX example · `cmp_object_is_long`**

  Record the answer from `cmp_object_is_long` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\binary\cmp\cmp_object_is_long(obj)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [cmp.c:3066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3066)

  Source: [cmp.c:3066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3066) · [cmp.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-514) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_46221a274e9be8e1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:514 (cmp: cmp_object_is_long)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-514) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

- [`document\binary\cmp_object_is_nil`](../../docs/core_catalog/bindings/document.lm2#L2479)

  **Call shape [`cmp_object_is_nil`](../../docs/core_catalog/bindings/document.lm2#L2479):**

  ```lm2
  document\binary\cmp\cmp_object_is_nil(input_obj)
  ```

  **C implementation:** [cmp.c:3148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3148)

  Source: [cmp.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-523) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_6a53fb22002fd686).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:523 (cmp: cmp_object_is_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-523) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

- [`document\binary\cmp_object_is_short`](../../docs/core_catalog/bindings/document.lm2#L2484)

  **Call shape [`cmp_object_is_short`](../../docs/core_catalog/bindings/document.lm2#L2484):**

  ```lm2
  document\binary\cmp\cmp_object_is_short(input_obj)
  ```

  **C implementation:** [cmp.c:3043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3043)

  Source: [cmp.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-512) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_b1f5869b26b1c635).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:512 (cmp: cmp_object_is_short)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-512) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

- [`document\binary\cmp_object_is_uchar`](../../docs/core_catalog/bindings/document.lm2#L2499)

  **Call shape [`cmp_object_is_uchar`](../../docs/core_catalog/bindings/document.lm2#L2499):**

  ```lm2
  document\binary\cmp\cmp_object_is_uchar(input_obj)
  ```

  **C implementation:** [cmp.c:3083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3083)

  Source: [cmp.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-516) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_7bba487c44e95017).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:516 (cmp: cmp_object_is_uchar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-516) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

- [`document\binary\cmp_object_is_ulong`](../../docs/core_catalog/bindings/document.lm2#L2514)

  **Call shape [`cmp_object_is_ulong`](../../docs/core_catalog/bindings/document.lm2#L2514):**

  ```lm2
  document\binary\cmp\cmp_object_is_ulong(input_obj)
  ```

  **C implementation:** [cmp.c:3117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3117)

  Source: [cmp.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-519) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_ff0157105cb8d1d3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:519 (cmp: cmp_object_is_ulong)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-519) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

- [`document\binary\cmp_object_is_ushort`](../../docs/core_catalog/bindings/document.lm2#L2519)

  **Call shape [`cmp_object_is_ushort`](../../docs/core_catalog/bindings/document.lm2#L2519):**

  ```lm2
  document\binary\cmp\cmp_object_is_ushort(input_obj)
  ```

  **C implementation:** [cmp.c:3093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3093)

  Source: [cmp.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-517) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d1e4a15e0b84f446).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:517 (cmp: cmp_object_is_ushort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-517) · [LMX adapter: document.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2418)

- [`document\binary\cmp_skip_object`](../../docs/core_catalog/bindings/document.lm2#L1263)

  Skips the next object from the backend. If that object is an array or map, this function will: - If `obj` is not `NULL`, fill in `obj` with that object - Set `ctx->error` to `SKIP_DEPTH_LIMIT_EXCEEDED_ERROR` - Return `false` Otherwise: - (Don't touch `obj`) - Return `true`

  **Call shape [`cmp_skip_object`](../../docs/core_catalog/bindings/document.lm2#L1263):**

  ```lm2
  document\binary\cmp\cmp_skip_object(input_ctx input_obj)
  ```

  **C implementation:** [cmp.c:2715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2715)

  Source: [cmp.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-326) · [LMX adapter: document.lm2:1244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1244) · [cmp.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-336) · [LMX adapter: document.lm2:1244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1244)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_5b63fc542c28038f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:336 (cmp: cmp_skip_object)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-336) · [LMX adapter: document.lm2:1244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1244)

- [`document\binary\cmp_skip_object_flat`](../../docs/core_catalog/bindings/document.lm2#L1274)

  This is similar to `cmp_skip_object`, except it tolerates flat arrays and maps. If when skipping such an array or map this function encounters another array/map, it will: - If `obj` is not `NULL`, fill in `obj` with that (nested) object - Set `ctx->error` to `SKIP_DEPTH_LIMIT_EXCEEDED_ERROR` - Return `false` Otherwise: - (Don't touch `obj`) - Return `true`

  **Call shape [`cmp_skip_object_flat`](../../docs/core_catalog/bindings/document.lm2#L1274):**

  ```lm2
  document\binary\cmp\cmp_skip_object_flat(input_ctx input_obj)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  WARNING: This can cause your application to spend an unbounded amount of
  time reading nested data structures.  Unless you completely trust
  the data source, you should use `cmp_skip_object`.

  </details>

  **C implementation:** [cmp.c:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2773)

  Source: [cmp.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-338) · [LMX adapter: document.lm2:1244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1244) · [cmp.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-353) · [LMX adapter: document.lm2:1244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1244)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_493d9dc6212d2306).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:353 (cmp: cmp_skip_object_flat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-353) · [LMX adapter: document.lm2:1244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1244)

- [`document\binary\cmp_skip_object_limit`](../../docs/core_catalog/bindings/document.lm2#L1290)

  WARNING: THIS FUNCTION IS DEPRECATED AND WILL BE REMOVED IN A FUTURE RELEASE

  **Call shape [`cmp_skip_object_limit`](../../docs/core_catalog/bindings/document.lm2#L1290):**

  ```lm2
  document\binary\cmp\cmp_skip_object_limit(input_ctx input_obj input_limit)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  There is no way to track depths across elements without allocation.  For
  example, an array constructed as: `[ [] [] [] [] [] [] [] [] [] [] ]`
  should be able to be skipped with `cmp_skip_object_limit(&cmp, &obj, 2)`.
  However, because we cannot track depth across the elements, there's no way
  to reset it after descending down into each element.

  This is similar to `cmp_skip_object`, except it tolerates up to `limit`
  levels of nesting.  For example, in order to skip an array that contains a
  map, call `cmp_skip_object_limit(ctx, &obj, 2)`.  Or in other words,
  `cmp_skip_object(ctx, &obj)` acts similarly to `cmp_skip_object_limit(ctx,
  &obj, 0)`

  Specifically, `limit` refers to depth, not breadth.  So in order to skip an
  array that contains two arrays that each contain 3 strings, you would call
  `cmp_skip_object_limit(ctx, &obj, 2).  In order to skip an array that
  contains 4 arrays that each contain 1 string, you would still call
  `cmp_skip_object_limit(ctx, &obj, 2).

  </details>

  **C implementation:** [cmp.c:2941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2941)

  Source: [cmp.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-365) · [LMX adapter: document.lm2:1279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1279) · [cmp.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-386) · [LMX adapter: document.lm2:1279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1279)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_9526864fafb9fcc2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:386 (cmp: cmp_skip_object_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-386) · [LMX adapter: document.lm2:1279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1279)

- [`document\binary\cmp_skip_object_no_limit`](../../docs/core_catalog/bindings/document.lm2#L2392)

  This is similar to `cmp_skip_object`, except it will continually skip nested data structures.

  **Call shape [`cmp_skip_object_no_limit`](../../docs/core_catalog/bindings/document.lm2#L2392):**

  ```lm2
  document\binary\cmp\cmp_skip_object_no_limit(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  WARNING: This can cause your application to spend an unbounded amount of
  time reading nested data structures.  Unless you completely trust
  the data source, you should use `cmp_skip_object`.

  </details>

  **C implementation:** [cmp.c:2864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2864)

  Source: [cmp.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-355) · [LMX adapter: document.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2378) · [cmp.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-363) · [LMX adapter: document.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2378)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_0db799b62e5aa7c1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: cmp.h:363 (cmp: cmp_skip_object_no_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-363) · [LMX adapter: document.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2378)

- [`document\binary\mpack_node`](../../docs/core_catalog/bindings/document.lm2#L5123)

  internal functions

  **Call shape [`mpack_node`](../../docs/core_catalog/bindings/document.lm2#L5123):**

  ```lm2
  document\binary\mpack\mpack_node(input_tree input_data)
  ```

  **Implementation in header:** [mpack-node.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-277) · [LMX adapter: document.lm2:5114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5114)

  Source: [mpack-node.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-275) · [LMX adapter: document.lm2:5114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5114) · [mpack-node.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-277) · [LMX adapter: document.lm2:5114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5114)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9ba97b3760a75dc0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:277 (mpack: mpack_node)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-277) · [LMX adapter: document.lm2:5114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5114)

- [`document\binary\mpack_tag_cmp`](../../docs/core_catalog/bindings/document.lm2#L6258)

  Compares two tags with an arbitrary fixed ordering. Returns 0 if the tags are equal, a negative integer if left comes before right, or a positive integer otherwise.

  **Call shape [`mpack_tag_cmp`](../../docs/core_catalog/bindings/document.lm2#L6258):**

  ```lm2
  document\binary\mpack\mpack_tag_cmp(input_left input_right)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: The ordering is not guaranteed to be preserved across MPack versions; do
  not rely on it in persistent data.

  warning: Floating point numbers are compared bit-for-bit, not using the language's
  operator==. This means that NaNs with matching representation will compare equal.
  This behaviour is up for debate; see comments in the definition of mpack_tag_cmp().

  See mpack_tag_equal() for more information on when tags are considered equal.

  </details>

  **C implementation:** [mpack-common.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-80)

  Source: [mpack-common.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-652) · [LMX adapter: document.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6250) · [mpack-common.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-666) · [LMX adapter: document.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6250)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_bbc083addf5f7e75).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:666 (mpack: mpack_tag_cmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-666) · [LMX adapter: document.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6250)

- [`document\binary\mpack_tag_debug_describe`](../../docs/core_catalog/bindings/document.lm2#L3486)

  Generates a debug string description of the given tag into the given buffer.

  **Call shape [`mpack_tag_debug_describe`](../../docs/core_catalog/bindings/document.lm2#L3486):**

  ```lm2
  document\binary\mpack\mpack_tag_debug_describe(input_tag input_buffer input_buffer_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is only available in debug mode, and only if stdio is available (since
  it uses snprintf().) It's strictly for debugging purposes.

  </details>

  **C implementation:** [mpack-common.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-345)

  Source: [mpack-common.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-701) · [LMX adapter: document.lm2:3477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3477) · [mpack-common.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-707) · [LMX adapter: document.lm2:3477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3477)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a667dfe9e86dceb4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:707 (mpack: mpack_tag_debug_describe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-707) · [LMX adapter: document.lm2:3477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3477)

- [`document\binary\mpack_tag_debug_pseudo_json`](../../docs/core_catalog/bindings/document.lm2#L3504)

  Generates a json-like debug description of the given tag into the given buffer.

  **Call shape [`mpack_tag_debug_pseudo_json`](../../docs/core_catalog/bindings/document.lm2#L3504):**

  ```lm2
  document\binary\mpack\mpack_tag_debug_pseudo_json(input_tag input_buffer input_buffer_size input_prefix input_prefix_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is only available in debug mode, and only if stdio is available (since
  it uses snprintf().) It's strictly for debugging purposes.

  The prefix is used to print the first few hexadecimal bytes of a bin or ext
  type. Pass NULL if not a bin or ext.

  </details>

  **C implementation:** [mpack-common.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-278)

  Source: [mpack-common.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-689) · [LMX adapter: document.lm2:3491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3491) · [mpack-common.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-698) · [LMX adapter: document.lm2:3491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3491)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cf9a7b54e64b30b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:698 (mpack: mpack_tag_debug_pseudo_json)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-698) · [LMX adapter: document.lm2:3491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3491)

- [`document\binary\mpack_tag_equal`](../../docs/core_catalog/bindings/document.lm2#L6270)

  Compares two tags for equality. Tags are considered equal if the types are compatible and the values (for non-compound types) are equal.

  **Call shape [`mpack_tag_equal`](../../docs/core_catalog/bindings/document.lm2#L6270):**

  ```lm2
  document\binary\mpack\mpack_tag_equal(input_left input_right)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The field width of variable-width fields is ignored (and in fact is not stored
  in a tag), and positive numbers in signed integers are considered equal to their
  unsigned counterparts. So for example the value 1 stored as a positive fixint
  is equal to the value 1 stored in a 64-bit unsigned integer field.

  The "extension type" of an extension object is considered part of the value
  and must match exactly.

  warning: Floating point numbers are compared bit-for-bit, not using the language's
  operator==. This means that NaNs with matching representation will compare equal.
  This behaviour is up for debate; see comments in the definition of mpack_tag_cmp().

  </details>

  **Implementation in header:** [mpack-common.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-684) · [LMX adapter: document.lm2:6262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6262)

  Source: [mpack-common.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-668) · [LMX adapter: document.lm2:6262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6262) · [mpack-common.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-684) · [LMX adapter: document.lm2:6262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6262)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8496173febf5ce3e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:684 (mpack: mpack_tag_equal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-684) · [LMX adapter: document.lm2:6262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6262)

- [`document\binary\mpack_tag_false`](../../docs/core_catalog/bindings/document.lm2#L6450)

  **Call shape [`mpack_tag_false`](../../docs/core_catalog/bindings/document.lm2#L6450):**

  ```lm2
  document\binary\mpack\mpack_tag_false()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to mpack_tag_make_false().

  </details>

  **Implementation in header:** [mpack-common.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-777) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445)

  Source: [mpack-common.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-776) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445) · [mpack-common.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-777) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_3e3b359fa1ff6edb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:777 (mpack: mpack_tag_false)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-777) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445)

- [`document\binary\mpack_tag_make_false`](../../docs/core_catalog/bindings/document.lm2#L6456)

  Generates a bool tag with value false.

  **Call shape [`mpack_tag_make_false`](../../docs/core_catalog/bindings/document.lm2#L6456):**

  ```lm2
  document\binary\mpack\mpack_tag_make_false()
  ```

  **Implementation in header:** [mpack-common.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-322) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445)

  Source: [mpack-common.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-321) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445) · [mpack-common.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-322) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_37ccd14beaa52601).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:322 (mpack: mpack_tag_make_false)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-322) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445)

- [`document\binary\mpack_tag_make_nil`](../../docs/core_catalog/bindings/document.lm2#L6462)

  Generates a nil tag.

  **Call shape [`mpack_tag_make_nil`](../../docs/core_catalog/bindings/document.lm2#L6462):**

  ```lm2
  document\binary\mpack\mpack_tag_make_nil()
  ```

  **Implementation in header:** [mpack-common.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-299) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445)

  Source: [mpack-common.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-298) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445) · [mpack-common.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-299) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c9bee7f0232b73dc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:299 (mpack: mpack_tag_make_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-299) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445)

- [`document\binary\mpack_tag_make_true`](../../docs/core_catalog/bindings/document.lm2#L6468)

  Generates a bool tag with value true.

  **Call shape [`mpack_tag_make_true`](../../docs/core_catalog/bindings/document.lm2#L6468):**

  ```lm2
  document\binary\mpack\mpack_tag_make_true()
  ```

  **Implementation in header:** [mpack-common.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-314) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445)

  Source: [mpack-common.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-313) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445) · [mpack-common.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-314) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7dff2d38203a9da4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:314 (mpack: mpack_tag_make_true)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-314) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445)

- [`document\binary\mpack_tag_nil`](../../docs/core_catalog/bindings/document.lm2#L6473)

  **Call shape [`mpack_tag_nil`](../../docs/core_catalog/bindings/document.lm2#L6473):**

  ```lm2
  document\binary\mpack\mpack_tag_nil()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to mpack_tag_make_nil().

  </details>

  **Implementation in header:** [mpack-common.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-762) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445)

  Source: [mpack-common.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-761) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445) · [mpack-common.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-762) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_697b1e7ee1fb1eb2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:762 (mpack: mpack_tag_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-762) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445)

- [`document\binary\mpack_tag_true`](../../docs/core_catalog/bindings/document.lm2#L6478)

  **Call shape [`mpack_tag_true`](../../docs/core_catalog/bindings/document.lm2#L6478):**

  ```lm2
  document\binary\mpack\mpack_tag_true()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to mpack_tag_make_true().

  </details>

  **Implementation in header:** [mpack-common.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-772) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445)

  Source: [mpack-common.h:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-771) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445) · [mpack-common.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-772) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_644e65908d26219e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:772 (mpack: mpack_tag_true)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-772) · [LMX adapter: document.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6445)

- [`document\binary\mpack_tag_type`](../../docs/core_catalog/bindings/document.lm2#L6828)

  Gets the type of a tag.

  **Call shape [`mpack_tag_type`](../../docs/core_catalog/bindings/document.lm2#L6828):**

  ```lm2
  document\binary\mpack\mpack_tag_type(input_tag)
  ```

  **Implementation in header:** [mpack-common.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-432) · [LMX adapter: document.lm2:6822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6822)

  Source: [mpack-common.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-429) · [LMX adapter: document.lm2:6822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6822) · [mpack-common.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-432) · [LMX adapter: document.lm2:6822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6822)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_36bb2744bc542fe2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:432 (mpack: mpack_tag_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-432) · [LMX adapter: document.lm2:6822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6822)

- [`document\binary\mpack_tree_missing_node`](../../docs/core_catalog/bindings/document.lm2#L6936)

  **Call shape [`mpack_tree_missing_node`](../../docs/core_catalog/bindings/document.lm2#L6936):**

  ```lm2
  document\binary\mpack\mpack_tree_missing_node(input_tree)
  ```

  **Implementation in header:** [mpack-node.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-292) · [LMX adapter: document.lm2:6931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6931)

  Source: [mpack-node.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-292) · [LMX adapter: document.lm2:6931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6931)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_40a8a008a7b13620).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:292 (mpack: mpack_tree_missing_node)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-292) · [LMX adapter: document.lm2:6931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6931)

- [`document\binary\mpack_tree_nil_node`](../../docs/core_catalog/bindings/document.lm2#L6941)

  **Call shape [`mpack_tree_nil_node`](../../docs/core_catalog/bindings/document.lm2#L6941):**

  ```lm2
  document\binary\mpack\mpack_tree_nil_node(input_tree)
  ```

  **Implementation in header:** [mpack-node.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-288) · [LMX adapter: document.lm2:6931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6931)

  Source: [mpack-node.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-288) · [LMX adapter: document.lm2:6931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6931)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_101e00d5a988acb0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:288 (mpack: mpack_tree_nil_node)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-288) · [LMX adapter: document.lm2:6931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6931)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
