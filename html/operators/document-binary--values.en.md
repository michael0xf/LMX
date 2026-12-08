# Types and values

Types and values — the CMP, MPack, QCBOR, SDL 3 and TinyCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L644) | Read and write MessagePack through caller-supplied I/O callbacks. |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L2566) | MessagePack readers, writers, tags and trees. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L15034) | Byte swapping for fixed-width numeric values. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L8297) | CBOR encoding and decoding with semantic tags. |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L15115) | A compact CBOR encoder and decoder with caller-supplied memory buffers and explicit error results. |

<a id="purpose-values"></a>
## Types and values

A value has a type and the corresponding payload. Inspect the type before reading a number, string or container size; a MessagePack array tag is distinct from the array contents.

### Numeric values and byte order

| Arguments | Meaning and use |
| --- | --- |
| `node`, `value`, `obj`, `tag` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `buffer`, `buffer_size` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |
| `num`, `d`, `arg1`, `i`, `x`, `b`, `f`, `u` | A scalar used to build a tag, or a number whose bytes are swapped. For SDL_Swap*, arg1 is the number itself, not an array address. |

- [`document\binary\Swap16`](../../docs/core_catalog/bindings/document.lm2#L15052)

  **Call shape [`SDL_Swap16`](../../docs/core_catalog/bindings/document.lm2#L15052):**

  ```lm2
  document\binary\sdl\Swap16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [SDL_endian.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-247) · [SDL_endian.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-253) · [SDL_endian.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-259) · [SDL_endian.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-267) · [SDL_endian.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-279) · [SDL_endian.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-447)

  Source: [SDL_endian.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_endian.h#L273) · [SDL_endian.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_endian.h#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dd0247853a9ed5b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_Swap16](https://wiki.libsdl.org/SDL3/SDL_Swap16) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`document\binary\Swap32`](../../docs/core_catalog/bindings/document.lm2#L15072)

  **Call shape [`SDL_Swap32`](../../docs/core_catalog/bindings/document.lm2#L15072):**

  ```lm2
  document\binary\sdl\Swap32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [SDL_endian.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-294) · [SDL_endian.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-300) · [SDL_endian.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-306) · [SDL_endian.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-316) · [SDL_endian.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-328) · [SDL_endian.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-468)

  Source: [SDL_endian.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_endian.h#L322) · [SDL_endian.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_endian.h#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1c31924966645fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_Swap32](https://wiki.libsdl.org/SDL3/SDL_Swap32) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`document\binary\Swap64`](../../docs/core_catalog/bindings/document.lm2#L15092)

  **Call shape [`SDL_Swap64`](../../docs/core_catalog/bindings/document.lm2#L15092):**

  ```lm2
  document\binary\sdl\Swap64(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [SDL_endian.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-344) · [SDL_endian.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-359) · [SDL_endian.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-373) · [SDL_endian.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-489)

  Source: [SDL_endian.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_endian.h#L365) · [SDL_endian.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_endian.h#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eaea77c5039271de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_Swap64](https://wiki.libsdl.org/SDL3/SDL_Swap64) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`document\binary\SwapFloat`](../../docs/core_catalog/bindings/document.lm2#L15104)

  Byte-swap a floating point number.

  **Result:** x, with its bytes in the opposite endian order.

  **Call shape [`SDL_SwapFloat`](../../docs/core_catalog/bindings/document.lm2#L15104):**

  ```lm2
  document\binary\sdl\SwapFloat(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [SDL_endian.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=en#line-408)

  Source: [SDL_endian.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_endian.h#L389) · [SDL_endian.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_endian.h#L408)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe01c7bc3ced75fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SwapFloat](https://wiki.libsdl.org/SDL3/SDL_SwapFloat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`document\binary\cbor_value_is_boolean`](../../docs/core_catalog/bindings/document.lm2#L16118)

  Booleans

  **Call shape [`cbor_value_is_boolean`](../../docs/core_catalog/bindings/document.lm2#L16118):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_boolean(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-391)

  Source: [cbor.h:390](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L390) · [cbor.h:391](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L391)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2ac31514c16c4bb6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_boolean](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L391)

- [`document\binary\cbor_value_is_double`](../../docs/core_catalog/bindings/document.lm2#L16129)

  **Call shape [`cbor_value_is_double`](../../docs/core_catalog/bindings/document.lm2#L16129):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_double(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-624)

  Source: [cbor.h:624](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L624)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_32d87554f8cac0c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_double](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L624)

- [`document\binary\cbor_value_is_float`](../../docs/core_catalog/bindings/document.lm2#L16134)

  **Call shape [`cbor_value_is_float`](../../docs/core_catalog/bindings/document.lm2#L16134):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_float(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-612)

  Source: [cbor.h:612](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L612)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_f2ffd961da556af2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L612)

- [`document\binary\cbor_value_is_half_float`](../../docs/core_catalog/bindings/document.lm2#L16140)

  Floating point

  **Call shape [`cbor_value_is_half_float`](../../docs/core_catalog/bindings/document.lm2#L16140):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_half_float(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-599)

  Source: [cbor.h:598](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L598) · [cbor.h:599](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L599)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_0f41aa2e09f7fe52).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_half_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L599)

- [`document\binary\cbor_value_is_integer`](../../docs/core_catalog/bindings/document.lm2#L16146)

  Integers

  **Call shape [`cbor_value_is_integer`](../../docs/core_catalog/bindings/document.lm2#L16146):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_integer(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-411)

  Source: [cbor.h:410](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L410) · [cbor.h:411](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L411)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_774c9801f967b7b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_integer](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L411)

- [`document\binary\cbor_value_is_negative_integer`](../../docs/core_catalog/bindings/document.lm2#L16161)

  **Call shape [`cbor_value_is_negative_integer`](../../docs/core_catalog/bindings/document.lm2#L16161):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_negative_integer(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-415)

  Source: [cbor.h:415](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_21099cffbce46150).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_negative_integer](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L415)

- [`document\binary\cbor_value_is_unsigned_integer`](../../docs/core_catalog/bindings/document.lm2#L16194)

  **Call shape [`cbor_value_is_unsigned_integer`](../../docs/core_catalog/bindings/document.lm2#L16194):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_unsigned_integer(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-413)

  Source: [cbor.h:413](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L413)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_a152960d8960cc9f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_unsigned_integer](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L413)

- [`document\binary\cmp_object_as_bool`](../../docs/core_catalog/bindings/document.lm2#L2064)

  **Call shape [`cmp_object_as_bool`](../../docs/core_catalog/bindings/document.lm2#L2064):**

  ```lm2
  document\binary\cmp\cmp_object_as_bool(input_obj input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3429)

  Source: [cmp.h:543](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L543)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_20e4b5ec0be71f3b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_bool](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L543)

- [`document\binary\cmp_object_as_double`](../../docs/core_catalog/bindings/document.lm2#L1972)

  **Call shape [`cmp_object_as_double`](../../docs/core_catalog/bindings/document.lm2#L1972):**

  ```lm2
  document\binary\cmp\cmp_object_as_double(input_obj input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3419)

  Source: [cmp.h:542](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L542)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_f663c09d77551222).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_double](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L542)

- [`document\binary\cmp_object_as_float`](../../docs/core_catalog/bindings/document.lm2#L1984)

  **Call shape [`cmp_object_as_float`](../../docs/core_catalog/bindings/document.lm2#L1984):**

  ```lm2
  document\binary\cmp\cmp_object_as_float(input_obj input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3410)

  Source: [cmp.h:541](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L541)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_6b360e7e2776082f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_float](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L541)

- [`document\binary\cmp_object_as_int`](../../docs/core_catalog/bindings/document.lm2#L2008)

  **Call shape [`cmp_object_as_int`](../../docs/core_catalog/bindings/document.lm2#L2008):**

  ```lm2
  document\binary\cmp\cmp_object_as_int(input_obj input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3269)

  Source: [cmp.h:533](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L533)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d80f076aa2057ba9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_int](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L533)

- [`document\binary\cmp_object_as_sinteger`](../../docs/core_catalog/bindings/document.lm2#L2026)

  **Call shape [`cmp_object_as_sinteger`](../../docs/core_catalog/bindings/document.lm2#L2026):**

  ```lm2
  document\binary\cmp\cmp_object_as_sinteger(input_obj input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3339)

  Source: [cmp.h:535](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L535)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_442eb744dfa1c7d2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_sinteger](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L535)

- [`document\binary\cmp_object_as_uint`](../../docs/core_catalog/bindings/document.lm2#L2088)

  **Call shape [`cmp_object_as_uint`](../../docs/core_catalog/bindings/document.lm2#L2088):**

  ```lm2
  document\binary\cmp\cmp_object_as_uint(input_obj input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3368)

  Source: [cmp.h:538](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L538)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_883053314cf11aa8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_uint](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L538)

- [`document\binary\cmp_object_as_uinteger`](../../docs/core_catalog/bindings/document.lm2#L2129)

  **Call shape [`cmp_object_as_uinteger`](../../docs/core_catalog/bindings/document.lm2#L2129):**

  ```lm2
  document\binary\cmp\cmp_object_as_uinteger(input_obj input_u)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3405)

  Source: [cmp.h:540](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L540)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_fdcd079d931ab1d3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_uinteger](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L540)

- [`document\binary\cmp_object_is_bool`](../../docs/core_catalog/bindings/document.lm2#L2228)

  **Call shape [`cmp_object_is_bool`](../../docs/core_catalog/bindings/document.lm2#L2228):**

  ```lm2
  document\binary\cmp\cmp_object_is_bool(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3155)

  Source: [cmp.h:524](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L524)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_00fbcc382aa185d3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_bool](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L524)

- [`document\binary\cmp_object_is_double`](../../docs/core_catalog/bindings/document.lm2#L2238)

  **Call shape [`cmp_object_is_double`](../../docs/core_catalog/bindings/document.lm2#L2238):**

  ```lm2
  document\binary\cmp\cmp_object_is_double(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3141)

  Source: [cmp.h:522](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L522)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_56eefb40807336ef).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_double](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L522)

- [`document\binary\cmp_object_is_float`](../../docs/core_catalog/bindings/document.lm2#L2248)

  **Call shape [`cmp_object_is_float`](../../docs/core_catalog/bindings/document.lm2#L2248):**

  ```lm2
  document\binary\cmp\cmp_object_is_float(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3134)

  Source: [cmp.h:521](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L521)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_92faedb4bd201a55).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_float](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L521)

- [`document\binary\cmp_object_is_int`](../../docs/core_catalog/bindings/document.lm2#L2253)

  **Call shape [`cmp_object_is_int`](../../docs/core_catalog/bindings/document.lm2#L2253):**

  ```lm2
  document\binary\cmp\cmp_object_is_int(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3054)

  Source: [cmp.h:513](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_17b1de9630b7c7c5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_int](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L513)

- [`document\binary\cmp_object_is_sinteger`](../../docs/core_catalog/bindings/document.lm2#L2284)

  **Call shape [`cmp_object_is_sinteger`](../../docs/core_catalog/bindings/document.lm2#L2284):**

  ```lm2
  document\binary\cmp\cmp_object_is_sinteger(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3079)

  Source: [cmp.h:515](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L515)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_41246de74ca34323).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_sinteger](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L515)

- [`document\binary\cmp_object_is_uint`](../../docs/core_catalog/bindings/document.lm2#L2299)

  **Call shape [`cmp_object_is_uint`](../../docs/core_catalog/bindings/document.lm2#L2299):**

  ```lm2
  document\binary\cmp\cmp_object_is_uint(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3105)

  Source: [cmp.h:518](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L518)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_b0b69161659ae720).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_uint](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L518)

- [`document\binary\cmp_object_is_uinteger`](../../docs/core_catalog/bindings/document.lm2#L2304)

  **Call shape [`cmp_object_is_uinteger`](../../docs/core_catalog/bindings/document.lm2#L2304):**

  ```lm2
  document\binary\cmp\cmp_object_is_uinteger(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3130)

  Source: [cmp.h:520](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L520)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_a63029ee591e75fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_uinteger](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L520)

- [`document\binary\mpack_node_bool`](../../docs/core_catalog/bindings/document.lm2#L5741)

  Returns the bool value of the node. If this node is not of the correct type, false is returned and mpack_error_type is raised.

  **Call shape [`mpack_node_bool`](../../docs/core_catalog/bindings/document.lm2#L5741):**

  ```lm2
  document\binary\mpack\mpack_node_bool(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1970)

  Source: [mpack-node.h:733](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L733) · [mpack-node.h:737](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L737)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ce02b7a2c86b3c41).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_bool](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L737)

- [`document\binary\mpack_node_double`](../../docs/core_catalog/bindings/document.lm2#L5599)

  Returns the double value of the node. The underlying value can be an integer, float or double; the value is converted to a double.

  **Call shape [`mpack_node_double`](../../docs/core_catalog/bindings/document.lm2#L5599):**

  ```lm2
  document\binary\mpack\mpack_node_double(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2173)

  Source: [mpack-node.h:831](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L831) · [mpack-node.h:840](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L840)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6aac51c75d0f5278).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L840)

- [`document\binary\mpack_node_double_strict`](../../docs/core_catalog/bindings/document.lm2#L5606)

  Returns the double value of the node. The underlying value must be a float or double, not an integer. This ensures no loss of precision can occur.

  **Call shape [`mpack_node_double_strict`](../../docs/core_catalog/bindings/document.lm2#L5606):**

  ```lm2
  document\binary\mpack\mpack_node_double_strict(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2205)

  Source: [mpack-node.h:854](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L854) · [mpack-node.h:860](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L860)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6bb53feff265e377).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_double_strict](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L860)

- [`document\binary\mpack_node_float`](../../docs/core_catalog/bindings/document.lm2#L5617)

  Returns the float value of the node. The underlying value can be an integer, float or double; the value is converted to a float.

  **Call shape [`mpack_node_float`](../../docs/core_catalog/bindings/document.lm2#L5617):**

  ```lm2
  document\binary\mpack\mpack_node_float(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2148)

  Source: [mpack-node.h:818](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L818) · [mpack-node.h:827](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L827)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_af0b15b7790bbe91).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L827)

- [`document\binary\mpack_node_float_strict`](../../docs/core_catalog/bindings/document.lm2#L5624)

  Returns the float value of the node. The underlying value must be a float, not a double or an integer. This ensures no loss of precision can occur.

  **Call shape [`mpack_node_float_strict`](../../docs/core_catalog/bindings/document.lm2#L5624):**

  ```lm2
  document\binary\mpack\mpack_node_float_strict(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2192)

  Source: [mpack-node.h:844](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L844) · [mpack-node.h:850](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L850)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4b04ad0b331df716).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_float_strict](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L850)

- [`document\binary\mpack_node_i16`](../../docs/core_catalog/bindings/document.lm2#L5645)

  Returns the 16-bit signed value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

  **Call shape [`mpack_node_i16`](../../docs/core_catalog/bindings/document.lm2#L5645):**

  ```lm2
  document\binary\mpack\mpack_node_i16(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2039)

  Source: [mpack-node.h:769](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L769) · [mpack-node.h:773](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L773)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a7ed9dadfaab1940).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_i16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L773)

- [`document\binary\mpack_node_i32`](../../docs/core_catalog/bindings/document.lm2#L5656)

  Returns the 32-bit signed value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

  **Call shape [`mpack_node_i32`](../../docs/core_catalog/bindings/document.lm2#L5656):**

  ```lm2
  document\binary\mpack\mpack_node_i32(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2071)

  Source: [mpack-node.h:781](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L781) · [mpack-node.h:785](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L785)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7630c3d72d5f80c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_i32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L785)

- [`document\binary\mpack_node_i64`](../../docs/core_catalog/bindings/document.lm2#L5667)

  Returns the 64-bit signed value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

  **Call shape [`mpack_node_i64`](../../docs/core_catalog/bindings/document.lm2#L5667):**

  ```lm2
  document\binary\mpack\mpack_node_i64(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2102)

  Source: [mpack-node.h:793](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L793) · [mpack-node.h:797](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L797)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_12a442d19496eb1d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_i64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L797)

- [`document\binary\mpack_node_i8`](../../docs/core_catalog/bindings/document.lm2#L5690)

  Returns the 8-bit signed value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

  **Call shape [`mpack_node_i8`](../../docs/core_catalog/bindings/document.lm2#L5690):**

  ```lm2
  document\binary\mpack\mpack_node_i8(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2007)

  Source: [mpack-node.h:757](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L757) · [mpack-node.h:761](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L761)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ae4c26f8b0f7656c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_i8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L761)

- [`document\binary\mpack_node_int`](../../docs/core_catalog/bindings/document.lm2#L5634)

  Returns the int value of the node.

  **Call shape [`mpack_node_int`](../../docs/core_catalog/bindings/document.lm2#L5634):**

  ```lm2
  document\binary\mpack\mpack_node_int(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2132)

  Source: [mpack-node.h:808](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L808) · [mpack-node.h:815](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L815)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cd7a806da6e72490).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_int](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L815)

- [`document\binary\mpack_node_map_contains_int`](../../docs/core_catalog/bindings/document.lm2#L3040)

  Returns true if the given node map contains exactly one entry with the given integer key.

  **Call shape [`mpack_node_map_contains_int`](../../docs/core_catalog/bindings/document.lm2#L3040):**

  ```lm2
  document\binary\mpack\mpack_node_map_contains_int(input_node input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1884)

  Source: [mpack-node.h:1408](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1408) · [mpack-node.h:1418](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_49d24221fa5ea29c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_contains_int](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1418)

- [`document\binary\mpack_node_map_contains_uint`](../../docs/core_catalog/bindings/document.lm2#L3247)

  Returns true if the given node map contains exactly one entry with the given unsigned integer key.

  **Call shape [`mpack_node_map_contains_uint`](../../docs/core_catalog/bindings/document.lm2#L3247):**

  ```lm2
  document\binary\mpack\mpack_node_map_contains_uint(input_node input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1888)

  Source: [mpack-node.h:1420](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1420) · [mpack-node.h:1430](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1430)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cc8771a224cf82b3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_contains_uint](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1430)

- [`document\binary\mpack_node_map_int`](../../docs/core_catalog/bindings/document.lm2#L3018)

  Returns the value node in the given map for the given integer key.

  **Result:** The value node for the given key, or a nil node in case of error

  **Call shape [`mpack_node_map_int`](../../docs/core_catalog/bindings/document.lm2#L3018):**

  ```lm2
  document\binary\mpack\mpack_node_map_int(input_node input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1850)

  Source: [mpack-node.h:1275](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1275) · [mpack-node.h:1289](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1289)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_267a029e11ae0277).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_int](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1289)

- [`document\binary\mpack_node_map_int_optional`](../../docs/core_catalog/bindings/document.lm2#L3028)

  Returns the value node in the given map for the given integer key, or a missing node if the map does not contain the given key.

  **Result:** The value node for the given key, or a missing node if the key does
  not exist, or a nil node in case of error

  **Call shape [`mpack_node_map_int_optional`](../../docs/core_catalog/bindings/document.lm2#L3028):**

  ```lm2
  document\binary\mpack\mpack_node_map_int_optional(input_node input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1854)

  Source: [mpack-node.h:1291](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1291) · [mpack-node.h:1306](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1306)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_14c75f56627f68b5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_int_optional](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1306)

- [`document\binary\mpack_node_map_uint`](../../docs/core_catalog/bindings/document.lm2#L3225)

  Returns the value node in the given map for the given unsigned integer key.

  **Result:** The value node for the given key, or a nil node in case of error

  **Call shape [`mpack_node_map_uint`](../../docs/core_catalog/bindings/document.lm2#L3225):**

  ```lm2
  document\binary\mpack\mpack_node_map_uint(input_node input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1858)

  Source: [mpack-node.h:1308](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1308) · [mpack-node.h:1322](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1322)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_29dfc06e65708c01).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_uint](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1322)

- [`document\binary\mpack_node_map_uint_optional`](../../docs/core_catalog/bindings/document.lm2#L3235)

  Returns the value node in the given map for the given unsigned integer key, or a missing node if the map does not contain the given key.

  **Result:** The value node for the given key, or a missing node if the key does
  not exist, or a nil node in case of error

  **Call shape [`mpack_node_map_uint_optional`](../../docs/core_catalog/bindings/document.lm2#L3235):**

  ```lm2
  document\binary\mpack\mpack_node_map_uint_optional(input_node input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1862)

  Source: [mpack-node.h:1324](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1324) · [mpack-node.h:1339](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1339)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_52ed19c92f1e2d73).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_uint_optional](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1339)

- [`document\binary\mpack_node_print`](../../docs/core_catalog/bindings/document.lm2#L5903)

  Deprecated.

  **Call shape [`mpack_node_print`](../../docs/core_catalog/bindings/document.lm2#L5903):**

  ```lm2
  document\binary\mpack\mpack_node_print(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-node.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-680)

  Source: [mpack-node.h:675](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L675) · [mpack-node.h:680](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L680)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e76dfc26f5fe8800).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_print](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L680)

- [`document\binary\mpack_node_print_to_buffer`](../../docs/core_catalog/bindings/document.lm2#L3094)

  Converts a node to a pseudo-JSON string for debugging purposes, placing the result in the given buffer with a null-terminator.

  **Call shape [`mpack_node_print_to_buffer`](../../docs/core_catalog/bindings/document.lm2#L3094):**

  ```lm2
  document\binary\mpack\mpack_node_print_to_buffer(input_node input_buffer input_buffer_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1370)

  Source: [mpack-node.h:632](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L632) · [mpack-node.h:642](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L642)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2851b6ad43af7e3c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_print_to_buffer](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L642)

- [`document\binary\mpack_node_print_to_callback`](../../docs/core_catalog/bindings/document.lm2#L3067)

  Converts a node to pseudo-JSON for debugging purposes, calling the given callback as many times as is necessary to output the character data.

  **Call shape [`mpack_node_print_to_callback`](../../docs/core_catalog/bindings/document.lm2#L3067):**

  ```lm2
  document\binary\mpack\mpack_node_print_to_callback(input_node input_callback input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1389)

  Source: [mpack-node.h:644](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L644) · [mpack-node.h:653](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L653)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_3ba239ecef69a9a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_print_to_callback](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L653)

- [`document\binary\mpack_node_print_to_file`](../../docs/core_catalog/bindings/document.lm2#L3079)

  Converts a node to pseudo-JSON for debugging purposes and pretty-prints it to the given file.

  **Call shape [`mpack_node_print_to_file`](../../docs/core_catalog/bindings/document.lm2#L3079):**

  ```lm2
  document\binary\mpack\mpack_node_print_to_file(input_node input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1401)

  Source: [mpack-node.h:655](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L655) · [mpack-node.h:662](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L662)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2acf1e6dcb89e3d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_print_to_file](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L662)

- [`document\binary\mpack_node_print_to_stdout`](../../docs/core_catalog/bindings/document.lm2#L5909)

  Converts a node to pseudo-JSON for debugging purposes and pretty-prints it to stdout.

  **Call shape [`mpack_node_print_to_stdout`](../../docs/core_catalog/bindings/document.lm2#L5909):**

  ```lm2
  document\binary\mpack\mpack_node_print_to_stdout(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-node.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-671)

  Source: [mpack-node.h:664](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L664) · [mpack-node.h:671](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L671)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_70c1eb797761d023).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_print_to_stdout](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L671)

- [`document\binary\mpack_node_raw_double`](../../docs/core_catalog/bindings/document.lm2#L5846)

  Returns the double value of the node as a raw uint64_t. The underlying value must be a double, not a float or an integer.

  **Call shape [`mpack_node_raw_double`](../../docs/core_catalog/bindings/document.lm2#L5846):**

  ```lm2
  document\binary\mpack\mpack_node_raw_double(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2233)

  Source: [mpack-node.h:874](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L874) · [mpack-node.h:880](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L880)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a819f082658d0cf9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_raw_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L880)

- [`document\binary\mpack_node_raw_float`](../../docs/core_catalog/bindings/document.lm2#L5821)

  Returns the float value of the node as a raw uint32_t. The underlying value must be a float, not a double or an integer.

  **Call shape [`mpack_node_raw_float`](../../docs/core_catalog/bindings/document.lm2#L5821):**

  ```lm2
  document\binary\mpack\mpack_node_raw_float(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2220)

  Source: [mpack-node.h:864](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L864) · [mpack-node.h:870](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L870)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_20cdfb6b3cc0bdbd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_raw_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L870)

- [`document\binary\mpack_node_u16`](../../docs/core_catalog/bindings/document.lm2#L5804)

  Returns the 16-bit unsigned value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

  **Call shape [`mpack_node_u16`](../../docs/core_catalog/bindings/document.lm2#L5804):**

  ```lm2
  document\binary\mpack\mpack_node_u16(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2023)

  Source: [mpack-node.h:763](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L763) · [mpack-node.h:767](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L767)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_73c41ffaea13c991).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_u16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L767)

- [`document\binary\mpack_node_u32`](../../docs/core_catalog/bindings/document.lm2#L5835)

  Returns the 32-bit unsigned value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

  **Call shape [`mpack_node_u32`](../../docs/core_catalog/bindings/document.lm2#L5835):**

  ```lm2
  document\binary\mpack\mpack_node_u32(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2055)

  Source: [mpack-node.h:775](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L775) · [mpack-node.h:779](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L779)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_73cc9837de91176b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_u32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L779)

- [`document\binary\mpack_node_u64`](../../docs/core_catalog/bindings/document.lm2#L5853)

  Returns the 64-bit unsigned value of the node. If this node is not of a compatible type, `mpack_error_type` is raised, and zero is returned.

  **Call shape [`mpack_node_u64`](../../docs/core_catalog/bindings/document.lm2#L5853):**

  ```lm2
  document\binary\mpack\mpack_node_u64(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2087)

  Source: [mpack-node.h:787](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L787) · [mpack-node.h:791](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L791)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fa11fb96ebcf9c2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_u64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L791)

- [`document\binary\mpack_node_u8`](../../docs/core_catalog/bindings/document.lm2#L5864)

  Returns the 8-bit unsigned value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

  **Call shape [`mpack_node_u8`](../../docs/core_catalog/bindings/document.lm2#L5864):**

  ```lm2
  document\binary\mpack\mpack_node_u8(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1991)

  Source: [mpack-node.h:751](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L751) · [mpack-node.h:755](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L755)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5e5a3dff5f1d9352).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_u8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L755)

- [`document\binary\mpack_node_uint`](../../docs/core_catalog/bindings/document.lm2#L5793)

  Returns the unsigned int value of the node.

  **Call shape [`mpack_node_uint`](../../docs/core_catalog/bindings/document.lm2#L5793):**

  ```lm2
  document\binary\mpack\mpack_node_uint(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2117)

  Source: [mpack-node.h:799](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L799) · [mpack-node.h:806](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L806)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9b568e7f7aa5d815).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_uint](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L806)

- [`document\binary\mpack_shorten_raw_double_to_float`](../../docs/core_catalog/bindings/document.lm2#L6917)

  Performs a manual shortening conversion on the raw 64-bit representation of a double. This is useful for parsing doubles on platforms that only support floats (such as AVR.)

  **Call shape [`mpack_shorten_raw_double_to_float`](../../docs/core_catalog/bindings/document.lm2#L6917):**

  ```lm2
  document\binary\mpack\mpack_shorten_raw_double_to_float(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1007)

  Source: [mpack-common.h:998](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L998) · [mpack-common.h:1007](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1007)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_847b2dbd2ac695ee).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_shorten_raw_double_to_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1007)

- [`document\binary\mpack_tag_bool`](../../docs/core_catalog/bindings/document.lm2#L6163)

  **Call shape [`mpack_tag_bool`](../../docs/core_catalog/bindings/document.lm2#L6163):**

  ```lm2
  document\binary\mpack\mpack_tag_bool(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-767)

  Source: [mpack-common.h:766](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L766) · [mpack-common.h:767](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L767)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_caf86b5385a99251).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_bool](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L767)

- [`document\binary\mpack_tag_bool_value`](../../docs/core_catalog/bindings/document.lm2#L6566)

  Gets the boolean value of a bool-type tag. The tag must be of type @ref mpack_type_bool.

  **Call shape [`mpack_tag_bool_value`](../../docs/core_catalog/bindings/document.lm2#L6566):**

  ```lm2
  document\binary\mpack\mpack_tag_bool_value(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-443)

  Source: [mpack-common.h:436](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L436) · [mpack-common.h:443](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L443)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5d1fbdd6b9a35e90).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_bool_value](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L443)

- [`document\binary\mpack_tag_double`](../../docs/core_catalog/bindings/document.lm2#L2712)

  **Call shape [`mpack_tag_double`](../../docs/core_catalog/bindings/document.lm2#L2712):**

  ```lm2
  document\binary\mpack\mpack_tag_double(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-800)

  Source: [mpack-common.h:799](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L799) · [mpack-common.h:800](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L800)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_62a311f8283fbbd0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L800)

- [`document\binary\mpack_tag_float`](../../docs/core_catalog/bindings/document.lm2#L2722)

  **Call shape [`mpack_tag_float`](../../docs/core_catalog/bindings/document.lm2#L2722):**

  ```lm2
  document\binary\mpack\mpack_tag_float(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-793)

  Source: [mpack-common.h:792](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L792) · [mpack-common.h:793](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L793)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f2a08b00038e367b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L793)

- [`document\binary\mpack_tag_int`](../../docs/core_catalog/bindings/document.lm2#L2761)

  **Call shape [`mpack_tag_int`](../../docs/core_catalog/bindings/document.lm2#L2761):**

  ```lm2
  document\binary\mpack\mpack_tag_int(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-782)

  Source: [mpack-common.h:781](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L781) · [mpack-common.h:782](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L782)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4e55c5905d5c51a7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_int](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L782)

- [`document\binary\mpack_tag_int_value`](../../docs/core_catalog/bindings/document.lm2#L6536)

  Gets the signed integer value of an int-type tag.

  **Call shape [`mpack_tag_int_value`](../../docs/core_catalog/bindings/document.lm2#L6536):**

  ```lm2
  document\binary\mpack\mpack_tag_int_value(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-461)

  Source: [mpack-common.h:448](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L448) · [mpack-common.h:461](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L461)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_3ba1f55bc3aebff7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_int_value](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L461)

- [`document\binary\mpack_tag_make_bool`](../../docs/core_catalog/bindings/document.lm2#L6169)

  Generates a bool tag.

  **Call shape [`mpack_tag_make_bool`](../../docs/core_catalog/bindings/document.lm2#L6169):**

  ```lm2
  document\binary\mpack\mpack_tag_make_bool(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-306)

  Source: [mpack-common.h:305](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L305) · [mpack-common.h:306](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_dc4fb3e1a2c63181).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_bool](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L306)

- [`document\binary\mpack_tag_make_int`](../../docs/core_catalog/bindings/document.lm2#L2767)

  Generates a signed int tag.

  **Call shape [`mpack_tag_make_int`](../../docs/core_catalog/bindings/document.lm2#L2767):**

  ```lm2
  document\binary\mpack\mpack_tag_make_int(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-330)

  Source: [mpack-common.h:329](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L329) · [mpack-common.h:330](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L330)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_debd1056f7a2c2dc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_int](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L330)

- [`document\binary\mpack_tag_make_raw_double`](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0c7a5455d2d7880a)

  Generates a double tag from a raw uint64_t.

  **Call form `mpack_tag_make_raw_double`:** result: compound C declarator needs source resolution

  **Implementation in header:** [mpack-common.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-364)

  Source: [mpack-common.h:363](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L363) · [mpack-common.h:364](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L364)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0c7a5455d2d7880a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_raw_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L364)

- [`document\binary\mpack_tag_make_raw_float`](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d228c55915d190b9)

  Generates a float tag from a raw uint32_t.

  **Call form `mpack_tag_make_raw_float`:** result: compound C declarator needs source resolution

  **Implementation in header:** [mpack-common.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-350)

  Source: [mpack-common.h:349](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L349) · [mpack-common.h:350](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L350)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d228c55915d190b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_raw_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L350)

- [`document\binary\mpack_tag_make_uint`](../../docs/core_catalog/bindings/document.lm2#L6927)

  Generates an unsigned int tag.

  **Call shape [`mpack_tag_make_uint`](../../docs/core_catalog/bindings/document.lm2#L6927):**

  ```lm2
  document\binary\mpack\mpack_tag_make_uint(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-338)

  Source: [mpack-common.h:337](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L337) · [mpack-common.h:338](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0ad0428cfda1f04f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_uint](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L338)

- [`document\binary\mpack_tag_raw_double_value`](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_69d5efcc0ccbab75)

  **Call form `mpack_tag_raw_double_value`:** result: parenthesized declarator has no target

  **Implementation in header:** [mpack-common.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-521)

  Source: [mpack-common.h:521](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L521)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_69d5efcc0ccbab75).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_raw_double_value](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L521)

- [`document\binary\mpack_tag_raw_float_value`](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_035698215d372cec)

  **Call form `mpack_tag_raw_float_value`:** result: parenthesized declarator has no target

  **Implementation in header:** [mpack-common.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-499)

  Source: [mpack-common.h:499](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L499)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_035698215d372cec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_raw_float_value](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L499)

- [`document\binary\mpack_tag_uint`](../../docs/core_catalog/bindings/document.lm2#L6932)

  **Call shape [`mpack_tag_uint`](../../docs/core_catalog/bindings/document.lm2#L6932):**

  ```lm2
  document\binary\mpack\mpack_tag_uint(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-787)

  Source: [mpack-common.h:786](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L786) · [mpack-common.h:787](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L787)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0e5fb588f15ceb00).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_uint](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L787)

- [`document\binary\mpack_tag_uint_value`](../../docs/core_catalog/bindings/document.lm2#L6616)

  Gets the unsigned integer value of a uint-type tag.

  **Call shape [`mpack_tag_uint_value`](../../docs/core_catalog/bindings/document.lm2#L6616):**

  ```lm2
  document\binary\mpack\mpack_tag_uint_value(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-479)

  Source: [mpack-common.h:466](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L466) · [mpack-common.h:479](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7f439a9d3cd40603).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_uint_value](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L479)

### Arrays, maps and node traversal

| Arguments | Meaning and use |
| --- | --- |
| `it` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `node`, `it`, `obj`, `value`, `tag`, `map`, `element`, `child` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `count`, `size`, `buffer`, `index`, `maxsize`, `length`, `bufsize`, `out` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |

- [`document\binary\cbor_value_advance`](../../docs/core_catalog/bindings/document.lm2#L16013)

  Advances the CBOR value `it` by one element, skipping over containers. Unlike cbor_value_advance_fixed(), this function can be called on a CBOR value of any type. However, if the type is a container (map or array) or a string with a chunked payload, this function will not run in constant time and will recurse into itself (it will run on O(n) time for the number of elements or chunks and will use O(n) memory for the number of nested containers).

  **Call shape [`cbor_value_advance`](../../docs/core_catalog/bindings/document.lm2#L16013):**

  ```lm2
  document\binary\tinycbor\cbor_value_advance(input_it)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cborparser.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-506)

  Source: [cborparser.c:492](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L492) · [cbor.h:366](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L366)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2937b388cc5104b3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_advance](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L366)

- [`document\binary\cbor_value_advance_fixed`](../../docs/core_catalog/bindings/document.lm2#L16020)

  Advances the CBOR value `it` by one fixed-size position. Fixed-size types are: integers, tags, simple types (including boolean, null and undefined values) and floating point types.

  **Call shape [`cbor_value_advance_fixed`](../../docs/core_catalog/bindings/document.lm2#L16020):**

  ```lm2
  document\binary\tinycbor\cbor_value_advance_fixed(input_it)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cborparser.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-454)

  Source: [cborparser.c:439](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L439) · [cbor.h:365](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L365)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_784ecb09187f3ec5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_advance_fixed](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L365)

- [`document\binary\cbor_value_enter_container`](../../docs/core_catalog/bindings/document.lm2#L15727)

  Creates a CborValue iterator pointing to the first element of the container represented by `it` and saves it in `recursed.` The `it` container object needs to be kept and passed again to cbor_value_leave_container() in order to continue iterating past this container.

  **Call shape [`cbor_value_enter_container`](../../docs/core_catalog/bindings/document.lm2#L15727):**

  ```lm2
  document\binary\tinycbor\cbor_value_enter_container(input_it input_recursed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cborparser.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-569)

  Source: [cborparser.c:559](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L559) · [cbor.h:369](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2c632f573490ee80).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_enter_container](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L369)

- [`document\binary\cbor_value_is_array`](../../docs/core_catalog/bindings/document.lm2#L16112)

  Maps and arrays

  **Call shape [`cbor_value_is_array`](../../docs/core_catalog/bindings/document.lm2#L16112):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_array(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-565)

  Source: [cbor.h:564](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L564) · [cbor.h:565](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L565)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_8f3aa4c4a6a23c81).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_array](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L565)

- [`document\binary\cbor_value_is_container`](../../docs/core_catalog/bindings/document.lm2#L16093)

  **Call shape [`cbor_value_is_container`](../../docs/core_catalog/bindings/document.lm2#L16093):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_container(input_it)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-367)

  Source: [cbor.h:367](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L367)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_3aa2c0b16a842617).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_container](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L367)

- [`document\binary\cbor_value_is_map`](../../docs/core_catalog/bindings/document.lm2#L16156)

  **Call shape [`cbor_value_is_map`](../../docs/core_catalog/bindings/document.lm2#L16156):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_map(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-567)

  Source: [cbor.h:567](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L567)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_abfe3251c653b054).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_map](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L567)

- [`document\binary\cbor_value_leave_container`](../../docs/core_catalog/bindings/document.lm2#L15570)

  Updates `it` to point to the next element after the container. The \a recursed object needs to point to the element obtained either by advancing the last element of the container (via cbor_value_advance(), cbor_value_advance_fixed(), a nested cbor_value_leave_container(), or the \c next pointer from cbor_value_copy_string() or cbor_value_dup_string()).

  **Call shape [`cbor_value_leave_container`](../../docs/core_catalog/bindings/document.lm2#L15570):**

  ```lm2
  document\binary\tinycbor\cbor_value_leave_container(input_it input_recursed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cborparser.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-618)

  Source: [cborparser.c:606](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L606) · [cbor.h:370](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L370)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_76f4677539275bad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_leave_container](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L370)

- [`document\binary\cbor_value_map_find_value`](../../docs/core_catalog/bindings/document.lm2#L15656)

  Attempts to find the value in map `map` that corresponds to the text string entry `string.` If the iterator `value` does not point to a CBOR map, the behaviour is undefined, so checking with `cbor_value_get_type` or \ref cbor_value_is_map is recommended.

  **Call shape [`cbor_value_map_find_value`](../../docs/core_catalog/bindings/document.lm2#L15656):**

  ```lm2
  document\binary\tinycbor\cbor_value_map_find_value(input_map input_string input_element)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cborparser.c:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-1402)

  Source: [cborparser.c:1384](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L1384) · [cbor.h:596](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L596)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_1d91494299aeb24a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_map_find_value](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L596)

- [`document\binary\cbor_value_to_pretty_advance`](../../docs/core_catalog/bindings/document.lm2#L15584)

  Converts the current CBOR type pointed to by `value` to its textual representation and writes it to the `out` stream. If an error occurs, this function returns an error code similar to CborParsing.

  **Call shape [`cbor_value_to_pretty_advance`](../../docs/core_catalog/bindings/document.lm2#L15584):**

  ```lm2
  document\binary\tinycbor\cbor_value_to_pretty_advance(input_out input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cborpretty_stdio.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=en#line-63)

  Source: [cborpretty_stdio.c:51](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborpretty_stdio.c#L51) · [cbor.h:711](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L711)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_e28bd8f6a1c33db7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_to_pretty_advance](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L711)

- [`document\binary\cbor_value_to_pretty_advance_flags`](../../docs/core_catalog/bindings/document.lm2#L15599)

  The following API requires a hosted C implementation (uses FILE*)

  **Call shape [`cbor_value_to_pretty_advance_flags`](../../docs/core_catalog/bindings/document.lm2#L15599):**

  ```lm2
  document\binary\tinycbor\cbor_value_to_pretty_advance_flags(input_out input_value input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cborpretty_stdio.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=en#line-83)

  Source: [cborpretty_stdio.c:68](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborpretty_stdio.c#L68) · [cbor.h:708](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L708)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_4a8e7fb84e3628b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_to_pretty_advance_flags](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L710)

- [`document\binary\cmp_object_as_array`](../../docs/core_catalog/bindings/document.lm2#L2099)

  **Call shape [`cmp_object_as_array`](../../docs/core_catalog/bindings/document.lm2#L2099):**

  ```lm2
  document\binary\cmp\cmp_object_as_array(input_obj input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3467)

  Source: [cmp.h:546](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L546)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_a349d6df85ff3434).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_array](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L546)

- [`document\binary\cmp_object_as_map`](../../docs/core_catalog/bindings/document.lm2#L2111)

  **Call shape [`cmp_object_as_map`](../../docs/core_catalog/bindings/document.lm2#L2111):**

  ```lm2
  document\binary\cmp\cmp_object_as_map(input_obj input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3479)

  Source: [cmp.h:547](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L547)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1b573a2e8fa7660f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_map](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L547)

- [`document\binary\cmp_object_is_array`](../../docs/core_catalog/bindings/document.lm2#L2218)

  **Call shape [`cmp_object_is_array`](../../docs/core_catalog/bindings/document.lm2#L2218):**

  ```lm2
  document\binary\cmp\cmp_object_is_array(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3185)

  Source: [cmp.h:527](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_91b77528e98c2eed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_array](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L527)

- [`document\binary\cmp_object_is_map`](../../docs/core_catalog/bindings/document.lm2#L2269)

  **Call shape [`cmp_object_is_map`](../../docs/core_catalog/bindings/document.lm2#L2269):**

  ```lm2
  document\binary\cmp\cmp_object_is_map(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3196)

  Source: [cmp.h:528](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L528)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_21d879cc75dcaa27).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_map](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L528)

- [`document\binary\mpack_node_array_at`](../../docs/core_catalog/bindings/document.lm2#L3168)

  Returns the node in the given array at the given index. If the node is not an array, `mpack_error_type` is raised and a nil node is returned. If the given index is out of bounds, `mpack_error_data` is raised and a nil node is returned.

  **Call shape [`mpack_node_array_at`](../../docs/core_catalog/bindings/document.lm2#L3168):**

  ```lm2
  document\binary\mpack\mpack_node_array_at(input_node input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2347)

  Source: [mpack-node.h:1241](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1241) · [mpack-node.h:1247](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1247)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_79df40cf6e596f3c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_array_at](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1247)

- [`document\binary\mpack_node_array_length`](../../docs/core_catalog/bindings/document.lm2#L5764)

  Returns the length of the given array node. Raises mpack_error_type and returns 0 if the given node is not an array.

  **Call shape [`mpack_node_array_length`](../../docs/core_catalog/bindings/document.lm2#L5764):**

  ```lm2
  document\binary\mpack\mpack_node_array_length(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2335)

  Source: [mpack-node.h:1235](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1235) · [mpack-node.h:1239](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1239)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7dae45329ca425ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_array_length](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1239)

- [`document\binary\mpack_node_bin_data`](../../docs/core_catalog/bindings/document.lm2#L5576)

  Returns a pointer to the data contained by this bin node.

  **Call shape [`mpack_node_bin_data`](../../docs/core_catalog/bindings/document.lm2#L5576):**

  ```lm2
  document\binary\mpack\mpack_node_bin_data(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2313)

  Source: [mpack-node.h:1037](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1037) · [mpack-node.h:1045](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1045)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_93f14c8e733b5d77).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_bin_data](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1045)

- [`document\binary\mpack_node_bin_size`](../../docs/core_catalog/bindings/document.lm2#L5770)

  Returns the number of bytes in the given bin node.

  **Call shape [`mpack_node_bin_size`](../../docs/core_catalog/bindings/document.lm2#L5770):**

  ```lm2
  document\binary\mpack\mpack_node_bin_size(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2324)

  Source: [mpack-node.h:974](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L974) · [mpack-node.h:981](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L981)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_af3c39b2306fc97e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_bin_size](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L981)

- [`document\binary\mpack_node_check_utf8`](../../docs/core_catalog/bindings/document.lm2#L5873)

  Checks that the given node contains a valid UTF-8 string.

  **Call shape [`mpack_node_check_utf8`](../../docs/core_catalog/bindings/document.lm2#L5873):**

  ```lm2
  document\binary\mpack\mpack_node_check_utf8(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1488)

  Source: [mpack-node.c:1484](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.c#L1484) · [mpack-node.h:923](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L923)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b2b9103f80b2e8fb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_check_utf8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L938)

- [`document\binary\mpack_node_check_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L5879)

  Checks that the given node contains a valid UTF-8 string with no NUL bytes.

  **Call shape [`mpack_node_check_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L5879):**

  ```lm2
  document\binary\mpack\mpack_node_check_utf8_cstr(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1496)

  Source: [mpack-node.h:940](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L940) · [mpack-node.h:961](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L961)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cb484e513fece29f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_check_utf8_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L961)

- [`document\binary\mpack_node_child`](../../docs/core_catalog/bindings/document.lm2#L3154)

  **Call shape [`mpack_node_child`](../../docs/core_catalog/bindings/document.lm2#L3154):**

  ```lm2
  document\binary\mpack\mpack_node_child(input_node input_child)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-node.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-284)

  Source: [mpack-node.h:284](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_00d8b877bd248087).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_child](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L284)

- [`document\binary\mpack_node_copy_cstr`](../../docs/core_catalog/bindings/document.lm2#L3133)

  Checks that the given node contains a string with no NUL bytes, copies the string into the given buffer, and adds a null terminator.

  **Call shape [`mpack_node_copy_cstr`](../../docs/core_catalog/bindings/document.lm2#L3133):**

  ```lm2
  document\binary\mpack\mpack_node_copy_cstr(input_node input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1555)

  Source: [mpack-node.h:1077](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1077) · [mpack-node.h:1090](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1090)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ffdfde5972b41143).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_copy_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1090)

- [`document\binary\mpack_node_copy_data`](../../docs/core_catalog/bindings/document.lm2#L3109)

  Copies the bytes contained by this node into the given buffer, returning the number of bytes in the node.

  **Result:** The number of bytes in the node, or zero if an error occurs.

  **Call shape [`mpack_node_copy_data`](../../docs/core_catalog/bindings/document.lm2#L3109):**

  ```lm2
  document\binary\mpack\mpack_node_copy_data(input_node input_buffer input_bufsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1504)

  Source: [mpack-node.h:1047](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1047) · [mpack-node.h:1060](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1060)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c8a4f37271c30ed7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_copy_data](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1060)

- [`document\binary\mpack_node_copy_utf8`](../../docs/core_catalog/bindings/document.lm2#L3119)

  Checks that the given node contains a valid UTF-8 string and copies the string into the given buffer, returning the number of bytes in the string.

  **Result:** The number of bytes in the node, or zero if an error occurs.

  **Call shape [`mpack_node_copy_utf8`](../../docs/core_catalog/bindings/document.lm2#L3119):**

  ```lm2
  document\binary\mpack\mpack_node_copy_utf8(input_node input_buffer input_bufsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1529)

  Source: [mpack-node.h:1062](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1062) · [mpack-node.h:1075](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1075)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8f9c982eb98e40a3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_copy_utf8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1075)

- [`document\binary\mpack_node_copy_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L3142)

  Checks that the given node contains a valid UTF-8 string with no NUL bytes, copies the string into the given buffer, and adds a null terminator.

  **Call shape [`mpack_node_copy_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L3142):**

  ```lm2
  document\binary\mpack\mpack_node_copy_utf8_cstr(input_node input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1589)

  Source: [mpack-node.h:1092](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1092) · [mpack-node.h:1105](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1105)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_480aa80db5d7062f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_copy_utf8_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1105)

- [`document\binary\mpack_node_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L3195)

  Allocates a new null-terminated string using MPACK_MALLOC() with the string contained by this node.

  **Result:** The allocated string, or NULL if any error occurs.

  **Call shape [`mpack_node_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L3195):**

  ```lm2
  document\binary\mpack\mpack_node_cstr_alloc(input_node input_maxsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1654)

  Source: [mpack-node.h:1127](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1127) · [mpack-node.h:1144](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1144)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8d0c2fe08085358d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_cstr_alloc](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1144)

- [`document\binary\mpack_node_data`](../../docs/core_catalog/bindings/document.lm2#L5582)

  Returns a pointer to the data contained by this node.

  **Call shape [`mpack_node_data`](../../docs/core_catalog/bindings/document.lm2#L5582):**

  ```lm2
  document\binary\mpack\mpack_node_data(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2297)

  Source: [mpack-node.h:1020](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1020) · [mpack-node.h:1035](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1035)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f4196c915908a2a7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_data](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1035)

- [`document\binary\mpack_node_data_alloc`](../../docs/core_catalog/bindings/document.lm2#L3203)

  Allocates a new chunk of data using MPACK_MALLOC() with the bytes contained by this node.

  **Result:** The allocated data, or NULL if any error occurs.

  **Call shape [`mpack_node_data_alloc`](../../docs/core_catalog/bindings/document.lm2#L3203):**

  ```lm2
  document\binary\mpack\mpack_node_data_alloc(input_node input_maxsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1624)

  Source: [mpack-node.h:1108](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1108) · [mpack-node.h:1125](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1125)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ccd7288e2051b7f7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_data_alloc](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1125)

- [`document\binary\mpack_node_data_len`](../../docs/core_catalog/bindings/document.lm2#L5814)

  Returns the length of the given str, bin or ext node.

  **Call shape [`mpack_node_data_len`](../../docs/core_catalog/bindings/document.lm2#L5814):**

  ```lm2
  document\binary\mpack\mpack_node_data_len(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2258)

  Source: [mpack-node.h:983](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L983) · [mpack-node.h:991](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L991)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_20f98a896add7a56).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_data_len](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L991)

- [`document\binary\mpack_node_enum`](../../docs/core_catalog/bindings/document.lm2#L2953)

  Searches the given string array for a string matching the given node and returns its index.

  **Result:** The index of the matched string, or `count` in case of error

  **Upstream example:**

  ```c
  typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
  const char* fruits[] = {"apple", "banana", "orange"};

  fruit_t fruit = (fruit_t)mpack_node_enum(node, fruits, COUNT);
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`mpack_node_enum`](../../docs/core_catalog/bindings/document.lm2#L2953):**

  ```lm2
  document\binary\mpack\mpack_node_enum(input_node input_strings input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1927)

  Source: [mpack-node.h:1167](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1167) · [mpack-node.h:1195](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_16ca5f6cda78d682).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_enum](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1195)

- [`document\binary\mpack_node_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L2963)

  Searches the given string array for a string matching the given node, returning its index or `count` if no strings match.

  **Result:** The index of the matched string, or `count` in case of error

  **Upstream example:**

  ```c
  typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
  const char* fruits[] = {"apple", "banana", "orange"};

  fruit_t fruit = (fruit_t)mpack_node_enum_optional(node, fruits, COUNT);
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`mpack_node_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L2963):**

  ```lm2
  document\binary\mpack\mpack_node_enum_optional(input_node input_strings input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1901)

  Source: [mpack-node.h:1197](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1197) · [mpack-node.h:1224](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1224)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6f94fe316114a355).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_enum_optional](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1224)

- [`document\binary\mpack_node_error`](../../docs/core_catalog/bindings/document.lm2#L5700)

  Returns the error state of the node's tree.

  **Call shape [`mpack_node_error`](../../docs/core_catalog/bindings/document.lm2#L5700):**

  ```lm2
  document\binary\mpack\mpack_node_error(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-node.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-619)

  Source: [mpack-node.h:616](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L616) · [mpack-node.h:619](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L619)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_530e32f60811d25b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_error](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L619)

- [`document\binary\mpack_node_exttype`](../../docs/core_catalog/bindings/document.lm2#L5683)

  Returns the extension type of the given ext node.

  **Call shape [`mpack_node_exttype`](../../docs/core_catalog/bindings/document.lm2#L5683):**

  ```lm2
  document\binary\mpack\mpack_node_exttype(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2246)

  Source: [mpack-node.h:964](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L964) · [mpack-node.h:971](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L971)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_16da897cde454de5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_exttype](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L971)

- [`document\binary\mpack_node_false`](../../docs/core_catalog/bindings/document.lm2#L5885)

  Checks if the given node is of bool type with value false, raising mpack_error_type otherwise.

  **Call shape [`mpack_node_false`](../../docs/core_catalog/bindings/document.lm2#L5885):**

  ```lm2
  document\binary\mpack\mpack_node_false(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1986)

  Source: [mpack-node.h:745](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L745) · [mpack-node.h:749](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L749)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_164f4814c9a716d7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_false](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L749)

- [`document\binary\mpack_node_flag_error`](../../docs/core_catalog/bindings/document.lm2#L3052)

  Places the node's tree in the given error state, calling the error callback if one is set.

  **Call shape [`mpack_node_flag_error`](../../docs/core_catalog/bindings/document.lm2#L3052):**

  ```lm2
  document\binary\mpack\mpack_node_flag_error(input_node input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1249)

  Source: [mpack-node.c:1245](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.c#L1245) · [mpack-node.h:604](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L604)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_287311ae38ac5d6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_flag_error](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L614)

- [`document\binary\mpack_node_is_missing`](../../docs/core_catalog/bindings/document.lm2#L5747)

  Returns true if the given node handle indicates a missing node; false otherwise.

  **Call shape [`mpack_node_is_missing`](../../docs/core_catalog/bindings/document.lm2#L5747):**

  ```lm2
  document\binary\mpack\mpack_node_is_missing(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1948)

  Source: [mpack-node.h:709](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L709) · [mpack-node.h:715](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L715)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_80aa5a21cf072030).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_is_missing](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L715)

- [`document\binary\mpack_node_is_nil`](../../docs/core_catalog/bindings/document.lm2#L5753)

  Returns true if the given node is a nil node; false otherwise.

  **Call shape [`mpack_node_is_nil`](../../docs/core_catalog/bindings/document.lm2#L5753):**

  ```lm2
  document\binary\mpack\mpack_node_is_nil(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1940)

  Source: [mpack-node.h:701](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L701) · [mpack-node.h:707](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L707)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e215a315c702297c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_is_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L707)

- [`document\binary\mpack_node_map_contains_cstr`](../../docs/core_catalog/bindings/document.lm2#L2937)

  Returns true if the given node map contains exactly one entry with the given null-terminated string key.

  **Call shape [`mpack_node_map_contains_cstr`](../../docs/core_catalog/bindings/document.lm2#L2937):**

  ```lm2
  document\binary\mpack\mpack_node_map_contains_cstr(input_node input_cstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1896)

  Source: [mpack-node.h:1444](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1444) · [mpack-node.h:1454](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1454)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7aee2ef055431f3a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_contains_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1454)

- [`document\binary\mpack_node_map_contains_str`](../../docs/core_catalog/bindings/document.lm2#L3004)

  Returns true if the given node map contains exactly one entry with the given string key.

  **Call shape [`mpack_node_map_contains_str`](../../docs/core_catalog/bindings/document.lm2#L3004):**

  ```lm2
  document\binary\mpack\mpack_node_map_contains_str(input_node input_str input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1892)

  Source: [mpack-node.h:1432](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1432) · [mpack-node.h:1442](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1442)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9b48f7ccf16fea57).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_contains_str](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1442)

- [`document\binary\mpack_node_map_count`](../../docs/core_catalog/bindings/document.lm2#L5777)

  Returns the number of key/value pairs in the given map node. Raises mpack_error_type and returns 0 if the given node is not a map.

  **Call shape [`mpack_node_map_count`](../../docs/core_catalog/bindings/document.lm2#L5777):**

  ```lm2
  document\binary\mpack\mpack_node_map_count(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2364)

  Source: [mpack-node.h:1249](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1249) · [mpack-node.h:1253](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1253)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e1688af0beb96e2f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_count](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1253)

- [`document\binary\mpack_node_map_cstr`](../../docs/core_catalog/bindings/document.lm2#L2915)

  Returns the value node in the given map for the given null-terminated string key.

  **Result:** The value node for the given key, or a nil node in case of error

  **Call shape [`mpack_node_map_cstr`](../../docs/core_catalog/bindings/document.lm2#L2915):**

  ```lm2
  document\binary\mpack\mpack_node_map_cstr(input_node input_cstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1874)

  Source: [mpack-node.h:1374](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1374) · [mpack-node.h:1389](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1389)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_62e5d3015c2fde2a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1389)

- [`document\binary\mpack_node_map_cstr_optional`](../../docs/core_catalog/bindings/document.lm2#L2925)

  Returns the value node in the given map for the given null-terminated string key, or a missing node if the map does not contain the given key.

  **Result:** The value node for the given key, or a missing node if the key does
  not exist, or a nil node in case of error

  **Call shape [`mpack_node_map_cstr_optional`](../../docs/core_catalog/bindings/document.lm2#L2925):**

  ```lm2
  document\binary\mpack\mpack_node_map_cstr_optional(input_node input_cstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1879)

  Source: [mpack-node.h:1391](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1391) · [mpack-node.h:1406](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1406)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5dbf72629ba11efd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_cstr_optional](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1406)

- [`document\binary\mpack_node_map_key_at`](../../docs/core_catalog/bindings/document.lm2#L3175)

  Returns the key node in the given map at the given index.

  **Call shape [`mpack_node_map_key_at`](../../docs/core_catalog/bindings/document.lm2#L3175):**

  ```lm2
  document\binary\mpack\mpack_node_map_key_at(input_node input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2394)

  Source: [mpack-node.h:1255](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1255) · [mpack-node.h:1263](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1263)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_50280feed42a49a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_key_at](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1263)

- [`document\binary\mpack_node_map_str`](../../docs/core_catalog/bindings/document.lm2#L2979)

  Returns the value node in the given map for the given string key.

  **Result:** The value node for the given key, or a nil node in case of error

  **Call shape [`mpack_node_map_str`](../../docs/core_catalog/bindings/document.lm2#L2979):**

  ```lm2
  document\binary\mpack\mpack_node_map_str(input_node input_str input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1866)

  Source: [mpack-node.h:1341](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1341) · [mpack-node.h:1355](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1355)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_be5967df3d5709d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_str](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1355)

- [`document\binary\mpack_node_map_str_optional`](../../docs/core_catalog/bindings/document.lm2#L2990)

  Returns the value node in the given map for the given string key, or a missing node if the map does not contain the given key.

  **Result:** The value node for the given key, or a missing node if the key does
  not exist, or a nil node in case of error

  **Call shape [`mpack_node_map_str_optional`](../../docs/core_catalog/bindings/document.lm2#L2990):**

  ```lm2
  document\binary\mpack\mpack_node_map_str_optional(input_node input_str input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1870)

  Source: [mpack-node.h:1357](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1357) · [mpack-node.h:1372](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1372)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_3bc6b4d00a11c600).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_str_optional](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1372)

- [`document\binary\mpack_node_map_value_at`](../../docs/core_catalog/bindings/document.lm2#L3182)

  Returns the value node in the given map at the given index.

  **Call shape [`mpack_node_map_value_at`](../../docs/core_catalog/bindings/document.lm2#L3182):**

  ```lm2
  document\binary\mpack\mpack_node_map_value_at(input_node input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2398)

  Source: [mpack-node.h:1265](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1265) · [mpack-node.h:1273](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1273)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7e696fc0231a534e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_value_at](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1273)

- [`document\binary\mpack_node_missing`](../../docs/core_catalog/bindings/document.lm2#L5891)

  Checks that the given node indicates a missing node, raising @ref mpack_error_type otherwise.

  **Call shape [`mpack_node_missing`](../../docs/core_catalog/bindings/document.lm2#L5891):**

  ```lm2
  document\binary\mpack\mpack_node_missing(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1963)

  Source: [mpack-node.h:725](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L725) · [mpack-node.h:731](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L731)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2ac2e5d68a7d174d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_missing](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L731)

- [`document\binary\mpack_node_nil`](../../docs/core_catalog/bindings/document.lm2#L5897)

  Checks that the given node is of nil type, raising `mpack_error_type` otherwise.

  **Call shape [`mpack_node_nil`](../../docs/core_catalog/bindings/document.lm2#L5897):**

  ```lm2
  document\binary\mpack\mpack_node_nil(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1956)

  Source: [mpack-node.h:717](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L717) · [mpack-node.h:723](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L723)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_33554f47e6c5a28f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L723)

- [`document\binary\mpack_node_str`](../../docs/core_catalog/bindings/document.lm2#L5588)

  Returns a pointer to the data contained by this node, ensuring the node is a string.

  **Call shape [`mpack_node_str`](../../docs/core_catalog/bindings/document.lm2#L5588):**

  ```lm2
  document\binary\mpack\mpack_node_str(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2285)

  Source: [mpack-node.h:1003](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1003) · [mpack-node.h:1018](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1018)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2a24971eefa6d957).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_str](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1018)

- [`document\binary\mpack_node_strlen`](../../docs/core_catalog/bindings/document.lm2#L5783)

  Returns the length in bytes of the given string node. This does not include any null-terminator.

  **Call shape [`mpack_node_strlen`](../../docs/core_catalog/bindings/document.lm2#L5783):**

  ```lm2
  document\binary\mpack\mpack_node_strlen(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2274)

  Source: [mpack-node.h:993](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L993) · [mpack-node.h:1001](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1001)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f0d4c2e1e347c765).

  **Further reading:** [DevDocs: strlen (related C operation)](https://devdocs.io/c/string/byte/strlen) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_strlen](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1001)

- [`document\binary\mpack_node_tag`](../../docs/core_catalog/bindings/document.lm2#L5710)

  Returns a tag describing the given node, or a nil tag if the tree is in an error state.

  **Call shape [`mpack_node_tag`](../../docs/core_catalog/bindings/document.lm2#L5710):**

  ```lm2
  document\binary\mpack\mpack_node_tag(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1253)

  Source: [mpack-node.h:623](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L623) · [mpack-node.h:627](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L627)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7656a7bc88de37c1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_tag](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L627)

- [`document\binary\mpack_node_timestamp`](../../docs/core_catalog/bindings/document.lm2#L5720)

  Returns a timestamp.

  **Call shape [`mpack_node_timestamp`](../../docs/core_catalog/bindings/document.lm2#L5720):**

  ```lm2
  document\binary\mpack\mpack_node_timestamp(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1429)

  Source: [mpack-node.c:1424](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.c#L1424) · [mpack-node.h:885](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L885)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f6d20468db03edfc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_timestamp](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L892)

- [`document\binary\mpack_node_timestamp_nanoseconds`](../../docs/core_catalog/bindings/document.lm2#L5828)

  Returns a timestamp's additional nanoseconds.

  **Result:** A nanosecond count between 0 and 999,999,999 inclusive.

  **Call shape [`mpack_node_timestamp_nanoseconds`](../../docs/core_catalog/bindings/document.lm2#L5828):**

  ```lm2
  document\binary\mpack\mpack_node_timestamp_nanoseconds(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1477)

  Source: [mpack-node.h:903](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L903) · [mpack-node.h:911](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L911)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0a65e8900c78fc0e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_timestamp_nanoseconds](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L911)

- [`document\binary\mpack_node_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L5673)

  Returns a timestamp's (signed) seconds since 1970-01-01T00:00:00Z.

  **Call shape [`mpack_node_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L5673):**

  ```lm2
  document\binary\mpack\mpack_node_timestamp_seconds(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1473)

  Source: [mpack-node.h:894](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L894) · [mpack-node.h:901](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L901)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6aa02392b4941388).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_timestamp_seconds](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L901)

- [`document\binary\mpack_node_true`](../../docs/core_catalog/bindings/document.lm2#L5915)

  Checks if the given node is of bool type with value true, raising mpack_error_type otherwise.

  **Call shape [`mpack_node_true`](../../docs/core_catalog/bindings/document.lm2#L5915):**

  ```lm2
  document\binary\mpack\mpack_node_true(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1981)

  Source: [mpack-node.h:739](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L739) · [mpack-node.h:743](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L743)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1fb98c999c4a5648).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_true](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L743)

- [`document\binary\mpack_node_type`](../../docs/core_catalog/bindings/document.lm2#L5730)

  Returns the type of the node.

  **Call shape [`mpack_node_type`](../../docs/core_catalog/bindings/document.lm2#L5730):**

  ```lm2
  document\binary\mpack\mpack_node_type(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1934)

  Source: [mpack-node.h:696](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L696) · [mpack-node.h:699](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L699)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7de0e2ff9825e9f5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_type](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L699)

- [`document\binary\mpack_node_utf8_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L3211)

  Allocates a new null-terminated string using MPACK_MALLOC() with the UTF-8 string contained by this node.

  **Result:** The allocated string, or NULL if any error occurs.

  **Call shape [`mpack_node_utf8_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L3211):**

  ```lm2
  document\binary\mpack\mpack_node_utf8_cstr_alloc(input_node input_maxsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-node.c:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1691)

  Source: [mpack-node.h:1146](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1146) · [mpack-node.h:1164](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1164)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b23aef466c03bc40).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_utf8_cstr_alloc](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1164)

- [`document\binary\mpack_tag_array`](../../docs/core_catalog/bindings/document.lm2#L2732)

  **Call shape [`mpack_tag_array`](../../docs/core_catalog/bindings/document.lm2#L2732):**

  ```lm2
  document\binary\mpack\mpack_tag_array(input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-806)

  Source: [mpack-common.h:805](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L805) · [mpack-common.h:806](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L806)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ab0a9b87d158aeeb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_array](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L806)

- [`document\binary\mpack_tag_array_count`](../../docs/core_catalog/bindings/document.lm2#L6576)

  Gets the number of elements in an array tag.

  **Call shape [`mpack_tag_array_count`](../../docs/core_catalog/bindings/document.lm2#L6576):**

  ```lm2
  document\binary\mpack\mpack_tag_array_count(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-536)

  Source: [mpack-common.h:528](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L528) · [mpack-common.h:536](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L536)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_16462462601c975c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_array_count](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L536)

- [`document\binary\mpack_tag_make_array`](../../docs/core_catalog/bindings/document.lm2#L6883)

  Generates an array tag.

  **Call shape [`mpack_tag_make_array`](../../docs/core_catalog/bindings/document.lm2#L6883):**

  ```lm2
  document\binary\mpack\mpack_tag_make_array(input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-374)

  Source: [mpack-common.h:373](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L373) · [mpack-common.h:374](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L374)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_25667c6f7a638ca4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_array](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L374)

- [`document\binary\mpack_tag_make_map`](../../docs/core_catalog/bindings/document.lm2#L6889)

  Generates a map tag.

  **Call shape [`mpack_tag_make_map`](../../docs/core_catalog/bindings/document.lm2#L6889):**

  ```lm2
  document\binary\mpack\mpack_tag_make_map(input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-382)

  Source: [mpack-common.h:381](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L381) · [mpack-common.h:382](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fa7175142e48da1b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_map](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L382)

- [`document\binary\mpack_tag_map`](../../docs/core_catalog/bindings/document.lm2#L2737)

  **Call shape [`mpack_tag_map`](../../docs/core_catalog/bindings/document.lm2#L2737):**

  ```lm2
  document\binary\mpack\mpack_tag_map(input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-811)

  Source: [mpack-common.h:810](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L810) · [mpack-common.h:811](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L811)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d8276d3be225a146).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_map](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L811)

- [`document\binary\mpack_tag_map_count`](../../docs/core_catalog/bindings/document.lm2#L6600)

  Gets the number of key-value pairs in a map tag.

  **Call shape [`mpack_tag_map_count`](../../docs/core_catalog/bindings/document.lm2#L6600):**

  ```lm2
  document\binary\mpack\mpack_tag_map_count(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-549)

  Source: [mpack-common.h:541](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L541) · [mpack-common.h:549](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_20d93423fcb376bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_map_count](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L549)

<a id="example-capi_16462462601c975c"></a>
#### Call template: `document\binary\mpack_tag_array_count`

Read the element count from a valid array tag.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @document\binary\mpack\mpack_tag_t: tag
        return: uint32_t
        run:
            return: document\binary\mpack_tag_array_count(tag)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `tag` | An mpack_tag_t made by mpack_tag_array(3), with type mpack_type_array. |

Conditions of this example:

- Admit the exact tag layout; the function asserts the array tag kind, so a different tag kind is not a valid fixture.

The check expects the native result: `3`.

[LMX example](../../docs/core_catalog/bindings/archives_mpack.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/archives_mpack.help.lm2#L60)

Test execution status: `NOT_RUN`.

### Strings and binary values

| Arguments | Meaning and use |
| --- | --- |
| `ctx` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `value`, `obj`, `tag` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `length`, `buffer`, `buflen`, `next`, `size`, `result` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |
| `data`, `type`, `exttype`, `string`, `flags` | Text/bytes and their type, extension code or semantic tag. Flags and limits select representation and the permitted range. |

- [`document\binary\cbor_value_begin_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L16042)

  **Call shape [`cbor_value_begin_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L16042):**

  ```lm2
  document\binary\tinycbor\cbor_value_begin_string_iteration(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-533)

  Source: [cbor.h:533](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L533)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_aad7518bc060bdde).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_begin_string_iteration](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L533)

- [`document\binary\cbor_value_calculate_string_length`](../../docs/core_catalog/bindings/document.lm2#L15889)

  Calculates the length of the byte or text string that `value` points to and stores it in `len.` If the iterator `value` does not point to a text string or a byte string, the behaviour is undefined, so checking with \ref cbor_value_get_type, with `cbor_value_is_text_string` or \ref cbor_value_is_byte_string is recommended.

  **Call shape [`cbor_value_calculate_string_length`](../../docs/core_catalog/bindings/document.lm2#L15889):**

  ```lm2
  document\binary\tinycbor\cbor_value_calculate_string_length(input_value input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cborparser.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-954)

  Source: [cborparser.c:936](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L936) · [cbor.h:491](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L491)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_096c8c82958c03c6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_calculate_string_length](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L491)

- [`document\binary\cbor_value_copy_byte_string`](../../docs/core_catalog/bindings/document.lm2#L15953)

  **Call shape [`cbor_value_copy_byte_string`](../../docs/core_catalog/bindings/document.lm2#L15953):**

  ```lm2
  document\binary\tinycbor\cbor_value_copy_byte_string(input_value input_buffer input_buflen input_next)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-499)

  Source: [cbor.h:499](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L499)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_05cab97bd7031e86).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_copy_byte_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L499)

- [`document\binary\cbor_value_copy_text_string`](../../docs/core_catalog/bindings/document.lm2#L15743)

  **Call shape [`cbor_value_copy_text_string`](../../docs/core_catalog/bindings/document.lm2#L15743):**

  ```lm2
  document\binary\tinycbor\cbor_value_copy_text_string(input_value input_buffer input_buflen input_next)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-493)

  Source: [cbor.h:493](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L493)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_d0c93f6cd720fd8a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_copy_text_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L493)

- [`document\binary\cbor_value_dup_byte_string`](../../docs/core_catalog/bindings/document.lm2#L15863)

  **Call shape [`cbor_value_dup_byte_string`](../../docs/core_catalog/bindings/document.lm2#L15863):**

  ```lm2
  document\binary\tinycbor\cbor_value_dup_byte_string(input_value input_buffer input_buflen input_next)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-512)

  Source: [cbor.h:512](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_e9508f1d1f19ca9e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_dup_byte_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L512)

- [`document\binary\cbor_value_dup_text_string`](../../docs/core_catalog/bindings/document.lm2#L15847)

  **Call shape [`cbor_value_dup_text_string`](../../docs/core_catalog/bindings/document.lm2#L15847):**

  ```lm2
  document\binary\tinycbor\cbor_value_dup_text_string(input_value input_buffer input_buflen input_next)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-506)

  Source: [cbor.h:506](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L506)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_02b53f8dda3c1959).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_dup_text_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L506)

- [`document\binary\cbor_value_is_byte_string`](../../docs/core_catalog/bindings/document.lm2#L16124)

  Strings

  **Call shape [`cbor_value_is_byte_string`](../../docs/core_catalog/bindings/document.lm2#L16124):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_byte_string(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-468)

  Source: [cbor.h:467](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L467) · [cbor.h:468](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L468)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_a67b2cea9c83f642).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_byte_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L468)

- [`document\binary\cbor_value_is_text_string`](../../docs/core_catalog/bindings/document.lm2#L16184)

  **Call shape [`cbor_value_is_text_string`](../../docs/core_catalog/bindings/document.lm2#L16184):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_text_string(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-470)

  Source: [cbor.h:470](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L470)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_ca664bb3647a78a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_text_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L470)

- [`document\binary\cbor_value_string_iteration_at_end`](../../docs/core_catalog/bindings/document.lm2#L16204)

  **Call shape [`cbor_value_string_iteration_at_end`](../../docs/core_catalog/bindings/document.lm2#L16204):**

  ```lm2
  document\binary\tinycbor\cbor_value_string_iteration_at_end(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-526)

  Source: [cbor.h:526](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L526)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_015f229ff25f7b26).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_string_iteration_at_end](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L526)

- [`document\binary\cbor_value_text_string_equals`](../../docs/core_catalog/bindings/document.lm2#L15672)

  Compares the entry `value` with the string `string` and stores the result in `result.` If the value is different from `string` `result` will contain `false.`

  **Call shape [`cbor_value_text_string_equals`](../../docs/core_catalog/bindings/document.lm2#L15672):**

  ```lm2
  document\binary\tinycbor\cbor_value_text_string_equals(input_value input_string input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cborparser.c:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-1314)

  Source: [cborparser.c:1296](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L1296) · [cbor.h:562](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L562)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_71903a288229a3c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_text_string_equals](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L562)

- [`document\binary\cbor_value_to_pretty_stream`](../../docs/core_catalog/bindings/document.lm2#L15251)

  Converts the current CBOR type pointed by `value` to its textual representation and writes it to the stream by calling the `streamFunction.` If an error occurs, this function returns an error code similar to CborParsing.

  **Call shape [`cbor_value_to_pretty_stream`](../../docs/core_catalog/bindings/document.lm2#L15251):**

  ```lm2
  document\binary\tinycbor\cbor_value_to_pretty_stream(input_streamFunction input_token input_value input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cborpretty.c:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty.c&lang=en#line-578)

  Source: [cborpretty.c:558](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborpretty.c#L558) · [cbor.h:706](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L706)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2074081b3bf81f81).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_to_pretty_stream](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L706)

- [`document\binary\cmp_object_as_bin`](../../docs/core_catalog/bindings/document.lm2#L2105)

  **Call shape [`cmp_object_as_bin`](../../docs/core_catalog/bindings/document.lm2#L2105):**

  ```lm2
  document\binary\cmp\cmp_object_as_bin(input_obj input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3455)

  Source: [cmp.h:545](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L545)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3f4e9f8a777e8c8f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_bin](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L545)

- [`document\binary\cmp_object_as_ext`](../../docs/core_catalog/bindings/document.lm2#L2052)

  **Call shape [`cmp_object_as_ext`](../../docs/core_catalog/bindings/document.lm2#L2052):**

  ```lm2
  document\binary\cmp\cmp_object_as_ext(input_obj input_type input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3491)

  Source: [cmp.h:548](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L548)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_099616cade140962).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_ext](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L548)

- [`document\binary\cmp_object_as_str`](../../docs/core_catalog/bindings/document.lm2#L2117)

  **Call shape [`cmp_object_as_str`](../../docs/core_catalog/bindings/document.lm2#L2117):**

  ```lm2
  document\binary\cmp\cmp_object_as_str(input_obj input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3442)

  Source: [cmp.h:544](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L544)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_fa39518565586329).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_str](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L544)

- [`document\binary\cmp_object_is_bin`](../../docs/core_catalog/bindings/document.lm2#L2223)

  **Call shape [`cmp_object_is_bin`](../../docs/core_catalog/bindings/document.lm2#L2223):**

  ```lm2
  document\binary\cmp\cmp_object_is_bin(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3174)

  Source: [cmp.h:526](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L526)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_f72b4aa6c9a1cfce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_bin](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L526)

- [`document\binary\cmp_object_is_ext`](../../docs/core_catalog/bindings/document.lm2#L2243)

  **Call shape [`cmp_object_is_ext`](../../docs/core_catalog/bindings/document.lm2#L2243):**

  ```lm2
  document\binary\cmp\cmp_object_is_ext(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3207)

  Source: [cmp.h:529](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_01aefe347850432f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_ext](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L529)

- [`document\binary\cmp_object_is_str`](../../docs/core_catalog/bindings/document.lm2#L2289)

  **Call shape [`cmp_object_is_str`](../../docs/core_catalog/bindings/document.lm2#L2289):**

  ```lm2
  document\binary\cmp\cmp_object_is_str(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3162)

  Source: [cmp.h:525](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L525)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1ac5dff37f26a81e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_str](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L525)

- [`document\binary\cmp_object_to_bin`](../../docs/core_catalog/bindings/document.lm2#L1253)

  **Call shape [`cmp_object_to_bin`](../../docs/core_catalog/bindings/document.lm2#L1253):**

  ```lm2
  document\binary\cmp\cmp_object_to_bin(input_ctx input_obj input_data input_buf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3536)

  Source: [cmp.h:551](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L551)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_e546ee344773b4e7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_to_bin](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L551)

- [`document\binary\cmp_object_to_str`](../../docs/core_catalog/bindings/document.lm2#L1269)

  **Call shape [`cmp_object_to_str`](../../docs/core_catalog/bindings/document.lm2#L1269):**

  ```lm2
  document\binary\cmp\cmp_object_to_str(input_ctx input_obj input_data input_buf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3509)

  Source: [cmp.h:550](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L550)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_052002edec359ef7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_to_str](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L550)

- [`document\binary\mpack_tag_bin`](../../docs/core_catalog/bindings/document.lm2#L2746)

  **Call shape [`mpack_tag_bin`](../../docs/core_catalog/bindings/document.lm2#L2746):**

  ```lm2
  document\binary\mpack\mpack_tag_bin(input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-821)

  Source: [mpack-common.h:820](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L820) · [mpack-common.h:821](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L821)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_45a6f9a1a3683af5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_bin](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L821)

- [`document\binary\mpack_tag_bin_length`](../../docs/core_catalog/bindings/document.lm2#L6582)

  Gets the length in bytes of a bin-type tag.

  **Call shape [`mpack_tag_bin_length`](../../docs/core_catalog/bindings/document.lm2#L6582):**

  ```lm2
  document\binary\mpack\mpack_tag_bin_length(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-575)

  Source: [mpack-common.h:567](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L567) · [mpack-common.h:575](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L575)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ddda060de90c8e35).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_bin_length](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L575)

- [`document\binary\mpack_tag_bytes`](../../docs/core_catalog/bindings/document.lm2#L6588)

  Gets the length in bytes of a str-, bin- or ext-type tag.

  **Call shape [`mpack_tag_bytes`](../../docs/core_catalog/bindings/document.lm2#L6588):**

  ```lm2
  document\binary\mpack\mpack_tag_bytes(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-623)

  Source: [mpack-common.h:612](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L612) · [mpack-common.h:623](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L623)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_11dc1d7811d71460).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_bytes](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L623)

- [`document\binary\mpack_tag_ext`](../../docs/core_catalog/bindings/document.lm2#L2888)

  **Call shape [`mpack_tag_ext`](../../docs/core_catalog/bindings/document.lm2#L2888):**

  ```lm2
  document\binary\mpack\mpack_tag_ext(input_exttype input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-827)

  Source: [mpack-common.h:826](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L826) · [mpack-common.h:827](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L827)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cc52c2d0211f2529).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_ext](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L827)

- [`document\binary\mpack_tag_ext_exttype`](../../docs/core_catalog/bindings/document.lm2#L6546)

  Gets the extension type (exttype) of an ext-type tag.

  **Call shape [`mpack_tag_ext_exttype`](../../docs/core_catalog/bindings/document.lm2#L6546):**

  ```lm2
  document\binary\mpack\mpack_tag_ext_exttype(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-606)

  Source: [mpack-common.h:596](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L596) · [mpack-common.h:606](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L606)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_45c40b305d178bf6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_ext_exttype](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L606)

- [`document\binary\mpack_tag_ext_length`](../../docs/core_catalog/bindings/document.lm2#L6594)

  Gets the length in bytes of an ext-type tag.

  **Call shape [`mpack_tag_ext_length`](../../docs/core_catalog/bindings/document.lm2#L6594):**

  ```lm2
  document\binary\mpack\mpack_tag_ext_length(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-591)

  Source: [mpack-common.h:581](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L581) · [mpack-common.h:591](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L591)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b413c11326296a00).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_ext_length](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L591)

- [`document\binary\mpack_tag_make_bin`](../../docs/core_catalog/bindings/document.lm2#L6899)

  Generates a bin tag.

  **Call shape [`mpack_tag_make_bin`](../../docs/core_catalog/bindings/document.lm2#L6899):**

  ```lm2
  document\binary\mpack\mpack_tag_make_bin(input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-398)

  Source: [mpack-common.h:397](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L397) · [mpack-common.h:398](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L398)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6fa76d440c8a4648).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_bin](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L398)

- [`document\binary\mpack_tag_make_ext`](../../docs/core_catalog/bindings/document.lm2#L2901)

  Generates an ext tag.

  **Call shape [`mpack_tag_make_ext`](../../docs/core_catalog/bindings/document.lm2#L2901):**

  ```lm2
  document\binary\mpack\mpack_tag_make_ext(input_exttype input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-411)

  Source: [mpack-common.h:406](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L406) · [mpack-common.h:411](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L411)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e42ccc50ac8d0c5c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_ext](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L411)

- [`document\binary\mpack_tag_make_str`](../../docs/core_catalog/bindings/document.lm2#L6905)

  Generates a str tag.

  **Call shape [`mpack_tag_make_str`](../../docs/core_catalog/bindings/document.lm2#L6905):**

  ```lm2
  document\binary\mpack\mpack_tag_make_str(input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-390)

  Source: [mpack-common.h:389](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L389) · [mpack-common.h:390](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L390)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9e5a20e66dc63617).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_str](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L390)

- [`document\binary\mpack_tag_str`](../../docs/core_catalog/bindings/document.lm2#L2751)

  **Call shape [`mpack_tag_str`](../../docs/core_catalog/bindings/document.lm2#L2751):**

  ```lm2
  document\binary\mpack\mpack_tag_str(input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-816)

  Source: [mpack-common.h:815](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L815) · [mpack-common.h:816](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L816)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_28f0124a4cd12f88).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_str](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L816)

- [`document\binary\mpack_tag_str_length`](../../docs/core_catalog/bindings/document.lm2#L6606)

  Gets the length in bytes of a str-type tag.

  **Call shape [`mpack_tag_str_length`](../../docs/core_catalog/bindings/document.lm2#L6606):**

  ```lm2
  document\binary\mpack\mpack_tag_str_length(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-562)

  Source: [mpack-common.h:554](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L554) · [mpack-common.h:562](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L562)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_525e780db4f15c6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_str_length](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L562)

- [`document\binary\mpack_type_to_string`](../../docs/core_catalog/bindings/document.lm2#L6103)

  Converts an MPack type to a string. This function returns an empty string when MPACK_DEBUG is not set.

  **Call shape [`mpack_type_to_string`](../../docs/core_catalog/bindings/document.lm2#L6103):**

  ```lm2
  document\binary\mpack\mpack_type_to_string(input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-common.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-52)

  Source: [mpack-common.h:210](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L210) · [mpack-common.h:214](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fc0210441f572c98).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_type_to_string](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L214)

### Types, tags and empty values

| Arguments | Meaning and use |
| --- | --- |
| `it`, `ctx`, `tree`, `pUOutBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `obj`, `value`, `it`, `tag` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `buffer`, `buffer_size`, `out` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |
| `data`, `uValue`, `prefix`, `prefix_size`, `limit`, `flags` | Text/bytes and their type, extension code or semantic tag. Flags and limits select representation and the permitted range. |

- [`document\binary\UsefulBuf_IsEmpty`](../../docs/core_catalog/bindings/document.lm2#L8497)

  Check if a `UsefulBuf` is empty or not.

  **Result:** 1 if it is empty, 0 if not.

  An "empty" `UsefulBuf` is one that has a value and can be
  considered to be set, but that value is of zero length.  It is
  empty when `len` is zero. It doesn't matter what the `ptr` is.

  Many uses will not need to clearly distinguish a `NULL` @ref
  UsefulBuf from an empty one and can have the `ptr` `NULL` and the

  **Call shape [`UsefulBuf_IsEmpty`](../../docs/core_catalog/bindings/document.lm2#L8497):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsEmpty(input_UB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1794)

  Source: [UsefulBuf.h:355](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L355) · [UsefulBuf.h:372](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L372)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_240580e68d9c26ab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_IsEmpty](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L372)

- [`document\binary\UsefulBuf_IsEmptyC`](../../docs/core_catalog/bindings/document.lm2#L8468)

  Check if a `UsefulBufC` is empty or not.

  **Result:** 1 if it is empty, 0 if not.

  **Call shape [`UsefulBuf_IsEmptyC`](../../docs/core_catalog/bindings/document.lm2#L8468):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsEmptyC(input_UB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1800)

  Source: [UsefulBuf.h:375](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L375) · [UsefulBuf.h:382](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e14c215edcdfe043).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_IsEmptyC](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L382)

- [`document\binary\UsefulBuf_IsNULL`](../../docs/core_catalog/bindings/document.lm2#L8504)

  Check if a `UsefulBuf` is `NULLUsefulBuf` or not.

  **Result:** 1 if it is `NULLUsefulBuf`, 0 if not.

  **Call shape [`UsefulBuf_IsNULL`](../../docs/core_catalog/bindings/document.lm2#L8504):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsNULL(input_UB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1782)

  Source: [UsefulBuf.h:335](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L335) · [UsefulBuf.h:342](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ff1bab28f9e7be11).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_IsNULL](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L342)

- [`document\binary\UsefulBuf_IsNULLC`](../../docs/core_catalog/bindings/document.lm2#L8475)

  Check if a `UsefulBufC` is `NULLUsefulBufC` or not.

  **Result:** 1 if it is `NULLUsefulBufC`, 0 if not.

  **Call shape [`UsefulBuf_IsNULLC`](../../docs/core_catalog/bindings/document.lm2#L8475):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsNULLC(input_UB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1788)

  Source: [UsefulBuf.h:345](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L345) · [UsefulBuf.h:352](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L352)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c1c0284a609bdf33).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_IsNULLC](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L352)

- [`document\binary\UsefulBuf_IsNULLOrEmpty`](../../docs/core_catalog/bindings/document.lm2#L8511)

  Check if a `UsefulBuf` is `NULLUsefulBuf` or empty.

  **Result:** 1 if it is either `NULLUsefulBuf` or empty, 0 if not.

  **Call shape [`UsefulBuf_IsNULLOrEmpty`](../../docs/core_catalog/bindings/document.lm2#L8511):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsNULLOrEmpty(input_UB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1806)

  Source: [UsefulBuf.h:385](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L385) · [UsefulBuf.h:392](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L392)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d8e717f5f0a78fda).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_IsNULLOrEmpty](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L392)

- [`document\binary\UsefulBuf_IsNULLOrEmptyC`](../../docs/core_catalog/bindings/document.lm2#L8482)

  Check if a `UsefulBufC` is `NULLUsefulBufC` or empty.

  **Result:** 1 if it is either `NULLUsefulBufC` or empty, 0 if not.

  **Call shape [`UsefulBuf_IsNULLOrEmptyC`](../../docs/core_catalog/bindings/document.lm2#L8482):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsNULLOrEmptyC(input_UB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1812)

  Source: [UsefulBuf.h:395](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L395) · [UsefulBuf.h:402](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L402)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_4958fcbcba68b184).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_IsNULLOrEmptyC](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L402)

- [`document\binary\UsefulBuf_IsValue`](../../docs/core_catalog/bindings/document.lm2#L8824)

  Find first byte that is not a particular byte value.

  **Result:** Offset of first byte that isn't `uValue` or

  **Call shape [`UsefulBuf_IsValue`](../../docs/core_catalog/bindings/document.lm2#L8824):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsValue(input_UB input_uValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [UsefulBuf.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-113)

  Source: [UsefulBuf.c:110](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L110) · [UsefulBuf.h:629](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L629)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_740c9239e8013182).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulBuf_IsValue](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L647)

- [`document\binary\UsefulOutBuf_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L14221)

  Returns 1 if buffer given to UsefulOutBuf_Init() was `NULL.`

  **Result:** 1 if buffer given to UsefulOutBuf_Init() was `NULL.`

  Giving a `NULL` output buffer to UsefulOutBuf_Init() is used when
  just calculating the length of the encoded data.

  **Call shape [`UsefulOutBuf_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L14221):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_IsBufferNULL(input_pUOutBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [UsefulBuf.h:2260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-2260)

  Source: [UsefulBuf.h:1301](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1301) · [UsefulBuf.h:1311](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1311)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_18ecc524cbac5131).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: qcbor: UsefulOutBuf_IsBufferNULL](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1311)

- [`document\binary\cbor_value_at_end`](../../docs/core_catalog/bindings/document.lm2#L16088)

  **Call shape [`cbor_value_at_end`](../../docs/core_catalog/bindings/document.lm2#L16088):**

  ```lm2
  document\binary\tinycbor\cbor_value_at_end(input_it)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-360)

  Source: [cbor.h:360](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L360)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_1af0653482f65322).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_at_end](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L360)

- [`document\binary\cbor_value_is_length_known`](../../docs/core_catalog/bindings/document.lm2#L16151)

  **Call shape [`cbor_value_is_length_known`](../../docs/core_catalog/bindings/document.lm2#L16151):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_length_known(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-453)

  Source: [cbor.h:453](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L453)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_c1957140e474c03a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_length_known](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L453)

- [`document\binary\cbor_value_is_null`](../../docs/core_catalog/bindings/document.lm2#L16167)

  Null & undefined type

  **Call shape [`cbor_value_is_null`](../../docs/core_catalog/bindings/document.lm2#L16167):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_null(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-385)

  Source: [cbor.h:384](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L384) · [cbor.h:385](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L385)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_af63011461e99dd4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_null](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L385)

- [`document\binary\cbor_value_is_simple_type`](../../docs/core_catalog/bindings/document.lm2#L16173)

  Simple types

  **Call shape [`cbor_value_is_simple_type`](../../docs/core_catalog/bindings/document.lm2#L16173):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_simple_type(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-401)

  Source: [cbor.h:400](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L400) · [cbor.h:401](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_ebcbf7e0173784de).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_simple_type](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L401)

- [`document\binary\cbor_value_is_tag`](../../docs/core_catalog/bindings/document.lm2#L16179)

  Tags

  **Call shape [`cbor_value_is_tag`](../../docs/core_catalog/bindings/document.lm2#L16179):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_tag(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-457)

  Source: [cbor.h:456](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L456) · [cbor.h:457](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_71b4abcc695ccfdd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_tag](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L457)

- [`document\binary\cbor_value_is_undefined`](../../docs/core_catalog/bindings/document.lm2#L16189)

  **Call shape [`cbor_value_is_undefined`](../../docs/core_catalog/bindings/document.lm2#L16189):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_undefined(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-387)

  Source: [cbor.h:387](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L387)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_c9809536c609ebe4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_undefined](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L387)

- [`document\binary\cbor_value_is_valid`](../../docs/core_catalog/bindings/document.lm2#L16199)

  **Call shape [`cbor_value_is_valid`](../../docs/core_catalog/bindings/document.lm2#L16199):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_valid(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-379)

  Source: [cbor.h:379](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L379)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_e5d715e8e5b394f8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_is_valid](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L379)

- [`document\binary\cbor_value_reparse`](../../docs/core_catalog/bindings/document.lm2#L16026)

  const uint8_t *cbor_value_get_next_byte(const CborValue *it)

  **Call shape [`cbor_value_reparse`](../../docs/core_catalog/bindings/document.lm2#L16026):**

  ```lm2
  document\binary\tinycbor\cbor_value_reparse(input_it)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cborparser.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-397)

  Source: [cborparser.c:372](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L372) · [cbor.h:364](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L364)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_fe7dea9d4c6a1870).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_reparse](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L364)

- [`document\binary\cbor_value_skip_tag`](../../docs/core_catalog/bindings/document.lm2#L16033)

  Advances the CBOR value `it` until it no longer points to a tag. If `it` is already not pointing to a tag, then this function returns it unchanged.

  **Call shape [`cbor_value_skip_tag`](../../docs/core_catalog/bindings/document.lm2#L16033):**

  ```lm2
  document\binary\tinycbor\cbor_value_skip_tag(input_it)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cborparser.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-542)

  Source: [cborparser.c:533](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L533) · [cbor.h:465](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L465)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_87b6c7149ae690cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_skip_tag](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L465)

- [`document\binary\cbor_value_to_pretty`](../../docs/core_catalog/bindings/document.lm2#L15611)

  **Call shape [`cbor_value_to_pretty`](../../docs/core_catalog/bindings/document.lm2#L15611):**

  ```lm2
  document\binary\tinycbor\cbor_value_to_pretty(input_out input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cbor.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-712)

  Source: [cbor.h:712](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L712)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_49b1d2618442d29d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_to_pretty](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L712)

- [`document\binary\cbor_value_validate`](../../docs/core_catalog/bindings/document.lm2#L15968)

  Performs a full validation, controlled by the `flags` options, of the CBOR stream pointed by `it` and returns the error it found. If no error was found, it returns CborNoError and the application can iterate over the items with certainty that no errors will appear during parsing.

  **Call shape [`cbor_value_validate`](../../docs/core_catalog/bindings/document.lm2#L15968):**

  ```lm2
  document\binary\tinycbor\cbor_value_validate(input_it input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cborvalidation.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborvalidation.c&lang=en#line-640)

  Source: [cborvalidation.c:626](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborvalidation.c#L626) · [cbor.h:680](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L680)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_d1d1b3736292a29c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_validate](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L680)

- [`document\binary\cbor_value_validate_basic`](../../docs/core_catalog/bindings/document.lm2#L16070)

  Performs a basic validation of the CBOR stream pointed by `it` and returns the error it found. If no error was found, it returns CborNoError and the application can iterate over the items with certainty that no other errors will appear during parsing.

  **Call shape [`cbor_value_validate_basic`](../../docs/core_catalog/bindings/document.lm2#L16070):**

  ```lm2
  document\binary\tinycbor\cbor_value_validate_basic(input_it)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cborparser.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-433)

  Source: [cborparser.c:414](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L414) · [cbor.h:358](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L358)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_f6842a0b06e031f2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: CBOR](https://en.wikipedia.org/wiki/CBOR) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: tinycbor: cbor_value_validate_basic](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L358)

- [`document\binary\cmp_object_as_char`](../../docs/core_catalog/bindings/document.lm2#L2038)

  **Call shape [`cmp_object_as_char`](../../docs/core_catalog/bindings/document.lm2#L2038):**

  ```lm2
  document\binary\cmp\cmp_object_as_char(input_obj input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3223)

  Source: [cmp.h:531](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L531)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_b55fc75e15ec4e10).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_char](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L531)

- [`document\binary\cmp_object_as_long`](../../docs/core_catalog/bindings/document.lm2#L2020)

  **Call shape [`cmp_object_as_long`](../../docs/core_catalog/bindings/document.lm2#L2020):**

  ```lm2
  document\binary\cmp\cmp_object_as_long(input_obj input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3301)

  Source: [cmp.h:534](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L534)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_0fc31368ad0faa54).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_long](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L534)

- [`document\binary\cmp_object_as_short`](../../docs/core_catalog/bindings/document.lm2#L1996)

  **Call shape [`cmp_object_as_short`](../../docs/core_catalog/bindings/document.lm2#L1996):**

  ```lm2
  document\binary\cmp\cmp_object_as_short(input_obj input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3243)

  Source: [cmp.h:532](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L532)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d654b1afb8f02b91).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_short](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L532)

- [`document\binary\cmp_object_as_uchar`](../../docs/core_catalog/bindings/document.lm2#L2147)

  **Call shape [`cmp_object_as_uchar`](../../docs/core_catalog/bindings/document.lm2#L2147):**

  ```lm2
  document\binary\cmp\cmp_object_as_uchar(input_obj input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3343)

  Source: [cmp.h:536](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L536)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3007fc834a02c3ff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_uchar](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L536)

- [`document\binary\cmp_object_as_ulong`](../../docs/core_catalog/bindings/document.lm2#L2135)

  **Call shape [`cmp_object_as_ulong`](../../docs/core_catalog/bindings/document.lm2#L2135):**

  ```lm2
  document\binary\cmp\cmp_object_as_ulong(input_obj input_u)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3385)

  Source: [cmp.h:539](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L539)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_6d6babbc95cdf40b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_ulong](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L539)

- [`document\binary\cmp_object_as_ushort`](../../docs/core_catalog/bindings/document.lm2#L2076)

  **Call shape [`cmp_object_as_ushort`](../../docs/core_catalog/bindings/document.lm2#L2076):**

  ```lm2
  document\binary\cmp\cmp_object_as_ushort(input_obj input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3354)

  Source: [cmp.h:537](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L537)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_6a6599d19c1ae86e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_as_ushort](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L537)

- [`document\binary\cmp_object_is_char`](../../docs/core_catalog/bindings/document.lm2#L2233)

  **Call shape [`cmp_object_is_char`](../../docs/core_catalog/bindings/document.lm2#L2233):**

  ```lm2
  document\binary\cmp\cmp_object_is_char(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3033)

  Source: [cmp.h:511](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L511)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_ad8d08967e7cc141).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_char](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L511)

- [`document\binary\cmp_object_is_long`](../../docs/core_catalog/bindings/document.lm2#L2264)

  Inspect the type tag of an already decoded MessagePack object. The predicate accepts the signed integer encodings NEGATIVE_FIXNUM, SINT8, SINT16, SINT32 and SINT64. It does not read bytes from a stream or convert the stored value.

  **Result:** true for the five signed integer encodings listed above; false for every other type tag, including unsigned encodings.

  **C usage example:**

  ```c
  cmp_object_t object = {0};
  object.type = CMP_TYPE_SINT32;
  object.as.s32 = 42;
  bool is_signed = cmp_object_is_long(&object); /* true */
  ```

  Written usage example based on the pinned implementation and public object layout. All read fields are initialized. It has not been executed as part of the LMX adapter checks.

  **Call shape [`cmp_object_is_long`](../../docs/core_catalog/bindings/document.lm2#L2264):**

  ```lm2
  document\binary\cmp\cmp_object_is_long(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3066)

  Source: [cmp.c:3066](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.c#L3066) · [cmp.h:514](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_46221a274e9be8e1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_long](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L514)

- [`document\binary\cmp_object_is_nil`](../../docs/core_catalog/bindings/document.lm2#L2274)

  **Call shape [`cmp_object_is_nil`](../../docs/core_catalog/bindings/document.lm2#L2274):**

  ```lm2
  document\binary\cmp\cmp_object_is_nil(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3148)

  Source: [cmp.h:523](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L523)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_6a53fb22002fd686).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_nil](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L523)

- [`document\binary\cmp_object_is_short`](../../docs/core_catalog/bindings/document.lm2#L2279)

  **Call shape [`cmp_object_is_short`](../../docs/core_catalog/bindings/document.lm2#L2279):**

  ```lm2
  document\binary\cmp\cmp_object_is_short(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3043)

  Source: [cmp.h:512](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_b1f5869b26b1c635).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_short](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L512)

- [`document\binary\cmp_object_is_uchar`](../../docs/core_catalog/bindings/document.lm2#L2294)

  **Call shape [`cmp_object_is_uchar`](../../docs/core_catalog/bindings/document.lm2#L2294):**

  ```lm2
  document\binary\cmp\cmp_object_is_uchar(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3083)

  Source: [cmp.h:516](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L516)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_7bba487c44e95017).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_uchar](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L516)

- [`document\binary\cmp_object_is_ulong`](../../docs/core_catalog/bindings/document.lm2#L2309)

  **Call shape [`cmp_object_is_ulong`](../../docs/core_catalog/bindings/document.lm2#L2309):**

  ```lm2
  document\binary\cmp\cmp_object_is_ulong(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3117)

  Source: [cmp.h:519](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L519)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_ff0157105cb8d1d3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_ulong](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L519)

- [`document\binary\cmp_object_is_ushort`](../../docs/core_catalog/bindings/document.lm2#L2314)

  **Call shape [`cmp_object_is_ushort`](../../docs/core_catalog/bindings/document.lm2#L2314):**

  ```lm2
  document\binary\cmp\cmp_object_is_ushort(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:3093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-3093)

  Source: [cmp.h:517](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L517)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d1e4a15e0b84f446).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_object_is_ushort](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L517)

- [`document\binary\cmp_skip_object`](../../docs/core_catalog/bindings/document.lm2#L1191)

  Skips the next object from the backend. If that object is an array or map, this function will: - If `obj` is not `NULL`, fill in `obj` with that object - Set `ctx->error` to `SKIP_DEPTH_LIMIT_EXCEEDED_ERROR` - Return `false` Otherwise: - (Don't touch `obj`) - Return `true`

  **Call shape [`cmp_skip_object`](../../docs/core_catalog/bindings/document.lm2#L1191):**

  ```lm2
  document\binary\cmp\cmp_skip_object(input_ctx input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2715)

  Source: [cmp.h:326](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L326) · [cmp.h:336](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L336)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_5b63fc542c28038f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_skip_object](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L336)

- [`document\binary\cmp_skip_object_flat`](../../docs/core_catalog/bindings/document.lm2#L1201)

  This is similar to `cmp_skip_object`, except it tolerates flat arrays and maps. If when skipping such an array or map this function encounters another array/map, it will: - If `obj` is not `NULL`, fill in `obj` with that (nested) object - Set `ctx->error` to `SKIP_DEPTH_LIMIT_EXCEEDED_ERROR` - Return `false` Otherwise: - (Don't touch `obj`) - Return `true`

  **Call shape [`cmp_skip_object_flat`](../../docs/core_catalog/bindings/document.lm2#L1201):**

  ```lm2
  document\binary\cmp\cmp_skip_object_flat(input_ctx input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2773)

  Source: [cmp.h:338](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L338) · [cmp.h:353](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L353)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_493d9dc6212d2306).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_skip_object_flat](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L353)

- [`document\binary\cmp_skip_object_limit`](../../docs/core_catalog/bindings/document.lm2#L1216)

  WARNING: THIS FUNCTION IS DEPRECATED AND WILL BE REMOVED IN A FUTURE RELEASE

  **Call shape [`cmp_skip_object_limit`](../../docs/core_catalog/bindings/document.lm2#L1216):**

  ```lm2
  document\binary\cmp\cmp_skip_object_limit(input_ctx input_obj input_limit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2941)

  Source: [cmp.h:365](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L365) · [cmp.h:386](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L386)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_9526864fafb9fcc2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_skip_object_limit](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L386)

- [`document\binary\cmp_skip_object_no_limit`](../../docs/core_catalog/bindings/document.lm2#L2190)

  This is similar to `cmp_skip_object`, except it will continually skip nested data structures.

  **Call shape [`cmp_skip_object_no_limit`](../../docs/core_catalog/bindings/document.lm2#L2190):**

  ```lm2
  document\binary\cmp\cmp_skip_object_no_limit(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmp.c:2864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-2864)

  Source: [cmp.h:355](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L355) · [cmp.h:363](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_0db799b62e5aa7c1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: cmp: cmp_skip_object_no_limit](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L363)

- [`document\binary\mpack_node`](../../docs/core_catalog/bindings/document.lm2#L4894)

  internal functions

  **Call shape [`mpack_node`](../../docs/core_catalog/bindings/document.lm2#L4894):**

  ```lm2
  document\binary\mpack\mpack_node(input_tree input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-node.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-277)

  Source: [mpack-node.h:275](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L275) · [mpack-node.h:277](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9ba97b3760a75dc0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L277)

- [`document\binary\mpack_tag_cmp`](../../docs/core_catalog/bindings/document.lm2#L6009)

  Compares two tags with an arbitrary fixed ordering. Returns 0 if the tags are equal, a negative integer if left comes before right, or a positive integer otherwise.

  **Call shape [`mpack_tag_cmp`](../../docs/core_catalog/bindings/document.lm2#L6009):**

  ```lm2
  document\binary\mpack\mpack_tag_cmp(input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-common.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-80)

  Source: [mpack-common.h:652](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L652) · [mpack-common.h:666](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L666)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_bbc083addf5f7e75).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_cmp](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L666)

- [`document\binary\mpack_tag_debug_describe`](../../docs/core_catalog/bindings/document.lm2#L3261)

  Generates a debug string description of the given tag into the given buffer.

  **Call shape [`mpack_tag_debug_describe`](../../docs/core_catalog/bindings/document.lm2#L3261):**

  ```lm2
  document\binary\mpack\mpack_tag_debug_describe(input_tag input_buffer input_buffer_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-common.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-345)

  Source: [mpack-common.h:701](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L701) · [mpack-common.h:707](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L707)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a667dfe9e86dceb4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_debug_describe](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L707)

- [`document\binary\mpack_tag_debug_pseudo_json`](../../docs/core_catalog/bindings/document.lm2#L3279)

  Generates a json-like debug description of the given tag into the given buffer.

  **Call shape [`mpack_tag_debug_pseudo_json`](../../docs/core_catalog/bindings/document.lm2#L3279):**

  ```lm2
  document\binary\mpack\mpack_tag_debug_pseudo_json(input_tag input_buffer input_buffer_size input_prefix input_prefix_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpack-common.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-278)

  Source: [mpack-common.h:689](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L689) · [mpack-common.h:698](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L698)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cf9a7b54e64b30b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_debug_pseudo_json](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L698)

- [`document\binary\mpack_tag_equal`](../../docs/core_catalog/bindings/document.lm2#L6022)

  Compares two tags for equality. Tags are considered equal if the types are compatible and the values (for non-compound types) are equal.

  **Call shape [`mpack_tag_equal`](../../docs/core_catalog/bindings/document.lm2#L6022):**

  ```lm2
  document\binary\mpack\mpack_tag_equal(input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-684)

  Source: [mpack-common.h:668](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L668) · [mpack-common.h:684](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L684)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8496173febf5ce3e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_equal](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L684)

- [`document\binary\mpack_tag_false`](../../docs/core_catalog/bindings/document.lm2#L6178)

  **Call shape [`mpack_tag_false`](../../docs/core_catalog/bindings/document.lm2#L6178):**

  ```lm2
  document\binary\mpack\mpack_tag_false()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [mpack-common.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-777)

  Source: [mpack-common.h:776](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L776) · [mpack-common.h:777](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L777)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_3e3b359fa1ff6edb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_false](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L777)

- [`document\binary\mpack_tag_make_false`](../../docs/core_catalog/bindings/document.lm2#L6184)

  Generates a bool tag with value false.

  **Call shape [`mpack_tag_make_false`](../../docs/core_catalog/bindings/document.lm2#L6184):**

  ```lm2
  document\binary\mpack\mpack_tag_make_false()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [mpack-common.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-322)

  Source: [mpack-common.h:321](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L321) · [mpack-common.h:322](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L322)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_37ccd14beaa52601).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_false](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L322)

- [`document\binary\mpack_tag_make_nil`](../../docs/core_catalog/bindings/document.lm2#L6190)

  Generates a nil tag.

  **Call shape [`mpack_tag_make_nil`](../../docs/core_catalog/bindings/document.lm2#L6190):**

  ```lm2
  document\binary\mpack\mpack_tag_make_nil()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [mpack-common.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-299)

  Source: [mpack-common.h:298](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L298) · [mpack-common.h:299](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c9bee7f0232b73dc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L299)

- [`document\binary\mpack_tag_make_true`](../../docs/core_catalog/bindings/document.lm2#L6196)

  Generates a bool tag with value true.

  **Call shape [`mpack_tag_make_true`](../../docs/core_catalog/bindings/document.lm2#L6196):**

  ```lm2
  document\binary\mpack\mpack_tag_make_true()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [mpack-common.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-314)

  Source: [mpack-common.h:313](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L313) · [mpack-common.h:314](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7dff2d38203a9da4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_true](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L314)

- [`document\binary\mpack_tag_nil`](../../docs/core_catalog/bindings/document.lm2#L6201)

  **Call shape [`mpack_tag_nil`](../../docs/core_catalog/bindings/document.lm2#L6201):**

  ```lm2
  document\binary\mpack\mpack_tag_nil()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [mpack-common.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-762)

  Source: [mpack-common.h:761](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L761) · [mpack-common.h:762](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L762)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_697b1e7ee1fb1eb2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L762)

- [`document\binary\mpack_tag_true`](../../docs/core_catalog/bindings/document.lm2#L6206)

  **Call shape [`mpack_tag_true`](../../docs/core_catalog/bindings/document.lm2#L6206):**

  ```lm2
  document\binary\mpack\mpack_tag_true()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [mpack-common.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-772)

  Source: [mpack-common.h:771](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L771) · [mpack-common.h:772](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L772)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_644e65908d26219e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_true](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L772)

- [`document\binary\mpack_tag_type`](../../docs/core_catalog/bindings/document.lm2#L6556)

  Gets the type of a tag.

  **Call shape [`mpack_tag_type`](../../docs/core_catalog/bindings/document.lm2#L6556):**

  ```lm2
  document\binary\mpack\mpack_tag_type(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-common.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-432)

  Source: [mpack-common.h:429](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L429) · [mpack-common.h:432](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L432)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_36bb2744bc542fe2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_type](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L432)

- [`document\binary\mpack_tree_missing_node`](../../docs/core_catalog/bindings/document.lm2#L6664)

  **Call shape [`mpack_tree_missing_node`](../../docs/core_catalog/bindings/document.lm2#L6664):**

  ```lm2
  document\binary\mpack\mpack_tree_missing_node(input_tree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-node.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-292)

  Source: [mpack-node.h:292](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_40a8a008a7b13620).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_missing_node](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L292)

- [`document\binary\mpack_tree_nil_node`](../../docs/core_catalog/bindings/document.lm2#L6669)

  **Call shape [`mpack_tree_nil_node`](../../docs/core_catalog/bindings/document.lm2#L6669):**

  ```lm2
  document\binary\mpack\mpack_tree_nil_node(input_tree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [mpack-node.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-288)

  Source: [mpack-node.h:288](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L288)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_101e00d5a988acb0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_nil_node](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L288)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
