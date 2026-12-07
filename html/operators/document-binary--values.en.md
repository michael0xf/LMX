# Types and values

Types and values — the CMP, MPack, QCBOR, SDL 3 and TinyCBOR libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L604) | Read and write MessagePack through caller-supplied I/O callbacks. |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L2466) | MessagePack readers, writers, tags and trees. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L14374) | Byte swapping for fixed-width numeric values. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L7817) | CBOR encoding and decoding with semantic tags. |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L14425) | A compact CBOR encoder and decoder with caller-supplied memory buffers and explicit error results. |

<a id="purpose-values"></a>
## Types and values

A value has a type and the corresponding payload. Inspect the type before reading a number, string or container size; a MessagePack array tag is distinct from the array contents.

### Numeric values and byte order

| Arguments | Meaning and use |
| --- | --- |
| `node`, `value`, `obj`, `tag` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `buffer`, `buffer_size` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |
| `num`, `d`, `arg1`, `i`, `x`, `b`, `f`, `u` | A scalar used to build a tag, or a number whose bytes are swapped. For SDL_Swap*, arg1 is the number itself, not an array address. |

- [`document\binary\Swap16`](../../docs/core_catalog/bindings/document.lm2#L14382)

  **Call shape [`SDL_Swap16`](../../docs/core_catalog/bindings/document.lm2#L14382):**

  ```lm2
  document\binary\sdl\Swap16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_endian.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_endian.h#L273) · [SDL_endian.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_endian.h#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dd0247853a9ed5b4).

- [`document\binary\Swap32`](../../docs/core_catalog/bindings/document.lm2#L14392)

  **Call shape [`SDL_Swap32`](../../docs/core_catalog/bindings/document.lm2#L14392):**

  ```lm2
  document\binary\sdl\Swap32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_endian.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_endian.h#L322) · [SDL_endian.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_endian.h#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1c31924966645fd).

- [`document\binary\Swap64`](../../docs/core_catalog/bindings/document.lm2#L14402)

  **Call shape [`SDL_Swap64`](../../docs/core_catalog/bindings/document.lm2#L14402):**

  ```lm2
  document\binary\sdl\Swap64(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_endian.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_endian.h#L365) · [SDL_endian.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_endian.h#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eaea77c5039271de).

- [`document\binary\SwapFloat`](../../docs/core_catalog/bindings/document.lm2#L14414)

  Byte-swap a floating point number.

  **Result:** x, with its bytes in the opposite endian order.

  **Call shape [`SDL_SwapFloat`](../../docs/core_catalog/bindings/document.lm2#L14414):**

  ```lm2
  document\binary\sdl\SwapFloat(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_endian.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_endian.h#L389) · [SDL_endian.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_endian.h#L408)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe01c7bc3ced75fa).

- [`document\binary\cbor_value_is_boolean`](../../docs/core_catalog/bindings/document.lm2#L14504)

  Booleans

  **Call shape [`cbor_value_is_boolean`](../../docs/core_catalog/bindings/document.lm2#L14504):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_boolean(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:390](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L390) · [cbor.h:391](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L391)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2ac31514c16c4bb6).

- [`document\binary\cbor_value_is_double`](../../docs/core_catalog/bindings/document.lm2#L14515)

  **Call shape [`cbor_value_is_double`](../../docs/core_catalog/bindings/document.lm2#L14515):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_double(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:624](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L624)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_32d87554f8cac0c0).

- [`document\binary\cbor_value_is_float`](../../docs/core_catalog/bindings/document.lm2#L14520)

  **Call shape [`cbor_value_is_float`](../../docs/core_catalog/bindings/document.lm2#L14520):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_float(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:612](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L612)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_f2ffd961da556af2).

- [`document\binary\cbor_value_is_half_float`](../../docs/core_catalog/bindings/document.lm2#L14526)

  Floating point

  **Call shape [`cbor_value_is_half_float`](../../docs/core_catalog/bindings/document.lm2#L14526):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_half_float(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:598](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L598) · [cbor.h:599](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L599)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_0f41aa2e09f7fe52).

- [`document\binary\cbor_value_is_integer`](../../docs/core_catalog/bindings/document.lm2#L14532)

  Integers

  **Call shape [`cbor_value_is_integer`](../../docs/core_catalog/bindings/document.lm2#L14532):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_integer(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:410](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L410) · [cbor.h:411](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L411)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_774c9801f967b7b7).

- [`document\binary\cbor_value_is_negative_integer`](../../docs/core_catalog/bindings/document.lm2#L14547)

  **Call shape [`cbor_value_is_negative_integer`](../../docs/core_catalog/bindings/document.lm2#L14547):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_negative_integer(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:415](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_21099cffbce46150).

- [`document\binary\cbor_value_is_unsigned_integer`](../../docs/core_catalog/bindings/document.lm2#L14580)

  **Call shape [`cbor_value_is_unsigned_integer`](../../docs/core_catalog/bindings/document.lm2#L14580):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_unsigned_integer(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:413](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L413)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_a152960d8960cc9f).

- [`document\binary\cmp_object_as_bool`](../../docs/core_catalog/bindings/document.lm2#L720)

  **Call shape [`cmp_object_as_bool`](../../docs/core_catalog/bindings/document.lm2#L720):**

  ```lm2
  document\binary\cmp\cmp_object_as_bool(input_obj input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:543](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L543)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_20e4b5ec0be71f3b).

- [`document\binary\cmp_object_as_double`](../../docs/core_catalog/bindings/document.lm2#L883)

  **Call shape [`cmp_object_as_double`](../../docs/core_catalog/bindings/document.lm2#L883):**

  ```lm2
  document\binary\cmp\cmp_object_as_double(input_obj input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:542](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L542)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_f663c09d77551222).

- [`document\binary\cmp_object_as_float`](../../docs/core_catalog/bindings/document.lm2#L895)

  **Call shape [`cmp_object_as_float`](../../docs/core_catalog/bindings/document.lm2#L895):**

  ```lm2
  document\binary\cmp\cmp_object_as_float(input_obj input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:541](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L541)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_6b360e7e2776082f).

- [`document\binary\cmp_object_as_int`](../../docs/core_catalog/bindings/document.lm2#L744)

  **Call shape [`cmp_object_as_int`](../../docs/core_catalog/bindings/document.lm2#L744):**

  ```lm2
  document\binary\cmp\cmp_object_as_int(input_obj input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:533](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L533)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d80f076aa2057ba9).

- [`document\binary\cmp_object_as_sinteger`](../../docs/core_catalog/bindings/document.lm2#L762)

  **Call shape [`cmp_object_as_sinteger`](../../docs/core_catalog/bindings/document.lm2#L762):**

  ```lm2
  document\binary\cmp\cmp_object_as_sinteger(input_obj input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:535](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L535)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_442eb744dfa1c7d2).

- [`document\binary\cmp_object_as_uint`](../../docs/core_catalog/bindings/document.lm2#L812)

  **Call shape [`cmp_object_as_uint`](../../docs/core_catalog/bindings/document.lm2#L812):**

  ```lm2
  document\binary\cmp\cmp_object_as_uint(input_obj input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:538](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L538)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_883053314cf11aa8).

- [`document\binary\cmp_object_as_uinteger`](../../docs/core_catalog/bindings/document.lm2#L853)

  **Call shape [`cmp_object_as_uinteger`](../../docs/core_catalog/bindings/document.lm2#L853):**

  ```lm2
  document\binary\cmp\cmp_object_as_uinteger(input_obj input_u)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:540](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L540)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_fdcd079d931ab1d3).

- [`document\binary\cmp_object_is_bool`](../../docs/core_catalog/bindings/document.lm2#L622)

  **Call shape [`cmp_object_is_bool`](../../docs/core_catalog/bindings/document.lm2#L622):**

  ```lm2
  document\binary\cmp\cmp_object_is_bool(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:524](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L524)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_00fbcc382aa185d3).

- [`document\binary\cmp_object_is_double`](../../docs/core_catalog/bindings/document.lm2#L632)

  **Call shape [`cmp_object_is_double`](../../docs/core_catalog/bindings/document.lm2#L632):**

  ```lm2
  document\binary\cmp\cmp_object_is_double(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:522](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L522)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_56eefb40807336ef).

- [`document\binary\cmp_object_is_float`](../../docs/core_catalog/bindings/document.lm2#L642)

  **Call shape [`cmp_object_is_float`](../../docs/core_catalog/bindings/document.lm2#L642):**

  ```lm2
  document\binary\cmp\cmp_object_is_float(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:521](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L521)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_92faedb4bd201a55).

- [`document\binary\cmp_object_is_int`](../../docs/core_catalog/bindings/document.lm2#L647)

  **Call shape [`cmp_object_is_int`](../../docs/core_catalog/bindings/document.lm2#L647):**

  ```lm2
  document\binary\cmp\cmp_object_is_int(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:513](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_17b1de9630b7c7c5).

- [`document\binary\cmp_object_is_sinteger`](../../docs/core_catalog/bindings/document.lm2#L678)

  **Call shape [`cmp_object_is_sinteger`](../../docs/core_catalog/bindings/document.lm2#L678):**

  ```lm2
  document\binary\cmp\cmp_object_is_sinteger(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:515](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L515)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_41246de74ca34323).

- [`document\binary\cmp_object_is_uint`](../../docs/core_catalog/bindings/document.lm2#L693)

  **Call shape [`cmp_object_is_uint`](../../docs/core_catalog/bindings/document.lm2#L693):**

  ```lm2
  document\binary\cmp\cmp_object_is_uint(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:518](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L518)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_b0b69161659ae720).

- [`document\binary\cmp_object_is_uinteger`](../../docs/core_catalog/bindings/document.lm2#L698)

  **Call shape [`cmp_object_is_uinteger`](../../docs/core_catalog/bindings/document.lm2#L698):**

  ```lm2
  document\binary\cmp\cmp_object_is_uinteger(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:520](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L520)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_a63029ee591e75fe).

- [`document\binary\mpack_node_bool`](../../docs/core_catalog/bindings/document.lm2#L2694)

  Returns the bool value of the node. If this node is not of the correct type, false is returned and mpack_error_type is raised.

  **Call shape [`mpack_node_bool`](../../docs/core_catalog/bindings/document.lm2#L2694):**

  ```lm2
  document\binary\mpack\mpack_node_bool(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:733](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L733) · [mpack-node.h:737](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L737)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ce02b7a2c86b3c41).

- [`document\binary\mpack_node_double`](../../docs/core_catalog/bindings/document.lm2#L2906)

  Returns the double value of the node. The underlying value can be an integer, float or double; the value is converted to a double.

  **Call shape [`mpack_node_double`](../../docs/core_catalog/bindings/document.lm2#L2906):**

  ```lm2
  document\binary\mpack\mpack_node_double(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:831](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L831) · [mpack-node.h:840](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L840)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6aac51c75d0f5278).

- [`document\binary\mpack_node_double_strict`](../../docs/core_catalog/bindings/document.lm2#L2913)

  Returns the double value of the node. The underlying value must be a float or double, not an integer. This ensures no loss of precision can occur.

  **Call shape [`mpack_node_double_strict`](../../docs/core_catalog/bindings/document.lm2#L2913):**

  ```lm2
  document\binary\mpack\mpack_node_double_strict(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:854](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L854) · [mpack-node.h:860](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L860)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6bb53feff265e377).

- [`document\binary\mpack_node_float`](../../docs/core_catalog/bindings/document.lm2#L2924)

  Returns the float value of the node. The underlying value can be an integer, float or double; the value is converted to a float.

  **Call shape [`mpack_node_float`](../../docs/core_catalog/bindings/document.lm2#L2924):**

  ```lm2
  document\binary\mpack\mpack_node_float(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:818](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L818) · [mpack-node.h:827](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L827)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_af0b15b7790bbe91).

- [`document\binary\mpack_node_float_strict`](../../docs/core_catalog/bindings/document.lm2#L2931)

  Returns the float value of the node. The underlying value must be a float, not a double or an integer. This ensures no loss of precision can occur.

  **Call shape [`mpack_node_float_strict`](../../docs/core_catalog/bindings/document.lm2#L2931):**

  ```lm2
  document\binary\mpack\mpack_node_float_strict(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:844](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L844) · [mpack-node.h:850](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L850)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4b04ad0b331df716).

- [`document\binary\mpack_node_i16`](../../docs/core_catalog/bindings/document.lm2#L2717)

  Returns the 16-bit signed value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

  **Call shape [`mpack_node_i16`](../../docs/core_catalog/bindings/document.lm2#L2717):**

  ```lm2
  document\binary\mpack\mpack_node_i16(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:769](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L769) · [mpack-node.h:773](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L773)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a7ed9dadfaab1940).

- [`document\binary\mpack_node_i32`](../../docs/core_catalog/bindings/document.lm2#L2728)

  Returns the 32-bit signed value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

  **Call shape [`mpack_node_i32`](../../docs/core_catalog/bindings/document.lm2#L2728):**

  ```lm2
  document\binary\mpack\mpack_node_i32(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:781](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L781) · [mpack-node.h:785](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L785)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7630c3d72d5f80c0).

- [`document\binary\mpack_node_i64`](../../docs/core_catalog/bindings/document.lm2#L2739)

  Returns the 64-bit signed value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

  **Call shape [`mpack_node_i64`](../../docs/core_catalog/bindings/document.lm2#L2739):**

  ```lm2
  document\binary\mpack\mpack_node_i64(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:793](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L793) · [mpack-node.h:797](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L797)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_12a442d19496eb1d).

- [`document\binary\mpack_node_i8`](../../docs/core_catalog/bindings/document.lm2#L2762)

  Returns the 8-bit signed value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

  **Call shape [`mpack_node_i8`](../../docs/core_catalog/bindings/document.lm2#L2762):**

  ```lm2
  document\binary\mpack\mpack_node_i8(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:757](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L757) · [mpack-node.h:761](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L761)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ae4c26f8b0f7656c).

- [`document\binary\mpack_node_int`](../../docs/core_catalog/bindings/document.lm2#L2941)

  Returns the int value of the node.

  **Call shape [`mpack_node_int`](../../docs/core_catalog/bindings/document.lm2#L2941):**

  ```lm2
  document\binary\mpack\mpack_node_int(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:808](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L808) · [mpack-node.h:815](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L815)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cd7a806da6e72490).

- [`document\binary\mpack_node_map_contains_int`](../../docs/core_catalog/bindings/document.lm2#L3334)

  Returns true if the given node map contains exactly one entry with the given integer key.

  **Call shape [`mpack_node_map_contains_int`](../../docs/core_catalog/bindings/document.lm2#L3334):**

  ```lm2
  document\binary\mpack\mpack_node_map_contains_int(input_node input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1408](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1408) · [mpack-node.h:1418](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_49d24221fa5ea29c).

- [`document\binary\mpack_node_map_contains_uint`](../../docs/core_catalog/bindings/document.lm2#L3500)

  Returns true if the given node map contains exactly one entry with the given unsigned integer key.

  **Call shape [`mpack_node_map_contains_uint`](../../docs/core_catalog/bindings/document.lm2#L3500):**

  ```lm2
  document\binary\mpack\mpack_node_map_contains_uint(input_node input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1420](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1420) · [mpack-node.h:1430](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1430)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cc8771a224cf82b3).

- [`document\binary\mpack_node_map_int`](../../docs/core_catalog/bindings/document.lm2#L3312)

  Returns the value node in the given map for the given integer key.

  **Result:** The value node for the given key, or a nil node in case of error

  **Call shape [`mpack_node_map_int`](../../docs/core_catalog/bindings/document.lm2#L3312):**

  ```lm2
  document\binary\mpack\mpack_node_map_int(input_node input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1275](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1275) · [mpack-node.h:1289](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1289)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_267a029e11ae0277).

- [`document\binary\mpack_node_map_int_optional`](../../docs/core_catalog/bindings/document.lm2#L3322)

  Returns the value node in the given map for the given integer key, or a missing node if the map does not contain the given key.

  **Result:** The value node for the given key, or a missing node if the key does
  not exist, or a nil node in case of error

  **Call shape [`mpack_node_map_int_optional`](../../docs/core_catalog/bindings/document.lm2#L3322):**

  ```lm2
  document\binary\mpack\mpack_node_map_int_optional(input_node input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1291](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1291) · [mpack-node.h:1306](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1306)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_14c75f56627f68b5).

- [`document\binary\mpack_node_map_uint`](../../docs/core_catalog/bindings/document.lm2#L3478)

  Returns the value node in the given map for the given unsigned integer key.

  **Result:** The value node for the given key, or a nil node in case of error

  **Call shape [`mpack_node_map_uint`](../../docs/core_catalog/bindings/document.lm2#L3478):**

  ```lm2
  document\binary\mpack\mpack_node_map_uint(input_node input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1308](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1308) · [mpack-node.h:1322](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1322)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_29dfc06e65708c01).

- [`document\binary\mpack_node_map_uint_optional`](../../docs/core_catalog/bindings/document.lm2#L3488)

  Returns the value node in the given map for the given unsigned integer key, or a missing node if the map does not contain the given key.

  **Result:** The value node for the given key, or a missing node if the key does
  not exist, or a nil node in case of error

  **Call shape [`mpack_node_map_uint_optional`](../../docs/core_catalog/bindings/document.lm2#L3488):**

  ```lm2
  document\binary\mpack\mpack_node_map_uint_optional(input_node input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1324](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1324) · [mpack-node.h:1339](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1339)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_52ed19c92f1e2d73).

- [`document\binary\mpack_node_print`](../../docs/core_catalog/bindings/document.lm2#L3020)

  Deprecated.

  **Call shape [`mpack_node_print`](../../docs/core_catalog/bindings/document.lm2#L3020):**

  ```lm2
  document\binary\mpack\mpack_node_print(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:675](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L675) · [mpack-node.h:680](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L680)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e76dfc26f5fe8800).

- [`document\binary\mpack_node_print_to_buffer`](../../docs/core_catalog/bindings/document.lm2#L3527)

  Converts a node to a pseudo-JSON string for debugging purposes, placing the result in the given buffer with a null-terminator.

  **Call shape [`mpack_node_print_to_buffer`](../../docs/core_catalog/bindings/document.lm2#L3527):**

  ```lm2
  document\binary\mpack\mpack_node_print_to_buffer(input_node input_buffer input_buffer_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:632](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L632) · [mpack-node.h:642](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L642)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2851b6ad43af7e3c).

- [`document\binary\mpack_node_print_to_callback`](../../docs/core_catalog/bindings/document.lm2#L3464)

  Converts a node to pseudo-JSON for debugging purposes, calling the given callback as many times as is necessary to output the character data.

  **Call shape [`mpack_node_print_to_callback`](../../docs/core_catalog/bindings/document.lm2#L3464):**

  ```lm2
  document\binary\mpack\mpack_node_print_to_callback(input_node input_callback input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:644](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L644) · [mpack-node.h:653](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L653)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_3ba239ecef69a9a5).

- [`document\binary\mpack_node_print_to_file`](../../docs/core_catalog/bindings/document.lm2#L3512)

  Converts a node to pseudo-JSON for debugging purposes and pretty-prints it to the given file.

  **Call shape [`mpack_node_print_to_file`](../../docs/core_catalog/bindings/document.lm2#L3512):**

  ```lm2
  document\binary\mpack\mpack_node_print_to_file(input_node input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:655](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L655) · [mpack-node.h:662](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L662)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2acf1e6dcb89e3d6).

- [`document\binary\mpack_node_print_to_stdout`](../../docs/core_catalog/bindings/document.lm2#L3026)

  Converts a node to pseudo-JSON for debugging purposes and pretty-prints it to stdout.

  **Call shape [`mpack_node_print_to_stdout`](../../docs/core_catalog/bindings/document.lm2#L3026):**

  ```lm2
  document\binary\mpack\mpack_node_print_to_stdout(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:664](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L664) · [mpack-node.h:671](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L671)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_70c1eb797761d023).

- [`document\binary\mpack_node_raw_double`](../../docs/core_catalog/bindings/document.lm2#L2877)

  Returns the double value of the node as a raw uint64_t. The underlying value must be a double, not a float or an integer.

  **Call shape [`mpack_node_raw_double`](../../docs/core_catalog/bindings/document.lm2#L2877):**

  ```lm2
  document\binary\mpack\mpack_node_raw_double(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:874](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L874) · [mpack-node.h:880](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L880)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a819f082658d0cf9).

- [`document\binary\mpack_node_raw_float`](../../docs/core_catalog/bindings/document.lm2#L2852)

  Returns the float value of the node as a raw uint32_t. The underlying value must be a float, not a double or an integer.

  **Call shape [`mpack_node_raw_float`](../../docs/core_catalog/bindings/document.lm2#L2852):**

  ```lm2
  document\binary\mpack\mpack_node_raw_float(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:864](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L864) · [mpack-node.h:870](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L870)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_20cdfb6b3cc0bdbd).

- [`document\binary\mpack_node_u16`](../../docs/core_catalog/bindings/document.lm2#L2835)

  Returns the 16-bit unsigned value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

  **Call shape [`mpack_node_u16`](../../docs/core_catalog/bindings/document.lm2#L2835):**

  ```lm2
  document\binary\mpack\mpack_node_u16(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:763](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L763) · [mpack-node.h:767](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L767)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_73c41ffaea13c991).

- [`document\binary\mpack_node_u32`](../../docs/core_catalog/bindings/document.lm2#L2866)

  Returns the 32-bit unsigned value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

  **Call shape [`mpack_node_u32`](../../docs/core_catalog/bindings/document.lm2#L2866):**

  ```lm2
  document\binary\mpack\mpack_node_u32(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:775](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L775) · [mpack-node.h:779](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L779)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_73cc9837de91176b).

- [`document\binary\mpack_node_u64`](../../docs/core_catalog/bindings/document.lm2#L2884)

  Returns the 64-bit unsigned value of the node. If this node is not of a compatible type, `mpack_error_type` is raised, and zero is returned.

  **Call shape [`mpack_node_u64`](../../docs/core_catalog/bindings/document.lm2#L2884):**

  ```lm2
  document\binary\mpack\mpack_node_u64(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:787](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L787) · [mpack-node.h:791](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L791)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fa11fb96ebcf9c2c).

- [`document\binary\mpack_node_u8`](../../docs/core_catalog/bindings/document.lm2#L2895)

  Returns the 8-bit unsigned value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

  **Call shape [`mpack_node_u8`](../../docs/core_catalog/bindings/document.lm2#L2895):**

  ```lm2
  document\binary\mpack\mpack_node_u8(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:751](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L751) · [mpack-node.h:755](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L755)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5e5a3dff5f1d9352).

- [`document\binary\mpack_node_uint`](../../docs/core_catalog/bindings/document.lm2#L2981)

  Returns the unsigned int value of the node.

  **Call shape [`mpack_node_uint`](../../docs/core_catalog/bindings/document.lm2#L2981):**

  ```lm2
  document\binary\mpack\mpack_node_uint(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:799](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L799) · [mpack-node.h:806](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L806)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9b568e7f7aa5d815).

- [`document\binary\mpack_shorten_raw_double_to_float`](../../docs/core_catalog/bindings/document.lm2#L3115)

  Performs a manual shortening conversion on the raw 64-bit representation of a double. This is useful for parsing doubles on platforms that only support floats (such as AVR.)

  **Call shape [`mpack_shorten_raw_double_to_float`](../../docs/core_catalog/bindings/document.lm2#L3115):**

  ```lm2
  document\binary\mpack\mpack_shorten_raw_double_to_float(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:998](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L998) · [mpack-common.h:1007](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1007)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_847b2dbd2ac695ee).

- [`document\binary\mpack_tag_bool`](../../docs/core_catalog/bindings/document.lm2#L2474)

  **Call shape [`mpack_tag_bool`](../../docs/core_catalog/bindings/document.lm2#L2474):**

  ```lm2
  document\binary\mpack\mpack_tag_bool(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:766](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L766) · [mpack-common.h:767](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L767)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_caf86b5385a99251).

- [`document\binary\mpack_tag_bool_value`](../../docs/core_catalog/bindings/document.lm2#L6274)

  Gets the boolean value of a bool-type tag. The tag must be of type @ref mpack_type_bool.

  **Call shape [`mpack_tag_bool_value`](../../docs/core_catalog/bindings/document.lm2#L6274):**

  ```lm2
  document\binary\mpack\mpack_tag_bool_value(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:436](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L436) · [mpack-common.h:443](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L443)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5d1fbdd6b9a35e90).

- [`document\binary\mpack_tag_double`](../../docs/core_catalog/bindings/document.lm2#L3140)

  **Call shape [`mpack_tag_double`](../../docs/core_catalog/bindings/document.lm2#L3140):**

  ```lm2
  document\binary\mpack\mpack_tag_double(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:799](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L799) · [mpack-common.h:800](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L800)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_62a311f8283fbbd0).

- [`document\binary\mpack_tag_float`](../../docs/core_catalog/bindings/document.lm2#L3150)

  **Call shape [`mpack_tag_float`](../../docs/core_catalog/bindings/document.lm2#L3150):**

  ```lm2
  document\binary\mpack\mpack_tag_float(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:792](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L792) · [mpack-common.h:793](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L793)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f2a08b00038e367b).

- [`document\binary\mpack_tag_int`](../../docs/core_catalog/bindings/document.lm2#L2519)

  **Call shape [`mpack_tag_int`](../../docs/core_catalog/bindings/document.lm2#L2519):**

  ```lm2
  document\binary\mpack\mpack_tag_int(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:781](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L781) · [mpack-common.h:782](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L782)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4e55c5905d5c51a7).

- [`document\binary\mpack_tag_int_value`](../../docs/core_catalog/bindings/document.lm2#L6284)

  Gets the signed integer value of an int-type tag.

  **Call shape [`mpack_tag_int_value`](../../docs/core_catalog/bindings/document.lm2#L6284):**

  ```lm2
  document\binary\mpack\mpack_tag_int_value(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:448](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L448) · [mpack-common.h:461](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L461)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_3ba1f55bc3aebff7).

- [`document\binary\mpack_tag_make_bool`](../../docs/core_catalog/bindings/document.lm2#L2480)

  Generates a bool tag.

  **Call shape [`mpack_tag_make_bool`](../../docs/core_catalog/bindings/document.lm2#L2480):**

  ```lm2
  document\binary\mpack\mpack_tag_make_bool(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:305](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L305) · [mpack-common.h:306](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_dc4fb3e1a2c63181).

- [`document\binary\mpack_tag_make_int`](../../docs/core_catalog/bindings/document.lm2#L2525)

  Generates a signed int tag.

  **Call shape [`mpack_tag_make_int`](../../docs/core_catalog/bindings/document.lm2#L2525):**

  ```lm2
  document\binary\mpack\mpack_tag_make_int(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:329](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L329) · [mpack-common.h:330](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L330)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_debd1056f7a2c2dc).

- [`document\binary\mpack_tag_make_raw_double`](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0c7a5455d2d7880a)

  Generates a double tag from a raw uint64_t.

  **Call form `mpack_tag_make_raw_double`:** result: compound C declarator needs source resolution

  Source: [mpack-common.h:363](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L363) · [mpack-common.h:364](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L364)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0c7a5455d2d7880a).

- [`document\binary\mpack_tag_make_raw_float`](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d228c55915d190b9)

  Generates a float tag from a raw uint32_t.

  **Call form `mpack_tag_make_raw_float`:** result: compound C declarator needs source resolution

  Source: [mpack-common.h:349](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L349) · [mpack-common.h:350](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L350)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d228c55915d190b9).

- [`document\binary\mpack_tag_make_uint`](../../docs/core_catalog/bindings/document.lm2#L3125)

  Generates an unsigned int tag.

  **Call shape [`mpack_tag_make_uint`](../../docs/core_catalog/bindings/document.lm2#L3125):**

  ```lm2
  document\binary\mpack\mpack_tag_make_uint(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:337](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L337) · [mpack-common.h:338](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0ad0428cfda1f04f).

- [`document\binary\mpack_tag_raw_double_value`](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_69d5efcc0ccbab75)

  **Call form `mpack_tag_raw_double_value`:** result: parenthesized declarator has no target

  Source: [mpack-common.h:521](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L521)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_69d5efcc0ccbab75).

- [`document\binary\mpack_tag_raw_float_value`](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_035698215d372cec)

  **Call form `mpack_tag_raw_float_value`:** result: parenthesized declarator has no target

  Source: [mpack-common.h:499](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L499)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_035698215d372cec).

- [`document\binary\mpack_tag_uint`](../../docs/core_catalog/bindings/document.lm2#L3130)

  **Call shape [`mpack_tag_uint`](../../docs/core_catalog/bindings/document.lm2#L3130):**

  ```lm2
  document\binary\mpack\mpack_tag_uint(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:786](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L786) · [mpack-common.h:787](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L787)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0e5fb588f15ceb00).

- [`document\binary\mpack_tag_uint_value`](../../docs/core_catalog/bindings/document.lm2#L6354)

  Gets the unsigned integer value of a uint-type tag.

  **Call shape [`mpack_tag_uint_value`](../../docs/core_catalog/bindings/document.lm2#L6354):**

  ```lm2
  document\binary\mpack\mpack_tag_uint_value(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:466](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L466) · [mpack-common.h:479](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7f439a9d3cd40603).

### Arrays, maps and node traversal

| Arguments | Meaning and use |
| --- | --- |
| `it` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `node`, `it`, `obj`, `value`, `tag`, `map`, `element`, `child` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `count`, `size`, `buffer`, `index`, `maxsize`, `length`, `bufsize`, `out` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |

- [`document\binary\cbor_value_advance`](../../docs/core_catalog/bindings/document.lm2#L15370)

  Advances the CBOR value `it` by one element, skipping over containers. Unlike cbor_value_advance_fixed(), this function can be called on a CBOR value of any type. However, if the type is a container (map or array) or a string with a chunked payload, this function will not run in constant time and will recurse into itself (it will run on O(n) time for the number of elements or chunks and will use O(n) memory for the number of nested containers).

  **Call shape [`cbor_value_advance`](../../docs/core_catalog/bindings/document.lm2#L15370):**

  ```lm2
  document\binary\tinycbor\cbor_value_advance(input_it)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cborparser.c:492](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L492) · [cbor.h:366](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L366)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2937b388cc5104b3).

- [`document\binary\cbor_value_advance_fixed`](../../docs/core_catalog/bindings/document.lm2#L15377)

  Advances the CBOR value `it` by one fixed-size position. Fixed-size types are: integers, tags, simple types (including boolean, null and undefined values) and floating point types.

  **Call shape [`cbor_value_advance_fixed`](../../docs/core_catalog/bindings/document.lm2#L15377):**

  ```lm2
  document\binary\tinycbor\cbor_value_advance_fixed(input_it)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cborparser.c:439](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L439) · [cbor.h:365](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L365)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_784ecb09187f3ec5).

- [`document\binary\cbor_value_enter_container`](../../docs/core_catalog/bindings/document.lm2#L14787)

  Creates a CborValue iterator pointing to the first element of the container represented by `it` and saves it in `recursed.` The `it` container object needs to be kept and passed again to cbor_value_leave_container() in order to continue iterating past this container.

  **Call shape [`cbor_value_enter_container`](../../docs/core_catalog/bindings/document.lm2#L14787):**

  ```lm2
  document\binary\tinycbor\cbor_value_enter_container(input_it input_recursed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cborparser.c:559](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L559) · [cbor.h:369](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2c632f573490ee80).

- [`document\binary\cbor_value_is_array`](../../docs/core_catalog/bindings/document.lm2#L14498)

  Maps and arrays

  **Call shape [`cbor_value_is_array`](../../docs/core_catalog/bindings/document.lm2#L14498):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_array(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:564](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L564) · [cbor.h:565](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L565)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_8f3aa4c4a6a23c81).

- [`document\binary\cbor_value_is_container`](../../docs/core_catalog/bindings/document.lm2#L14470)

  **Call shape [`cbor_value_is_container`](../../docs/core_catalog/bindings/document.lm2#L14470):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_container(input_it)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:367](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L367)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_3aa2c0b16a842617).

- [`document\binary\cbor_value_is_map`](../../docs/core_catalog/bindings/document.lm2#L14542)

  **Call shape [`cbor_value_is_map`](../../docs/core_catalog/bindings/document.lm2#L14542):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_map(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:567](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L567)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_abfe3251c653b054).

- [`document\binary\cbor_value_leave_container`](../../docs/core_catalog/bindings/document.lm2#L15300)

  Updates `it` to point to the next element after the container. The \a recursed object needs to point to the element obtained either by advancing the last element of the container (via cbor_value_advance(), cbor_value_advance_fixed(), a nested cbor_value_leave_container(), or the \c next pointer from cbor_value_copy_string() or cbor_value_dup_string()).

  **Call shape [`cbor_value_leave_container`](../../docs/core_catalog/bindings/document.lm2#L15300):**

  ```lm2
  document\binary\tinycbor\cbor_value_leave_container(input_it input_recursed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cborparser.c:606](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L606) · [cbor.h:370](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L370)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_76f4677539275bad).

- [`document\binary\cbor_value_map_find_value`](../../docs/core_catalog/bindings/document.lm2#L14669)

  Attempts to find the value in map `map` that corresponds to the text string entry `string.` If the iterator `value` does not point to a CBOR map, the behaviour is undefined, so checking with `cbor_value_get_type` or \ref cbor_value_is_map is recommended.

  **Call shape [`cbor_value_map_find_value`](../../docs/core_catalog/bindings/document.lm2#L14669):**

  ```lm2
  document\binary\tinycbor\cbor_value_map_find_value(input_map input_string input_element)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cborparser.c:1384](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L1384) · [cbor.h:596](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L596)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_1d91494299aeb24a).

- [`document\binary\cbor_value_to_pretty_advance`](../../docs/core_catalog/bindings/document.lm2#L15326)

  Converts the current CBOR type pointed to by `value` to its textual representation and writes it to the `out` stream. If an error occurs, this function returns an error code similar to CborParsing.

  **Call shape [`cbor_value_to_pretty_advance`](../../docs/core_catalog/bindings/document.lm2#L15326):**

  ```lm2
  document\binary\tinycbor\cbor_value_to_pretty_advance(input_out input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cborpretty_stdio.c:51](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborpretty_stdio.c#L51) · [cbor.h:711](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L711)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_e28bd8f6a1c33db7).

- [`document\binary\cbor_value_to_pretty_advance_flags`](../../docs/core_catalog/bindings/document.lm2#L15341)

  The following API requires a hosted C implementation (uses FILE*)

  **Call shape [`cbor_value_to_pretty_advance_flags`](../../docs/core_catalog/bindings/document.lm2#L15341):**

  ```lm2
  document\binary\tinycbor\cbor_value_to_pretty_advance_flags(input_out input_value input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cborpretty_stdio.c:68](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborpretty_stdio.c#L68) · [cbor.h:708](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L708)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_4a8e7fb84e3628b4).

- [`document\binary\cmp_object_as_array`](../../docs/core_catalog/bindings/document.lm2#L823)

  **Call shape [`cmp_object_as_array`](../../docs/core_catalog/bindings/document.lm2#L823):**

  ```lm2
  document\binary\cmp\cmp_object_as_array(input_obj input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:546](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L546)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_a349d6df85ff3434).

- [`document\binary\cmp_object_as_map`](../../docs/core_catalog/bindings/document.lm2#L835)

  **Call shape [`cmp_object_as_map`](../../docs/core_catalog/bindings/document.lm2#L835):**

  ```lm2
  document\binary\cmp\cmp_object_as_map(input_obj input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:547](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L547)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1b573a2e8fa7660f).

- [`document\binary\cmp_object_is_array`](../../docs/core_catalog/bindings/document.lm2#L612)

  **Call shape [`cmp_object_is_array`](../../docs/core_catalog/bindings/document.lm2#L612):**

  ```lm2
  document\binary\cmp\cmp_object_is_array(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:527](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_91b77528e98c2eed).

- [`document\binary\cmp_object_is_map`](../../docs/core_catalog/bindings/document.lm2#L663)

  **Call shape [`cmp_object_is_map`](../../docs/core_catalog/bindings/document.lm2#L663):**

  ```lm2
  document\binary\cmp\cmp_object_is_map(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:528](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L528)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_21d879cc75dcaa27).

- [`document\binary\mpack_node_array_at`](../../docs/core_catalog/bindings/document.lm2#L3601)

  Returns the node in the given array at the given index. If the node is not an array, `mpack_error_type` is raised and a nil node is returned. If the given index is out of bounds, `mpack_error_data` is raised and a nil node is returned.

  **Call shape [`mpack_node_array_at`](../../docs/core_catalog/bindings/document.lm2#L3601):**

  ```lm2
  document\binary\mpack\mpack_node_array_at(input_node input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1241](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1241) · [mpack-node.h:1247](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1247)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_79df40cf6e596f3c).

- [`document\binary\mpack_node_array_length`](../../docs/core_catalog/bindings/document.lm2#L2952)

  Returns the length of the given array node. Raises mpack_error_type and returns 0 if the given node is not an array.

  **Call shape [`mpack_node_array_length`](../../docs/core_catalog/bindings/document.lm2#L2952):**

  ```lm2
  document\binary\mpack\mpack_node_array_length(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1235](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1235) · [mpack-node.h:1239](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1239)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7dae45329ca425ed).

- [`document\binary\mpack_node_bin_data`](../../docs/core_catalog/bindings/document.lm2#L2772)

  Returns a pointer to the data contained by this bin node.

  **Call shape [`mpack_node_bin_data`](../../docs/core_catalog/bindings/document.lm2#L2772):**

  ```lm2
  document\binary\mpack\mpack_node_bin_data(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1037](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1037) · [mpack-node.h:1045](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1045)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_93f14c8e733b5d77).

- [`document\binary\mpack_node_bin_size`](../../docs/core_catalog/bindings/document.lm2#L2958)

  Returns the number of bytes in the given bin node.

  **Call shape [`mpack_node_bin_size`](../../docs/core_catalog/bindings/document.lm2#L2958):**

  ```lm2
  document\binary\mpack\mpack_node_bin_size(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:974](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L974) · [mpack-node.h:981](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L981)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_af3c39b2306fc97e).

- [`document\binary\mpack_node_check_utf8`](../../docs/core_catalog/bindings/document.lm2#L2990)

  Checks that the given node contains a valid UTF-8 string.

  **Call shape [`mpack_node_check_utf8`](../../docs/core_catalog/bindings/document.lm2#L2990):**

  ```lm2
  document\binary\mpack\mpack_node_check_utf8(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.c:1484](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.c#L1484) · [mpack-node.h:923](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L923)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b2b9103f80b2e8fb).

- [`document\binary\mpack_node_check_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L2996)

  Checks that the given node contains a valid UTF-8 string with no NUL bytes.

  **Call shape [`mpack_node_check_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L2996):**

  ```lm2
  document\binary\mpack\mpack_node_check_utf8_cstr(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:940](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L940) · [mpack-node.h:961](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L961)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cb484e513fece29f).

- [`document\binary\mpack_node_child`](../../docs/core_catalog/bindings/document.lm2#L3587)

  **Call shape [`mpack_node_child`](../../docs/core_catalog/bindings/document.lm2#L3587):**

  ```lm2
  document\binary\mpack\mpack_node_child(input_node input_child)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:284](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_00d8b877bd248087).

- [`document\binary\mpack_node_copy_cstr`](../../docs/core_catalog/bindings/document.lm2#L3566)

  Checks that the given node contains a string with no NUL bytes, copies the string into the given buffer, and adds a null terminator.

  **Call shape [`mpack_node_copy_cstr`](../../docs/core_catalog/bindings/document.lm2#L3566):**

  ```lm2
  document\binary\mpack\mpack_node_copy_cstr(input_node input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1077](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1077) · [mpack-node.h:1090](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1090)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ffdfde5972b41143).

- [`document\binary\mpack_node_copy_data`](../../docs/core_catalog/bindings/document.lm2#L3542)

  Copies the bytes contained by this node into the given buffer, returning the number of bytes in the node.

  **Result:** The number of bytes in the node, or zero if an error occurs.

  **Call shape [`mpack_node_copy_data`](../../docs/core_catalog/bindings/document.lm2#L3542):**

  ```lm2
  document\binary\mpack\mpack_node_copy_data(input_node input_buffer input_bufsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1047](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1047) · [mpack-node.h:1060](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1060)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c8a4f37271c30ed7).

- [`document\binary\mpack_node_copy_utf8`](../../docs/core_catalog/bindings/document.lm2#L3552)

  Checks that the given node contains a valid UTF-8 string and copies the string into the given buffer, returning the number of bytes in the string.

  **Result:** The number of bytes in the node, or zero if an error occurs.

  **Call shape [`mpack_node_copy_utf8`](../../docs/core_catalog/bindings/document.lm2#L3552):**

  ```lm2
  document\binary\mpack\mpack_node_copy_utf8(input_node input_buffer input_bufsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1062](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1062) · [mpack-node.h:1075](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1075)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8f9c982eb98e40a3).

- [`document\binary\mpack_node_copy_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L3575)

  Checks that the given node contains a valid UTF-8 string with no NUL bytes, copies the string into the given buffer, and adds a null terminator.

  **Call shape [`mpack_node_copy_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L3575):**

  ```lm2
  document\binary\mpack\mpack_node_copy_utf8_cstr(input_node input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1092](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1092) · [mpack-node.h:1105](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1105)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_480aa80db5d7062f).

- [`document\binary\mpack_node_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L3628)

  Allocates a new null-terminated string using MPACK_MALLOC() with the string contained by this node.

  **Result:** The allocated string, or NULL if any error occurs.

  **Call shape [`mpack_node_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L3628):**

  ```lm2
  document\binary\mpack\mpack_node_cstr_alloc(input_node input_maxsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1127](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1127) · [mpack-node.h:1144](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1144)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8d0c2fe08085358d).

- [`document\binary\mpack_node_data`](../../docs/core_catalog/bindings/document.lm2#L2778)

  Returns a pointer to the data contained by this node.

  **Call shape [`mpack_node_data`](../../docs/core_catalog/bindings/document.lm2#L2778):**

  ```lm2
  document\binary\mpack\mpack_node_data(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1020](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1020) · [mpack-node.h:1035](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1035)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f4196c915908a2a7).

- [`document\binary\mpack_node_data_alloc`](../../docs/core_catalog/bindings/document.lm2#L3636)

  Allocates a new chunk of data using MPACK_MALLOC() with the bytes contained by this node.

  **Result:** The allocated data, or NULL if any error occurs.

  **Call shape [`mpack_node_data_alloc`](../../docs/core_catalog/bindings/document.lm2#L3636):**

  ```lm2
  document\binary\mpack\mpack_node_data_alloc(input_node input_maxsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1108](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1108) · [mpack-node.h:1125](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1125)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ccd7288e2051b7f7).

- [`document\binary\mpack_node_data_len`](../../docs/core_catalog/bindings/document.lm2#L2845)

  Returns the length of the given str, bin or ext node.

  **Call shape [`mpack_node_data_len`](../../docs/core_catalog/bindings/document.lm2#L2845):**

  ```lm2
  document\binary\mpack\mpack_node_data_len(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:983](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L983) · [mpack-node.h:991](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L991)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_20f98a896add7a56).

- [`document\binary\mpack_node_enum`](../../docs/core_catalog/bindings/document.lm2#L3427)

  Searches the given string array for a string matching the given node and returns its index.

  **Result:** The index of the matched string, or `count` in case of error

  **Upstream example:**

  ```c
  typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
  const char* fruits[] = {"apple", "banana", "orange"};

  fruit_t fruit = (fruit_t)mpack_node_enum(node, fruits, COUNT);
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`mpack_node_enum`](../../docs/core_catalog/bindings/document.lm2#L3427):**

  ```lm2
  document\binary\mpack\mpack_node_enum(input_node input_strings input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1167](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1167) · [mpack-node.h:1195](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_16ca5f6cda78d682).

- [`document\binary\mpack_node_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L3437)

  Searches the given string array for a string matching the given node, returning its index or `count` if no strings match.

  **Result:** The index of the matched string, or `count` in case of error

  **Upstream example:**

  ```c
  typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
  const char* fruits[] = {"apple", "banana", "orange"};

  fruit_t fruit = (fruit_t)mpack_node_enum_optional(node, fruits, COUNT);
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`mpack_node_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L3437):**

  ```lm2
  document\binary\mpack\mpack_node_enum_optional(input_node input_strings input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1197](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1197) · [mpack-node.h:1224](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1224)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6f94fe316114a355).

- [`document\binary\mpack_node_error`](../../docs/core_catalog/bindings/document.lm2#L2794)

  Returns the error state of the node's tree.

  **Call shape [`mpack_node_error`](../../docs/core_catalog/bindings/document.lm2#L2794):**

  ```lm2
  document\binary\mpack\mpack_node_error(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:616](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L616) · [mpack-node.h:619](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L619)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_530e32f60811d25b).

- [`document\binary\mpack_node_exttype`](../../docs/core_catalog/bindings/document.lm2#L2755)

  Returns the extension type of the given ext node.

  **Call shape [`mpack_node_exttype`](../../docs/core_catalog/bindings/document.lm2#L2755):**

  ```lm2
  document\binary\mpack\mpack_node_exttype(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:964](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L964) · [mpack-node.h:971](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L971)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_16da897cde454de5).

- [`document\binary\mpack_node_false`](../../docs/core_catalog/bindings/document.lm2#L3002)

  Checks if the given node is of bool type with value false, raising mpack_error_type otherwise.

  **Call shape [`mpack_node_false`](../../docs/core_catalog/bindings/document.lm2#L3002):**

  ```lm2
  document\binary\mpack\mpack_node_false(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:745](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L745) · [mpack-node.h:749](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L749)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_164f4814c9a716d7).

- [`document\binary\mpack_node_flag_error`](../../docs/core_catalog/bindings/document.lm2#L3449)

  Places the node's tree in the given error state, calling the error callback if one is set.

  **Call shape [`mpack_node_flag_error`](../../docs/core_catalog/bindings/document.lm2#L3449):**

  ```lm2
  document\binary\mpack\mpack_node_flag_error(input_node input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.c:1245](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.c#L1245) · [mpack-node.h:604](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L604)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_287311ae38ac5d6a).

- [`document\binary\mpack_node_is_missing`](../../docs/core_catalog/bindings/document.lm2#L2700)

  Returns true if the given node handle indicates a missing node; false otherwise.

  **Call shape [`mpack_node_is_missing`](../../docs/core_catalog/bindings/document.lm2#L2700):**

  ```lm2
  document\binary\mpack\mpack_node_is_missing(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:709](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L709) · [mpack-node.h:715](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L715)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_80aa5a21cf072030).

- [`document\binary\mpack_node_is_nil`](../../docs/core_catalog/bindings/document.lm2#L2706)

  Returns true if the given node is a nil node; false otherwise.

  **Call shape [`mpack_node_is_nil`](../../docs/core_catalog/bindings/document.lm2#L2706):**

  ```lm2
  document\binary\mpack\mpack_node_is_nil(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:701](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L701) · [mpack-node.h:707](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L707)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e215a315c702297c).

- [`document\binary\mpack_node_map_contains_cstr`](../../docs/core_catalog/bindings/document.lm2#L3370)

  Returns true if the given node map contains exactly one entry with the given null-terminated string key.

  **Call shape [`mpack_node_map_contains_cstr`](../../docs/core_catalog/bindings/document.lm2#L3370):**

  ```lm2
  document\binary\mpack\mpack_node_map_contains_cstr(input_node input_cstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1444](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1444) · [mpack-node.h:1454](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1454)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7aee2ef055431f3a).

- [`document\binary\mpack_node_map_contains_str`](../../docs/core_catalog/bindings/document.lm2#L3411)

  Returns true if the given node map contains exactly one entry with the given string key.

  **Call shape [`mpack_node_map_contains_str`](../../docs/core_catalog/bindings/document.lm2#L3411):**

  ```lm2
  document\binary\mpack\mpack_node_map_contains_str(input_node input_str input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1432](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1432) · [mpack-node.h:1442](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1442)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9b48f7ccf16fea57).

- [`document\binary\mpack_node_map_count`](../../docs/core_catalog/bindings/document.lm2#L2965)

  Returns the number of key/value pairs in the given map node. Raises mpack_error_type and returns 0 if the given node is not a map.

  **Call shape [`mpack_node_map_count`](../../docs/core_catalog/bindings/document.lm2#L2965):**

  ```lm2
  document\binary\mpack\mpack_node_map_count(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1249](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1249) · [mpack-node.h:1253](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1253)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e1688af0beb96e2f).

- [`document\binary\mpack_node_map_cstr`](../../docs/core_catalog/bindings/document.lm2#L3348)

  Returns the value node in the given map for the given null-terminated string key.

  **Result:** The value node for the given key, or a nil node in case of error

  **Call shape [`mpack_node_map_cstr`](../../docs/core_catalog/bindings/document.lm2#L3348):**

  ```lm2
  document\binary\mpack\mpack_node_map_cstr(input_node input_cstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1374](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1374) · [mpack-node.h:1389](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1389)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_62e5d3015c2fde2a).

- [`document\binary\mpack_node_map_cstr_optional`](../../docs/core_catalog/bindings/document.lm2#L3358)

  Returns the value node in the given map for the given null-terminated string key, or a missing node if the map does not contain the given key.

  **Result:** The value node for the given key, or a missing node if the key does
  not exist, or a nil node in case of error

  **Call shape [`mpack_node_map_cstr_optional`](../../docs/core_catalog/bindings/document.lm2#L3358):**

  ```lm2
  document\binary\mpack\mpack_node_map_cstr_optional(input_node input_cstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1391](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1391) · [mpack-node.h:1406](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1406)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5dbf72629ba11efd).

- [`document\binary\mpack_node_map_key_at`](../../docs/core_catalog/bindings/document.lm2#L3608)

  Returns the key node in the given map at the given index.

  **Call shape [`mpack_node_map_key_at`](../../docs/core_catalog/bindings/document.lm2#L3608):**

  ```lm2
  document\binary\mpack\mpack_node_map_key_at(input_node input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1255](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1255) · [mpack-node.h:1263](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1263)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_50280feed42a49a1).

- [`document\binary\mpack_node_map_str`](../../docs/core_catalog/bindings/document.lm2#L3386)

  Returns the value node in the given map for the given string key.

  **Result:** The value node for the given key, or a nil node in case of error

  **Call shape [`mpack_node_map_str`](../../docs/core_catalog/bindings/document.lm2#L3386):**

  ```lm2
  document\binary\mpack\mpack_node_map_str(input_node input_str input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1341](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1341) · [mpack-node.h:1355](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1355)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_be5967df3d5709d6).

- [`document\binary\mpack_node_map_str_optional`](../../docs/core_catalog/bindings/document.lm2#L3397)

  Returns the value node in the given map for the given string key, or a missing node if the map does not contain the given key.

  **Result:** The value node for the given key, or a missing node if the key does
  not exist, or a nil node in case of error

  **Call shape [`mpack_node_map_str_optional`](../../docs/core_catalog/bindings/document.lm2#L3397):**

  ```lm2
  document\binary\mpack\mpack_node_map_str_optional(input_node input_str input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1357](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1357) · [mpack-node.h:1372](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1372)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_3bc6b4d00a11c600).

- [`document\binary\mpack_node_map_value_at`](../../docs/core_catalog/bindings/document.lm2#L3615)

  Returns the value node in the given map at the given index.

  **Call shape [`mpack_node_map_value_at`](../../docs/core_catalog/bindings/document.lm2#L3615):**

  ```lm2
  document\binary\mpack\mpack_node_map_value_at(input_node input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1265](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1265) · [mpack-node.h:1273](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1273)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7e696fc0231a534e).

- [`document\binary\mpack_node_missing`](../../docs/core_catalog/bindings/document.lm2#L3008)

  Checks that the given node indicates a missing node, raising @ref mpack_error_type otherwise.

  **Call shape [`mpack_node_missing`](../../docs/core_catalog/bindings/document.lm2#L3008):**

  ```lm2
  document\binary\mpack\mpack_node_missing(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:725](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L725) · [mpack-node.h:731](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L731)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2ac2e5d68a7d174d).

- [`document\binary\mpack_node_nil`](../../docs/core_catalog/bindings/document.lm2#L3014)

  Checks that the given node is of nil type, raising `mpack_error_type` otherwise.

  **Call shape [`mpack_node_nil`](../../docs/core_catalog/bindings/document.lm2#L3014):**

  ```lm2
  document\binary\mpack\mpack_node_nil(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:717](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L717) · [mpack-node.h:723](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L723)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_33554f47e6c5a28f).

- [`document\binary\mpack_node_str`](../../docs/core_catalog/bindings/document.lm2#L2784)

  Returns a pointer to the data contained by this node, ensuring the node is a string.

  **Call shape [`mpack_node_str`](../../docs/core_catalog/bindings/document.lm2#L2784):**

  ```lm2
  document\binary\mpack\mpack_node_str(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1003](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1003) · [mpack-node.h:1018](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1018)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2a24971eefa6d957).

- [`document\binary\mpack_node_strlen`](../../docs/core_catalog/bindings/document.lm2#L2971)

  Returns the length in bytes of the given string node. This does not include any null-terminator.

  **Call shape [`mpack_node_strlen`](../../docs/core_catalog/bindings/document.lm2#L2971):**

  ```lm2
  document\binary\mpack\mpack_node_strlen(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:993](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L993) · [mpack-node.h:1001](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1001)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f0d4c2e1e347c765).

- [`document\binary\mpack_node_tag`](../../docs/core_catalog/bindings/document.lm2#L2804)

  Returns a tag describing the given node, or a nil tag if the tree is in an error state.

  **Call shape [`mpack_node_tag`](../../docs/core_catalog/bindings/document.lm2#L2804):**

  ```lm2
  document\binary\mpack\mpack_node_tag(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:623](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L623) · [mpack-node.h:627](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L627)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7656a7bc88de37c1).

- [`document\binary\mpack_node_timestamp`](../../docs/core_catalog/bindings/document.lm2#L2814)

  Returns a timestamp.

  **Call shape [`mpack_node_timestamp`](../../docs/core_catalog/bindings/document.lm2#L2814):**

  ```lm2
  document\binary\mpack\mpack_node_timestamp(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.c:1424](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.c#L1424) · [mpack-node.h:885](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L885)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f6d20468db03edfc).

- [`document\binary\mpack_node_timestamp_nanoseconds`](../../docs/core_catalog/bindings/document.lm2#L2859)

  Returns a timestamp's additional nanoseconds.

  **Result:** A nanosecond count between 0 and 999,999,999 inclusive.

  **Call shape [`mpack_node_timestamp_nanoseconds`](../../docs/core_catalog/bindings/document.lm2#L2859):**

  ```lm2
  document\binary\mpack\mpack_node_timestamp_nanoseconds(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:903](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L903) · [mpack-node.h:911](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L911)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0a65e8900c78fc0e).

- [`document\binary\mpack_node_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L2745)

  Returns a timestamp's (signed) seconds since 1970-01-01T00:00:00Z.

  **Call shape [`mpack_node_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L2745):**

  ```lm2
  document\binary\mpack\mpack_node_timestamp_seconds(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:894](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L894) · [mpack-node.h:901](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L901)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6aa02392b4941388).

- [`document\binary\mpack_node_true`](../../docs/core_catalog/bindings/document.lm2#L3032)

  Checks if the given node is of bool type with value true, raising mpack_error_type otherwise.

  **Call shape [`mpack_node_true`](../../docs/core_catalog/bindings/document.lm2#L3032):**

  ```lm2
  document\binary\mpack\mpack_node_true(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:739](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L739) · [mpack-node.h:743](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L743)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1fb98c999c4a5648).

- [`document\binary\mpack_node_type`](../../docs/core_catalog/bindings/document.lm2#L2824)

  Returns the type of the node.

  **Call shape [`mpack_node_type`](../../docs/core_catalog/bindings/document.lm2#L2824):**

  ```lm2
  document\binary\mpack\mpack_node_type(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:696](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L696) · [mpack-node.h:699](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L699)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7de0e2ff9825e9f5).

- [`document\binary\mpack_node_utf8_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L3644)

  Allocates a new null-terminated string using MPACK_MALLOC() with the UTF-8 string contained by this node.

  **Result:** The allocated string, or NULL if any error occurs.

  **Call shape [`mpack_node_utf8_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L3644):**

  ```lm2
  document\binary\mpack\mpack_node_utf8_cstr_alloc(input_node input_maxsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:1146](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1146) · [mpack-node.h:1164](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1164)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b23aef466c03bc40).

- [`document\binary\mpack_tag_array`](../../docs/core_catalog/bindings/document.lm2#L2490)

  **Call shape [`mpack_tag_array`](../../docs/core_catalog/bindings/document.lm2#L2490):**

  ```lm2
  document\binary\mpack\mpack_tag_array(input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:805](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L805) · [mpack-common.h:806](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L806)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ab0a9b87d158aeeb).

- [`document\binary\mpack_tag_array_count`](../../docs/core_catalog/bindings/document.lm2#L6314)

  Gets the number of elements in an array tag.

  **Call shape [`mpack_tag_array_count`](../../docs/core_catalog/bindings/document.lm2#L6314):**

  ```lm2
  document\binary\mpack\mpack_tag_array_count(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:528](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L528) · [mpack-common.h:536](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L536)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_16462462601c975c).

- [`document\binary\mpack_tag_make_array`](../../docs/core_catalog/bindings/document.lm2#L3081)

  Generates an array tag.

  **Call shape [`mpack_tag_make_array`](../../docs/core_catalog/bindings/document.lm2#L3081):**

  ```lm2
  document\binary\mpack\mpack_tag_make_array(input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:373](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L373) · [mpack-common.h:374](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L374)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_25667c6f7a638ca4).

- [`document\binary\mpack_tag_make_map`](../../docs/core_catalog/bindings/document.lm2#L3087)

  Generates a map tag.

  **Call shape [`mpack_tag_make_map`](../../docs/core_catalog/bindings/document.lm2#L3087):**

  ```lm2
  document\binary\mpack\mpack_tag_make_map(input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:381](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L381) · [mpack-common.h:382](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fa7175142e48da1b).

- [`document\binary\mpack_tag_map`](../../docs/core_catalog/bindings/document.lm2#L2495)

  **Call shape [`mpack_tag_map`](../../docs/core_catalog/bindings/document.lm2#L2495):**

  ```lm2
  document\binary\mpack\mpack_tag_map(input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:810](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L810) · [mpack-common.h:811](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L811)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d8276d3be225a146).

- [`document\binary\mpack_tag_map_count`](../../docs/core_catalog/bindings/document.lm2#L6338)

  Gets the number of key-value pairs in a map tag.

  **Call shape [`mpack_tag_map_count`](../../docs/core_catalog/bindings/document.lm2#L6338):**

  ```lm2
  document\binary\mpack\mpack_tag_map_count(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:541](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L541) · [mpack-common.h:549](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_20d93423fcb376bb).

<a id="example-capi_16462462601c975c"></a>
#### Call template: `document\binary\mpack_tag_array_count`

Read the element count from a valid array tag.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @c.mpack_tag_t: tag
        return: c.uint32_t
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

[LMX example](../../docs/core_catalog/bindings/archives_mpack.help.lm2#L46) · [LMX test](../../docs/core_catalog/bindings/archives_mpack.help.lm2#L59)

Test execution status: `NOT_RUN`.

### Strings and binary values

| Arguments | Meaning and use |
| --- | --- |
| `ctx` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `value`, `obj`, `tag` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `length`, `buffer`, `buflen`, `next`, `size`, `result` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |
| `data`, `type`, `exttype`, `string`, `flags` | Text/bytes and their type, extension code or semantic tag. Flags and limits select representation and the permitted range. |

- [`document\binary\cbor_value_begin_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L15399)

  **Call shape [`cbor_value_begin_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L15399):**

  ```lm2
  document\binary\tinycbor\cbor_value_begin_string_iteration(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:533](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L533)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_aad7518bc060bdde).

- [`document\binary\cbor_value_calculate_string_length`](../../docs/core_catalog/bindings/document.lm2#L14947)

  Calculates the length of the byte or text string that `value` points to and stores it in `len.` If the iterator `value` does not point to a text string or a byte string, the behaviour is undefined, so checking with \ref cbor_value_get_type, with `cbor_value_is_text_string` or \ref cbor_value_is_byte_string is recommended.

  **Call shape [`cbor_value_calculate_string_length`](../../docs/core_catalog/bindings/document.lm2#L14947):**

  ```lm2
  document\binary\tinycbor\cbor_value_calculate_string_length(input_value input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cborparser.c:936](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L936) · [cbor.h:491](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L491)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_096c8c82958c03c6).

- [`document\binary\cbor_value_copy_byte_string`](../../docs/core_catalog/bindings/document.lm2#L14878)

  **Call shape [`cbor_value_copy_byte_string`](../../docs/core_catalog/bindings/document.lm2#L14878):**

  ```lm2
  document\binary\tinycbor\cbor_value_copy_byte_string(input_value input_buffer input_buflen input_next)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:499](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L499)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_05cab97bd7031e86).

- [`document\binary\cbor_value_copy_text_string`](../../docs/core_catalog/bindings/document.lm2#L14744)

  **Call shape [`cbor_value_copy_text_string`](../../docs/core_catalog/bindings/document.lm2#L14744):**

  ```lm2
  document\binary\tinycbor\cbor_value_copy_text_string(input_value input_buffer input_buflen input_next)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:493](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L493)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_d0c93f6cd720fd8a).

- [`document\binary\cbor_value_dup_byte_string`](../../docs/core_catalog/bindings/document.lm2#L14728)

  **Call shape [`cbor_value_dup_byte_string`](../../docs/core_catalog/bindings/document.lm2#L14728):**

  ```lm2
  document\binary\tinycbor\cbor_value_dup_byte_string(input_value input_buffer input_buflen input_next)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:512](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_e9508f1d1f19ca9e).

- [`document\binary\cbor_value_dup_text_string`](../../docs/core_catalog/bindings/document.lm2#L14760)

  **Call shape [`cbor_value_dup_text_string`](../../docs/core_catalog/bindings/document.lm2#L14760):**

  ```lm2
  document\binary\tinycbor\cbor_value_dup_text_string(input_value input_buffer input_buflen input_next)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:506](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L506)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_02b53f8dda3c1959).

- [`document\binary\cbor_value_is_byte_string`](../../docs/core_catalog/bindings/document.lm2#L14510)

  Strings

  **Call shape [`cbor_value_is_byte_string`](../../docs/core_catalog/bindings/document.lm2#L14510):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_byte_string(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:467](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L467) · [cbor.h:468](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L468)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_a67b2cea9c83f642).

- [`document\binary\cbor_value_is_text_string`](../../docs/core_catalog/bindings/document.lm2#L14570)

  **Call shape [`cbor_value_is_text_string`](../../docs/core_catalog/bindings/document.lm2#L14570):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_text_string(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:470](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L470)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_ca664bb3647a78a4).

- [`document\binary\cbor_value_string_iteration_at_end`](../../docs/core_catalog/bindings/document.lm2#L14590)

  **Call shape [`cbor_value_string_iteration_at_end`](../../docs/core_catalog/bindings/document.lm2#L14590):**

  ```lm2
  document\binary\tinycbor\cbor_value_string_iteration_at_end(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:526](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L526)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_015f229ff25f7b26).

- [`document\binary\cbor_value_text_string_equals`](../../docs/core_catalog/bindings/document.lm2#L14652)

  Compares the entry `value` with the string `string` and stores the result in `result.` If the value is different from `string` `result` will contain `false.`

  **Call shape [`cbor_value_text_string_equals`](../../docs/core_catalog/bindings/document.lm2#L14652):**

  ```lm2
  document\binary\tinycbor\cbor_value_text_string_equals(input_value input_string input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cborparser.c:1296](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L1296) · [cbor.h:562](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L562)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_71903a288229a3c0).

- [`document\binary\cbor_value_to_pretty_stream`](../../docs/core_catalog/bindings/document.lm2#L14608)

  Converts the current CBOR type pointed by `value` to its textual representation and writes it to the stream by calling the `streamFunction.` If an error occurs, this function returns an error code similar to CborParsing.

  **Call shape [`cbor_value_to_pretty_stream`](../../docs/core_catalog/bindings/document.lm2#L14608):**

  ```lm2
  document\binary\tinycbor\cbor_value_to_pretty_stream(input_streamFunction input_token input_value input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cborpretty.c:558](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborpretty.c#L558) · [cbor.h:706](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L706)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_2074081b3bf81f81).

- [`document\binary\cmp_object_as_bin`](../../docs/core_catalog/bindings/document.lm2#L829)

  **Call shape [`cmp_object_as_bin`](../../docs/core_catalog/bindings/document.lm2#L829):**

  ```lm2
  document\binary\cmp\cmp_object_as_bin(input_obj input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:545](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L545)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3f4e9f8a777e8c8f).

- [`document\binary\cmp_object_as_ext`](../../docs/core_catalog/bindings/document.lm2#L788)

  **Call shape [`cmp_object_as_ext`](../../docs/core_catalog/bindings/document.lm2#L788):**

  ```lm2
  document\binary\cmp\cmp_object_as_ext(input_obj input_type input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:548](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L548)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_099616cade140962).

- [`document\binary\cmp_object_as_str`](../../docs/core_catalog/bindings/document.lm2#L841)

  **Call shape [`cmp_object_as_str`](../../docs/core_catalog/bindings/document.lm2#L841):**

  ```lm2
  document\binary\cmp\cmp_object_as_str(input_obj input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:544](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L544)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_fa39518565586329).

- [`document\binary\cmp_object_is_bin`](../../docs/core_catalog/bindings/document.lm2#L617)

  **Call shape [`cmp_object_is_bin`](../../docs/core_catalog/bindings/document.lm2#L617):**

  ```lm2
  document\binary\cmp\cmp_object_is_bin(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:526](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L526)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_f72b4aa6c9a1cfce).

- [`document\binary\cmp_object_is_ext`](../../docs/core_catalog/bindings/document.lm2#L637)

  **Call shape [`cmp_object_is_ext`](../../docs/core_catalog/bindings/document.lm2#L637):**

  ```lm2
  document\binary\cmp\cmp_object_is_ext(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:529](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_01aefe347850432f).

- [`document\binary\cmp_object_is_str`](../../docs/core_catalog/bindings/document.lm2#L683)

  **Call shape [`cmp_object_is_str`](../../docs/core_catalog/bindings/document.lm2#L683):**

  ```lm2
  document\binary\cmp\cmp_object_is_str(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:525](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L525)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_1ac5dff37f26a81e).

- [`document\binary\cmp_object_to_bin`](../../docs/core_catalog/bindings/document.lm2#L1270)

  **Call shape [`cmp_object_to_bin`](../../docs/core_catalog/bindings/document.lm2#L1270):**

  ```lm2
  document\binary\cmp\cmp_object_to_bin(input_ctx input_obj input_data input_buf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:551](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L551)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_e546ee344773b4e7).

- [`document\binary\cmp_object_to_str`](../../docs/core_catalog/bindings/document.lm2#L1286)

  **Call shape [`cmp_object_to_str`](../../docs/core_catalog/bindings/document.lm2#L1286):**

  ```lm2
  document\binary\cmp\cmp_object_to_str(input_ctx input_obj input_data input_buf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:550](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L550)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_052002edec359ef7).

- [`document\binary\mpack_tag_bin`](../../docs/core_catalog/bindings/document.lm2#L2504)

  **Call shape [`mpack_tag_bin`](../../docs/core_catalog/bindings/document.lm2#L2504):**

  ```lm2
  document\binary\mpack\mpack_tag_bin(input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:820](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L820) · [mpack-common.h:821](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L821)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_45a6f9a1a3683af5).

- [`document\binary\mpack_tag_bin_length`](../../docs/core_catalog/bindings/document.lm2#L6320)

  Gets the length in bytes of a bin-type tag.

  **Call shape [`mpack_tag_bin_length`](../../docs/core_catalog/bindings/document.lm2#L6320):**

  ```lm2
  document\binary\mpack\mpack_tag_bin_length(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:567](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L567) · [mpack-common.h:575](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L575)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ddda060de90c8e35).

- [`document\binary\mpack_tag_bytes`](../../docs/core_catalog/bindings/document.lm2#L6326)

  Gets the length in bytes of a str-, bin- or ext-type tag.

  **Call shape [`mpack_tag_bytes`](../../docs/core_catalog/bindings/document.lm2#L6326):**

  ```lm2
  document\binary\mpack\mpack_tag_bytes(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:612](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L612) · [mpack-common.h:623](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L623)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_11dc1d7811d71460).

- [`document\binary\mpack_tag_ext`](../../docs/core_catalog/bindings/document.lm2#L3162)

  **Call shape [`mpack_tag_ext`](../../docs/core_catalog/bindings/document.lm2#L3162):**

  ```lm2
  document\binary\mpack\mpack_tag_ext(input_exttype input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:826](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L826) · [mpack-common.h:827](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L827)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cc52c2d0211f2529).

- [`document\binary\mpack_tag_ext_exttype`](../../docs/core_catalog/bindings/document.lm2#L6294)

  Gets the extension type (exttype) of an ext-type tag.

  **Call shape [`mpack_tag_ext_exttype`](../../docs/core_catalog/bindings/document.lm2#L6294):**

  ```lm2
  document\binary\mpack\mpack_tag_ext_exttype(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:596](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L596) · [mpack-common.h:606](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L606)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_45c40b305d178bf6).

- [`document\binary\mpack_tag_ext_length`](../../docs/core_catalog/bindings/document.lm2#L6332)

  Gets the length in bytes of an ext-type tag.

  **Call shape [`mpack_tag_ext_length`](../../docs/core_catalog/bindings/document.lm2#L6332):**

  ```lm2
  document\binary\mpack\mpack_tag_ext_length(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:581](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L581) · [mpack-common.h:591](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L591)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b413c11326296a00).

- [`document\binary\mpack_tag_make_bin`](../../docs/core_catalog/bindings/document.lm2#L3097)

  Generates a bin tag.

  **Call shape [`mpack_tag_make_bin`](../../docs/core_catalog/bindings/document.lm2#L3097):**

  ```lm2
  document\binary\mpack\mpack_tag_make_bin(input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:397](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L397) · [mpack-common.h:398](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L398)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6fa76d440c8a4648).

- [`document\binary\mpack_tag_make_ext`](../../docs/core_catalog/bindings/document.lm2#L3175)

  Generates an ext tag.

  **Call shape [`mpack_tag_make_ext`](../../docs/core_catalog/bindings/document.lm2#L3175):**

  ```lm2
  document\binary\mpack\mpack_tag_make_ext(input_exttype input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:406](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L406) · [mpack-common.h:411](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L411)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e42ccc50ac8d0c5c).

- [`document\binary\mpack_tag_make_str`](../../docs/core_catalog/bindings/document.lm2#L3103)

  Generates a str tag.

  **Call shape [`mpack_tag_make_str`](../../docs/core_catalog/bindings/document.lm2#L3103):**

  ```lm2
  document\binary\mpack\mpack_tag_make_str(input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:389](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L389) · [mpack-common.h:390](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L390)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9e5a20e66dc63617).

- [`document\binary\mpack_tag_str`](../../docs/core_catalog/bindings/document.lm2#L2509)

  **Call shape [`mpack_tag_str`](../../docs/core_catalog/bindings/document.lm2#L2509):**

  ```lm2
  document\binary\mpack\mpack_tag_str(input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:815](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L815) · [mpack-common.h:816](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L816)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_28f0124a4cd12f88).

- [`document\binary\mpack_tag_str_length`](../../docs/core_catalog/bindings/document.lm2#L6344)

  Gets the length in bytes of a str-type tag.

  **Call shape [`mpack_tag_str_length`](../../docs/core_catalog/bindings/document.lm2#L6344):**

  ```lm2
  document\binary\mpack\mpack_tag_str_length(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:554](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L554) · [mpack-common.h:562](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L562)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_525e780db4f15c6a).

- [`document\binary\mpack_type_to_string`](../../docs/core_catalog/bindings/document.lm2#L3070)

  Converts an MPack type to a string. This function returns an empty string when MPACK_DEBUG is not set.

  **Call shape [`mpack_type_to_string`](../../docs/core_catalog/bindings/document.lm2#L3070):**

  ```lm2
  document\binary\mpack\mpack_type_to_string(input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:210](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L210) · [mpack-common.h:214](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fc0210441f572c98).

### Types, tags and empty values

| Arguments | Meaning and use |
| --- | --- |
| `it`, `ctx`, `tree`, `pUOutBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `obj`, `value`, `it`, `tag` | A format node, value or tag. An iterator selects the current item; child/element identifies a nested item during traversal. |
| `buffer`, `buffer_size`, `out` | A container index/count or result buffer with its length. In TinyCBOR, next receives the position after the string/value that was read. |
| `data`, `uValue`, `prefix`, `prefix_size`, `limit`, `flags` | Text/bytes and their type, extension code or semantic tag. Flags and limits select representation and the permitted range. |

- [`document\binary\UsefulBuf_IsEmpty`](../../docs/core_catalog/bindings/document.lm2#L7868)

  Check if a `UsefulBuf` is empty or not.

  **Result:** 1 if it is empty, 0 if not.

  An "empty" `UsefulBuf` is one that has a value and can be
  considered to be set, but that value is of zero length.  It is
  empty when `len` is zero. It doesn't matter what the `ptr` is.

  Many uses will not need to clearly distinguish a `NULL` @ref
  UsefulBuf from an empty one and can have the `ptr` `NULL` and the

  **Call shape [`UsefulBuf_IsEmpty`](../../docs/core_catalog/bindings/document.lm2#L7868):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsEmpty(input_UB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [UsefulBuf.h:355](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L355) · [UsefulBuf.h:372](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L372)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_240580e68d9c26ab).

- [`document\binary\UsefulBuf_IsEmptyC`](../../docs/core_catalog/bindings/document.lm2#L7907)

  Check if a `UsefulBufC` is empty or not.

  **Result:** 1 if it is empty, 0 if not.

  **Call shape [`UsefulBuf_IsEmptyC`](../../docs/core_catalog/bindings/document.lm2#L7907):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsEmptyC(input_UB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [UsefulBuf.h:375](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L375) · [UsefulBuf.h:382](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_e14c215edcdfe043).

- [`document\binary\UsefulBuf_IsNULL`](../../docs/core_catalog/bindings/document.lm2#L7875)

  Check if a `UsefulBuf` is `NULLUsefulBuf` or not.

  **Result:** 1 if it is `NULLUsefulBuf`, 0 if not.

  **Call shape [`UsefulBuf_IsNULL`](../../docs/core_catalog/bindings/document.lm2#L7875):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsNULL(input_UB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [UsefulBuf.h:335](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L335) · [UsefulBuf.h:342](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_ff1bab28f9e7be11).

- [`document\binary\UsefulBuf_IsNULLC`](../../docs/core_catalog/bindings/document.lm2#L7914)

  Check if a `UsefulBufC` is `NULLUsefulBufC` or not.

  **Result:** 1 if it is `NULLUsefulBufC`, 0 if not.

  **Call shape [`UsefulBuf_IsNULLC`](../../docs/core_catalog/bindings/document.lm2#L7914):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsNULLC(input_UB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [UsefulBuf.h:345](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L345) · [UsefulBuf.h:352](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L352)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_c1c0284a609bdf33).

- [`document\binary\UsefulBuf_IsNULLOrEmpty`](../../docs/core_catalog/bindings/document.lm2#L7882)

  Check if a `UsefulBuf` is `NULLUsefulBuf` or empty.

  **Result:** 1 if it is either `NULLUsefulBuf` or empty, 0 if not.

  **Call shape [`UsefulBuf_IsNULLOrEmpty`](../../docs/core_catalog/bindings/document.lm2#L7882):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsNULLOrEmpty(input_UB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [UsefulBuf.h:385](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L385) · [UsefulBuf.h:392](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L392)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_d8e717f5f0a78fda).

- [`document\binary\UsefulBuf_IsNULLOrEmptyC`](../../docs/core_catalog/bindings/document.lm2#L7921)

  Check if a `UsefulBufC` is `NULLUsefulBufC` or empty.

  **Result:** 1 if it is either `NULLUsefulBufC` or empty, 0 if not.

  **Call shape [`UsefulBuf_IsNULLOrEmptyC`](../../docs/core_catalog/bindings/document.lm2#L7921):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsNULLOrEmptyC(input_UB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [UsefulBuf.h:395](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L395) · [UsefulBuf.h:402](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L402)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_4958fcbcba68b184).

- [`document\binary\UsefulBuf_IsValue`](../../docs/core_catalog/bindings/document.lm2#L8295)

  Find first byte that is not a particular byte value.

  **Result:** Offset of first byte that isn't `uValue` or

  **Call shape [`UsefulBuf_IsValue`](../../docs/core_catalog/bindings/document.lm2#L8295):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsValue(input_UB input_uValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [UsefulBuf.c:110](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L110) · [UsefulBuf.h:629](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L629)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_740c9239e8013182).

- [`document\binary\UsefulOutBuf_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L13587)

  Returns 1 if buffer given to UsefulOutBuf_Init() was `NULL.`

  **Result:** 1 if buffer given to UsefulOutBuf_Init() was `NULL.`

  Giving a `NULL` output buffer to UsefulOutBuf_Init() is used when
  just calculating the length of the encoded data.

  **Call shape [`UsefulOutBuf_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L13587):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_IsBufferNULL(input_pUOutBuf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [UsefulBuf.h:1301](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1301) · [UsefulBuf.h:1311](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1311)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_18ecc524cbac5131).

- [`document\binary\cbor_value_at_end`](../../docs/core_catalog/bindings/document.lm2#L14465)

  **Call shape [`cbor_value_at_end`](../../docs/core_catalog/bindings/document.lm2#L14465):**

  ```lm2
  document\binary\tinycbor\cbor_value_at_end(input_it)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:360](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L360)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_1af0653482f65322).

- [`document\binary\cbor_value_is_length_known`](../../docs/core_catalog/bindings/document.lm2#L14537)

  **Call shape [`cbor_value_is_length_known`](../../docs/core_catalog/bindings/document.lm2#L14537):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_length_known(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:453](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L453)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_c1957140e474c03a).

- [`document\binary\cbor_value_is_null`](../../docs/core_catalog/bindings/document.lm2#L14553)

  Null & undefined type

  **Call shape [`cbor_value_is_null`](../../docs/core_catalog/bindings/document.lm2#L14553):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_null(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:384](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L384) · [cbor.h:385](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L385)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_af63011461e99dd4).

- [`document\binary\cbor_value_is_simple_type`](../../docs/core_catalog/bindings/document.lm2#L14559)

  Simple types

  **Call shape [`cbor_value_is_simple_type`](../../docs/core_catalog/bindings/document.lm2#L14559):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_simple_type(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:400](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L400) · [cbor.h:401](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_ebcbf7e0173784de).

- [`document\binary\cbor_value_is_tag`](../../docs/core_catalog/bindings/document.lm2#L14565)

  Tags

  **Call shape [`cbor_value_is_tag`](../../docs/core_catalog/bindings/document.lm2#L14565):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_tag(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:456](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L456) · [cbor.h:457](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_71b4abcc695ccfdd).

- [`document\binary\cbor_value_is_undefined`](../../docs/core_catalog/bindings/document.lm2#L14575)

  **Call shape [`cbor_value_is_undefined`](../../docs/core_catalog/bindings/document.lm2#L14575):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_undefined(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:387](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L387)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_c9809536c609ebe4).

- [`document\binary\cbor_value_is_valid`](../../docs/core_catalog/bindings/document.lm2#L14585)

  **Call shape [`cbor_value_is_valid`](../../docs/core_catalog/bindings/document.lm2#L14585):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_valid(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:379](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L379)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_e5d715e8e5b394f8).

- [`document\binary\cbor_value_reparse`](../../docs/core_catalog/bindings/document.lm2#L15383)

  const uint8_t *cbor_value_get_next_byte(const CborValue *it)

  **Call shape [`cbor_value_reparse`](../../docs/core_catalog/bindings/document.lm2#L15383):**

  ```lm2
  document\binary\tinycbor\cbor_value_reparse(input_it)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cborparser.c:372](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L372) · [cbor.h:364](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L364)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_fe7dea9d4c6a1870).

- [`document\binary\cbor_value_skip_tag`](../../docs/core_catalog/bindings/document.lm2#L15390)

  Advances the CBOR value `it` until it no longer points to a tag. If `it` is already not pointing to a tag, then this function returns it unchanged.

  **Call shape [`cbor_value_skip_tag`](../../docs/core_catalog/bindings/document.lm2#L15390):**

  ```lm2
  document\binary\tinycbor\cbor_value_skip_tag(input_it)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cborparser.c:533](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L533) · [cbor.h:465](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L465)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_87b6c7149ae690cc).

- [`document\binary\cbor_value_to_pretty`](../../docs/core_catalog/bindings/document.lm2#L15312)

  **Call shape [`cbor_value_to_pretty`](../../docs/core_catalog/bindings/document.lm2#L15312):**

  ```lm2
  document\binary\tinycbor\cbor_value_to_pretty(input_out input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cbor.h:712](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L712)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_49b1d2618442d29d).

- [`document\binary\cbor_value_validate`](../../docs/core_catalog/bindings/document.lm2#L14700)

  Performs a full validation, controlled by the `flags` options, of the CBOR stream pointed by `it` and returns the error it found. If no error was found, it returns CborNoError and the application can iterate over the items with certainty that no errors will appear during parsing.

  **Call shape [`cbor_value_validate`](../../docs/core_catalog/bindings/document.lm2#L14700):**

  ```lm2
  document\binary\tinycbor\cbor_value_validate(input_it input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cborvalidation.c:626](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborvalidation.c#L626) · [cbor.h:680](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L680)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_d1d1b3736292a29c).

- [`document\binary\cbor_value_validate_basic`](../../docs/core_catalog/bindings/document.lm2#L14456)

  Performs a basic validation of the CBOR stream pointed by `it` and returns the error it found. If no error was found, it returns CborNoError and the application can iterate over the items with certainty that no other errors will appear during parsing.

  **Call shape [`cbor_value_validate_basic`](../../docs/core_catalog/bindings/document.lm2#L14456):**

  ```lm2
  document\binary\tinycbor\cbor_value_validate_basic(input_it)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cborparser.c:414](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborparser.c#L414) · [cbor.h:358](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L358)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_f6842a0b06e031f2).

- [`document\binary\cmp_object_as_char`](../../docs/core_catalog/bindings/document.lm2#L774)

  **Call shape [`cmp_object_as_char`](../../docs/core_catalog/bindings/document.lm2#L774):**

  ```lm2
  document\binary\cmp\cmp_object_as_char(input_obj input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:531](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L531)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_b55fc75e15ec4e10).

- [`document\binary\cmp_object_as_long`](../../docs/core_catalog/bindings/document.lm2#L756)

  **Call shape [`cmp_object_as_long`](../../docs/core_catalog/bindings/document.lm2#L756):**

  ```lm2
  document\binary\cmp\cmp_object_as_long(input_obj input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:534](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L534)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_0fc31368ad0faa54).

- [`document\binary\cmp_object_as_short`](../../docs/core_catalog/bindings/document.lm2#L732)

  **Call shape [`cmp_object_as_short`](../../docs/core_catalog/bindings/document.lm2#L732):**

  ```lm2
  document\binary\cmp\cmp_object_as_short(input_obj input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:532](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L532)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d654b1afb8f02b91).

- [`document\binary\cmp_object_as_uchar`](../../docs/core_catalog/bindings/document.lm2#L871)

  **Call shape [`cmp_object_as_uchar`](../../docs/core_catalog/bindings/document.lm2#L871):**

  ```lm2
  document\binary\cmp\cmp_object_as_uchar(input_obj input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:536](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L536)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3007fc834a02c3ff).

- [`document\binary\cmp_object_as_ulong`](../../docs/core_catalog/bindings/document.lm2#L859)

  **Call shape [`cmp_object_as_ulong`](../../docs/core_catalog/bindings/document.lm2#L859):**

  ```lm2
  document\binary\cmp\cmp_object_as_ulong(input_obj input_u)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:539](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L539)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_6d6babbc95cdf40b).

- [`document\binary\cmp_object_as_ushort`](../../docs/core_catalog/bindings/document.lm2#L800)

  **Call shape [`cmp_object_as_ushort`](../../docs/core_catalog/bindings/document.lm2#L800):**

  ```lm2
  document\binary\cmp\cmp_object_as_ushort(input_obj input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:537](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L537)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_6a6599d19c1ae86e).

- [`document\binary\cmp_object_is_char`](../../docs/core_catalog/bindings/document.lm2#L627)

  **Call shape [`cmp_object_is_char`](../../docs/core_catalog/bindings/document.lm2#L627):**

  ```lm2
  document\binary\cmp\cmp_object_is_char(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:511](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L511)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_ad8d08967e7cc141).

- [`document\binary\cmp_object_is_long`](../../docs/core_catalog/bindings/document.lm2#L658)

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

  **Call shape [`cmp_object_is_long`](../../docs/core_catalog/bindings/document.lm2#L658):**

  ```lm2
  document\binary\cmp\cmp_object_is_long(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.c:3066](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.c#L3066) · [cmp.h:514](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_46221a274e9be8e1).

- [`document\binary\cmp_object_is_nil`](../../docs/core_catalog/bindings/document.lm2#L668)

  **Call shape [`cmp_object_is_nil`](../../docs/core_catalog/bindings/document.lm2#L668):**

  ```lm2
  document\binary\cmp\cmp_object_is_nil(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:523](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L523)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_6a53fb22002fd686).

- [`document\binary\cmp_object_is_short`](../../docs/core_catalog/bindings/document.lm2#L673)

  **Call shape [`cmp_object_is_short`](../../docs/core_catalog/bindings/document.lm2#L673):**

  ```lm2
  document\binary\cmp\cmp_object_is_short(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:512](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_b1f5869b26b1c635).

- [`document\binary\cmp_object_is_uchar`](../../docs/core_catalog/bindings/document.lm2#L688)

  **Call shape [`cmp_object_is_uchar`](../../docs/core_catalog/bindings/document.lm2#L688):**

  ```lm2
  document\binary\cmp\cmp_object_is_uchar(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:516](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L516)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_7bba487c44e95017).

- [`document\binary\cmp_object_is_ulong`](../../docs/core_catalog/bindings/document.lm2#L703)

  **Call shape [`cmp_object_is_ulong`](../../docs/core_catalog/bindings/document.lm2#L703):**

  ```lm2
  document\binary\cmp\cmp_object_is_ulong(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:519](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L519)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_ff0157105cb8d1d3).

- [`document\binary\cmp_object_is_ushort`](../../docs/core_catalog/bindings/document.lm2#L708)

  **Call shape [`cmp_object_is_ushort`](../../docs/core_catalog/bindings/document.lm2#L708):**

  ```lm2
  document\binary\cmp\cmp_object_is_ushort(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:517](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L517)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_d1e4a15e0b84f446).

- [`document\binary\cmp_skip_object`](../../docs/core_catalog/bindings/document.lm2#L1652)

  Skips the next object from the backend. If that object is an array or map, this function will: - If `obj` is not `NULL`, fill in `obj` with that object - Set `ctx->error` to `SKIP_DEPTH_LIMIT_EXCEEDED_ERROR` - Return `false` Otherwise: - (Don't touch `obj`) - Return `true`

  **Call shape [`cmp_skip_object`](../../docs/core_catalog/bindings/document.lm2#L1652):**

  ```lm2
  document\binary\cmp\cmp_skip_object(input_ctx input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:326](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L326) · [cmp.h:336](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L336)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_5b63fc542c28038f).

- [`document\binary\cmp_skip_object_flat`](../../docs/core_catalog/bindings/document.lm2#L1662)

  This is similar to `cmp_skip_object`, except it tolerates flat arrays and maps. If when skipping such an array or map this function encounters another array/map, it will: - If `obj` is not `NULL`, fill in `obj` with that (nested) object - Set `ctx->error` to `SKIP_DEPTH_LIMIT_EXCEEDED_ERROR` - Return `false` Otherwise: - (Don't touch `obj`) - Return `true`

  **Call shape [`cmp_skip_object_flat`](../../docs/core_catalog/bindings/document.lm2#L1662):**

  ```lm2
  document\binary\cmp\cmp_skip_object_flat(input_ctx input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:338](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L338) · [cmp.h:353](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L353)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_493d9dc6212d2306).

- [`document\binary\cmp_skip_object_limit`](../../docs/core_catalog/bindings/document.lm2#L1677)

  WARNING: THIS FUNCTION IS DEPRECATED AND WILL BE REMOVED IN A FUTURE RELEASE

  **Call shape [`cmp_skip_object_limit`](../../docs/core_catalog/bindings/document.lm2#L1677):**

  ```lm2
  document\binary\cmp\cmp_skip_object_limit(input_ctx input_obj input_limit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:365](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L365) · [cmp.h:386](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L386)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_9526864fafb9fcc2).

- [`document\binary\cmp_skip_object_no_limit`](../../docs/core_catalog/bindings/document.lm2#L2186)

  This is similar to `cmp_skip_object`, except it will continually skip nested data structures.

  **Call shape [`cmp_skip_object_no_limit`](../../docs/core_catalog/bindings/document.lm2#L2186):**

  ```lm2
  document\binary\cmp\cmp_skip_object_no_limit(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cmp.h:355](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L355) · [cmp.h:363](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_0db799b62e5aa7c1).

- [`document\binary\mpack_node`](../../docs/core_catalog/bindings/document.lm2#L5181)

  internal functions

  **Call shape [`mpack_node`](../../docs/core_catalog/bindings/document.lm2#L5181):**

  ```lm2
  document\binary\mpack\mpack_node(input_tree input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:275](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L275) · [mpack-node.h:277](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9ba97b3760a75dc0).

- [`document\binary\mpack_tag_cmp`](../../docs/core_catalog/bindings/document.lm2#L3059)

  Compares two tags with an arbitrary fixed ordering. Returns 0 if the tags are equal, a negative integer if left comes before right, or a positive integer otherwise.

  **Call shape [`mpack_tag_cmp`](../../docs/core_catalog/bindings/document.lm2#L3059):**

  ```lm2
  document\binary\mpack\mpack_tag_cmp(input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:652](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L652) · [mpack-common.h:666](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L666)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_bbc083addf5f7e75).

- [`document\binary\mpack_tag_debug_describe`](../../docs/core_catalog/bindings/document.lm2#L3658)

  Generates a debug string description of the given tag into the given buffer.

  **Call shape [`mpack_tag_debug_describe`](../../docs/core_catalog/bindings/document.lm2#L3658):**

  ```lm2
  document\binary\mpack\mpack_tag_debug_describe(input_tag input_buffer input_buffer_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:701](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L701) · [mpack-common.h:707](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L707)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a667dfe9e86dceb4).

- [`document\binary\mpack_tag_debug_pseudo_json`](../../docs/core_catalog/bindings/document.lm2#L3676)

  Generates a json-like debug description of the given tag into the given buffer.

  **Call shape [`mpack_tag_debug_pseudo_json`](../../docs/core_catalog/bindings/document.lm2#L3676):**

  ```lm2
  document\binary\mpack\mpack_tag_debug_pseudo_json(input_tag input_buffer input_buffer_size input_prefix input_prefix_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:689](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L689) · [mpack-common.h:698](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L698)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cf9a7b54e64b30b9).

- [`document\binary\mpack_tag_equal`](../../docs/core_catalog/bindings/document.lm2#L3046)

  Compares two tags for equality. Tags are considered equal if the types are compatible and the values (for non-compound types) are equal.

  **Call shape [`mpack_tag_equal`](../../docs/core_catalog/bindings/document.lm2#L3046):**

  ```lm2
  document\binary\mpack\mpack_tag_equal(input_left input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:668](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L668) · [mpack-common.h:684](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L684)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8496173febf5ce3e).

- [`document\binary\mpack_tag_false`](../../docs/core_catalog/bindings/document.lm2#L5916)

  **Call shape [`mpack_tag_false`](../../docs/core_catalog/bindings/document.lm2#L5916):**

  ```lm2
  document\binary\mpack\mpack_tag_false()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [mpack-common.h:776](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L776) · [mpack-common.h:777](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L777)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_3e3b359fa1ff6edb).

- [`document\binary\mpack_tag_make_false`](../../docs/core_catalog/bindings/document.lm2#L5922)

  Generates a bool tag with value false.

  **Call shape [`mpack_tag_make_false`](../../docs/core_catalog/bindings/document.lm2#L5922):**

  ```lm2
  document\binary\mpack\mpack_tag_make_false()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [mpack-common.h:321](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L321) · [mpack-common.h:322](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L322)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_37ccd14beaa52601).

- [`document\binary\mpack_tag_make_nil`](../../docs/core_catalog/bindings/document.lm2#L5928)

  Generates a nil tag.

  **Call shape [`mpack_tag_make_nil`](../../docs/core_catalog/bindings/document.lm2#L5928):**

  ```lm2
  document\binary\mpack\mpack_tag_make_nil()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [mpack-common.h:298](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L298) · [mpack-common.h:299](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c9bee7f0232b73dc).

- [`document\binary\mpack_tag_make_true`](../../docs/core_catalog/bindings/document.lm2#L5934)

  Generates a bool tag with value true.

  **Call shape [`mpack_tag_make_true`](../../docs/core_catalog/bindings/document.lm2#L5934):**

  ```lm2
  document\binary\mpack\mpack_tag_make_true()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [mpack-common.h:313](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L313) · [mpack-common.h:314](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7dff2d38203a9da4).

- [`document\binary\mpack_tag_nil`](../../docs/core_catalog/bindings/document.lm2#L5939)

  **Call shape [`mpack_tag_nil`](../../docs/core_catalog/bindings/document.lm2#L5939):**

  ```lm2
  document\binary\mpack\mpack_tag_nil()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [mpack-common.h:761](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L761) · [mpack-common.h:762](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L762)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_697b1e7ee1fb1eb2).

- [`document\binary\mpack_tag_true`](../../docs/core_catalog/bindings/document.lm2#L5944)

  **Call shape [`mpack_tag_true`](../../docs/core_catalog/bindings/document.lm2#L5944):**

  ```lm2
  document\binary\mpack\mpack_tag_true()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [mpack-common.h:771](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L771) · [mpack-common.h:772](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L772)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_644e65908d26219e).

- [`document\binary\mpack_tag_type`](../../docs/core_catalog/bindings/document.lm2#L6304)

  Gets the type of a tag.

  **Call shape [`mpack_tag_type`](../../docs/core_catalog/bindings/document.lm2#L6304):**

  ```lm2
  document\binary\mpack\mpack_tag_type(input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-common.h:429](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L429) · [mpack-common.h:432](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L432)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_36bb2744bc542fe2).

- [`document\binary\mpack_tree_missing_node`](../../docs/core_catalog/bindings/document.lm2#L6412)

  **Call shape [`mpack_tree_missing_node`](../../docs/core_catalog/bindings/document.lm2#L6412):**

  ```lm2
  document\binary\mpack\mpack_tree_missing_node(input_tree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:292](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_40a8a008a7b13620).

- [`document\binary\mpack_tree_nil_node`](../../docs/core_catalog/bindings/document.lm2#L6417)

  **Call shape [`mpack_tree_nil_node`](../../docs/core_catalog/bindings/document.lm2#L6417):**

  ```lm2
  document\binary\mpack\mpack_tree_nil_node(input_tree)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpack-node.h:288](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L288)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_101e00d5a988acb0).

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
