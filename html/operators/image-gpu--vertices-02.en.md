# Vertices and attributes — 2

Vertices and attributes — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2277) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-vertices"></a>
## Vertices and attributes

Attributes connect vertex data to shader inputs. An array specifies component count, type, stride and offset; an index buffer lets multiple primitives reuse the same vertex.

<a id="family-vertices-layout"></a>
### Arrays and attribute layout

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `pointer`, `ptr`, `buffer`, `offset`, `relativeoffset`, `stride`, `ptrstride`, `type`, `size`, `fsize`, `normalized` | Attribute array or buffer with offset; size is component count, type is component type. offset/relativeoffset/stride are bytes. normalized enables integer-component normalization when converting to float. |
| `index`, `attribindex`, `bindingindex` | Attribute index, vertex-buffer binding index and vertex-array object. |
| `divisor` | Instances per attribute-element advance. Zero advances for each vertex. |
| `count` | Vertex-array selector or object array and count; first is the first binding to change. |

- [`image\gpu\glVertexAttribArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L33795)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribArrayObjectATI(index := input_index; size := input_size; type := input_type; normalized := input_normalized; stride := input_stride; buffer := input_buffer; offset := input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6655)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3947323d77b8e082).

- [`image\gpu\glVertexAttribBinding`](../../docs/core_catalog/bindings/image.lm2#L6440)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribBinding(attribindex := input_attribindex; bindingindex := input_bindingindex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2800)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56dbded1bf5d4c6b).

- [`image\gpu\glVertexAttribDivisor`](../../docs/core_catalog/bindings/image.lm2#L6748)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribDivisor(index := input_index; divisor := input_divisor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1887)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2ffc7a91b6f99a1e).

- [`image\gpu\glVertexAttribDivisorANGLE`](../../docs/core_catalog/bindings/image.lm2#L6765)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribDivisorANGLE(index := input_index; divisor := input_divisor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L897)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eaba5295f3d15f03).

- [`image\gpu\glVertexAttribDivisorARB`](../../docs/core_catalog/bindings/image.lm2#L6754)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribDivisorARB(index := input_index; divisor := input_divisor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3918)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8da64876872b0866).

- [`image\gpu\glVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L6771)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribDivisorEXT(index := input_index; divisor := input_divisor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1516)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27c6977042dd5cc8).

- [`image\gpu\glVertexAttribDivisorNV`](../../docs/core_catalog/bindings/image.lm2#L6777)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribDivisorNV(index := input_index; divisor := input_divisor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3043)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_deb23c45f7fc3cf8).

- [`image\gpu\glVertexAttribFormat`](../../docs/core_catalog/bindings/image.lm2#L33843)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribFormat(attribindex := input_attribindex; size := input_size; type := input_type; normalized := input_normalized; relativeoffset := input_relativeoffset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2797)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e068a5db6f434e8a).

- [`image\gpu\glVertexAttribFormatNV`](../../docs/core_catalog/bindings/image.lm2#L33773)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribFormatNV(index := input_index; size := input_size; type := input_type; normalized := input_normalized; stride := input_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11926)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d22683ec4b68988).

- [`image\gpu\glVertexAttribIFormat`](../../docs/core_catalog/bindings/image.lm2#L34018)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribIFormat(attribindex := input_attribindex; size := input_size; type := input_type; relativeoffset := input_relativeoffset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2798)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_246aeeea150ca3b7).

- [`image\gpu\glVertexAttribIFormatNV`](../../docs/core_catalog/bindings/image.lm2#L33932)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribIFormatNV(index := input_index; size := input_size; type := input_type; stride := input_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11927)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1dada8779111a6c7).

- [`image\gpu\glVertexAttribIPointer`](../../docs/core_catalog/bindings/image.lm2#L33975)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribIPointer(index := input_index; size := input_size; type := input_type; stride := input_stride; pointer := input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1517)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14a6f5ffded8e482).

- [`image\gpu\glVertexAttribIPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L33984)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribIPointerEXT(index := input_index; size := input_size; type := input_type; stride := input_stride; pointer := input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7936)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ade50c9cb38b7d2b).

- [`image\gpu\glVertexAttribLFormat`](../../docs/core_catalog/bindings/image.lm2#L34026)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribLFormat(attribindex := input_attribindex; size := input_size; type := input_type; relativeoffset := input_relativeoffset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2799)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe6bbfbf939dd858).

- [`image\gpu\glVertexAttribLFormatNV`](../../docs/core_catalog/bindings/image.lm2#L33940)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribLFormatNV(index := input_index; size := input_size; type := input_type; stride := input_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11873)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a9c11aa02738398c).

- [`image\gpu\glVertexAttribLPointer`](../../docs/core_catalog/bindings/image.lm2#L33993)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribLPointer(index := input_index; size := input_size; type := input_type; stride := input_stride; pointer := input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2306)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9cb69c436e37abce).

- [`image\gpu\glVertexAttribLPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L34002)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribLPointerEXT(index := input_index; size := input_size; type := input_type; stride := input_stride; pointer := input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9125)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_17101ae1c9ee18b5).

- [`image\gpu\glVertexAttribPointer`](../../docs/core_catalog/bindings/image.lm2#L33815)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribPointer(index := input_index; size := input_size; type := input_type; normalized := input_normalized; stride := input_stride; pointer := input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1132)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3d0ff18d9d5a082).

- [`image\gpu\glVertexAttribPointerARB`](../../docs/core_catalog/bindings/image.lm2#L33825)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribPointerARB(index := input_index; size := input_size; type := input_type; normalized := input_normalized; stride := input_stride; pointer := input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5152)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8879ad53e50e0466).

- [`image\gpu\glVertexAttribPointerNV`](../../docs/core_catalog/bindings/image.lm2#L33958)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribPointerNV(index := input_index; fsize := input_fsize; type := input_type; stride := input_stride; pointer := input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12106)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e4a9c12ed8bbbd63).

- [`image\gpu\glVertexBindingDivisor`](../../docs/core_catalog/bindings/image.lm2#L6460)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexBindingDivisor(bindingindex := input_bindingindex; divisor := input_divisor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2801)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a2d78dc61be9d89).

- [`image\gpu\glVertexFormatNV`](../../docs/core_catalog/bindings/image.lm2#L24819)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexFormatNV(size := input_size; type := input_type; stride := input_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11918)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f35f433a5268a6e).

- [`image\gpu\glVertexPointer`](../../docs/core_catalog/bindings/image.lm2#L24888)

  Vertex Arrays (1.1)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexPointer(size := input_size; type := input_type; stride := input_stride; ptr := input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1159) · [SDL_opengl.h:1163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1163)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e23dd661311a57a).

- [`image\gpu\glVertexPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L24855)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexPointerEXT(size := input_size; type := input_type; stride := input_stride; count := input_count; pointer := input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9084)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae261bb4c9871f89).

- [`image\gpu\glVertexPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L24784)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexPointerListIBM(size := input_size; type := input_type; stride := input_stride; pointer := input_pointer; ptrstride := input_ptrstride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9527)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b843ea00614b82b9).

- [`image\gpu\glVertexPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L24964)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexPointervINTEL(size := input_size; type := input_type; pointer := input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9606)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21bca1c4c66c280f).

- [`image\gpu\glVertexWeightPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L24928)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexWeightPointerEXT(size := input_size; type := input_type; stride := input_stride; pointer := input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9351)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_009e5757e341a17d).

- [`image\gpu\glWeightPointerARB`](../../docs/core_catalog/bindings/image.lm2#L24936)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glWeightPointerARB(size := input_size; type := input_type; stride := input_stride; pointer := input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4988)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8846260750c73c39).

<a id="family-vertices-integer"></a>
### Integer attributes

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `index` | Vertex-attribute index. |
| `x`, `y`, `z`, `w`, `v` | Attribute value as separate components or an array. The method name determines component type and count. |

- [`image\gpu\glVertexAttribI1i`](../../docs/core_catalog/bindings/image.lm2#L33473)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI1i(index := input_index; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1520)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c55ba6ea99ae6de).

- [`image\gpu\glVertexAttribI1iEXT`](../../docs/core_catalog/bindings/image.lm2#L33479)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI1iEXT(index := input_index; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7916)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8bbfd7c6587ecda3).

- [`image\gpu\glVertexAttribI1iv`](../../docs/core_catalog/bindings/image.lm2#L40569)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI1iv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1528)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7941406d04908924).

- [`image\gpu\glVertexAttribI1ivEXT`](../../docs/core_catalog/bindings/image.lm2#L40575)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI1ivEXT(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7924)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8801c9ae1243764c).

- [`image\gpu\glVertexAttribI1ui`](../../docs/core_catalog/bindings/image.lm2#L6822)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI1ui(index := input_index; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1524)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d11419e9ef3262be).

- [`image\gpu\glVertexAttribI1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L6828)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI1uiEXT(index := input_index; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7920)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c7da73c830c40099).

- [`image\gpu\glVertexAttribI1uiv`](../../docs/core_catalog/bindings/image.lm2#L40903)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI1uiv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1532)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3a53ac4031da20a).

- [`image\gpu\glVertexAttribI1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L40909)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI1uivEXT(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7928)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c58abea36d31c0d).

- [`image\gpu\glVertexAttribI2i`](../../docs/core_catalog/bindings/image.lm2#L34174)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI2i(index := input_index; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1521)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c6b1709259cf545).

- [`image\gpu\glVertexAttribI2iEXT`](../../docs/core_catalog/bindings/image.lm2#L34181)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI2iEXT(index := input_index; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7917)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39502429856c7133).

- [`image\gpu\glVertexAttribI2iv`](../../docs/core_catalog/bindings/image.lm2#L40581)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI2iv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1529)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4d6489c38529a4a0).

- [`image\gpu\glVertexAttribI2ivEXT`](../../docs/core_catalog/bindings/image.lm2#L40587)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI2ivEXT(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7925)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_925d432211a31724).

- [`image\gpu\glVertexAttribI2ui`](../../docs/core_catalog/bindings/image.lm2#L6841)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI2ui(index := input_index; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1525)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_173d7a21ccaa3c02).

- [`image\gpu\glVertexAttribI2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L6848)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI2uiEXT(index := input_index; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7921)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b2059909d8343558).

- [`image\gpu\glVertexAttribI2uiv`](../../docs/core_catalog/bindings/image.lm2#L40915)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI2uiv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1533)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a394f89d73ae33c).

- [`image\gpu\glVertexAttribI2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L40921)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI2uivEXT(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7929)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_298752ca2c4af0c6).

- [`image\gpu\glVertexAttribI3i`](../../docs/core_catalog/bindings/image.lm2#L34353)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI3i(index := input_index; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1522)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea613c63e26fbf79).

- [`image\gpu\glVertexAttribI3iEXT`](../../docs/core_catalog/bindings/image.lm2#L34361)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI3iEXT(index := input_index; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7918)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_38d83cd4e906df20).

- [`image\gpu\glVertexAttribI3iv`](../../docs/core_catalog/bindings/image.lm2#L40593)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI3iv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1530)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_07cb6542af81975a).

- [`image\gpu\glVertexAttribI3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L40599)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI3ivEXT(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7926)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c263a6273b6e4e94).

- [`image\gpu\glVertexAttribI3ui`](../../docs/core_catalog/bindings/image.lm2#L6863)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI3ui(index := input_index; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1526)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73b435d3659cac45).

- [`image\gpu\glVertexAttribI3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L6871)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI3uiEXT(index := input_index; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7922)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39678c4691acdbe4).

- [`image\gpu\glVertexAttribI3uiv`](../../docs/core_catalog/bindings/image.lm2#L40927)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI3uiv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1534)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e78b86236cfbd0d8).

- [`image\gpu\glVertexAttribI3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L40933)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI3uivEXT(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7930)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f4dbef9f756759c).

- [`image\gpu\glVertexAttribI4bv`](../../docs/core_catalog/bindings/image.lm2#L40088)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI4bv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1536)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ef621777c1b2fb8).

- [`image\gpu\glVertexAttribI4bvEXT`](../../docs/core_catalog/bindings/image.lm2#L40094)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI4bvEXT(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7932)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c9d087cce1cbbc3).

- [`image\gpu\glVertexAttribI4i`](../../docs/core_catalog/bindings/image.lm2#L34402)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI4i(index := input_index; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1523)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0546f66027e328e9).

- [`image\gpu\glVertexAttribI4iEXT`](../../docs/core_catalog/bindings/image.lm2#L34411)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI4iEXT(index := input_index; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7919)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54e9559b4f2303fc).

- [`image\gpu\glVertexAttribI4iv`](../../docs/core_catalog/bindings/image.lm2#L40605)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI4iv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1531)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21bc8e2f0c4af33d).

- [`image\gpu\glVertexAttribI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L40611)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI4ivEXT(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7927)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a48761fe7e63adfd).

- [`image\gpu\glVertexAttribI4sv`](../../docs/core_catalog/bindings/image.lm2#L40755)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI4sv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1537)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a730bcb5d6a13b09).

- [`image\gpu\glVertexAttribI4svEXT`](../../docs/core_catalog/bindings/image.lm2#L40761)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI4svEXT(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7933)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3ba6bdf294cc838).

- [`image\gpu\glVertexAttribI4ubv`](../../docs/core_catalog/bindings/image.lm2#L40814)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI4ubv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1538)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca4e131edb1bd2ad).

- [`image\gpu\glVertexAttribI4ubvEXT`](../../docs/core_catalog/bindings/image.lm2#L40820)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI4ubvEXT(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7934)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b472479e9cf9db31).

- [`image\gpu\glVertexAttribI4ui`](../../docs/core_catalog/bindings/image.lm2#L6888)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI4ui(index := input_index; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1527)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c71051eed254d88).

- [`image\gpu\glVertexAttribI4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L6897)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI4uiEXT(index := input_index; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7923)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88263f072886d4ab).

- [`image\gpu\glVertexAttribI4uiv`](../../docs/core_catalog/bindings/image.lm2#L40939)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI4uiv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1535)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b1674f6facc741d6).

- [`image\gpu\glVertexAttribI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L40945)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI4uivEXT(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7931)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b36d5843359bea59).

- [`image\gpu\glVertexAttribI4usv`](../../docs/core_catalog/bindings/image.lm2#L40992)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI4usv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1539)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_839c62c6e285e715).

- [`image\gpu\glVertexAttribI4usvEXT`](../../docs/core_catalog/bindings/image.lm2#L40998)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribI4usvEXT(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7935)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f3987d8cae3ab3e).

<a id="family-vertices-long"></a>
### 64-bit attributes

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `index` | Vertex-attribute index. |
| `x`, `y`, `z`, `w`, `v` | Attribute value as separate components or an array. The method name determines component type and count. |

- [`image\gpu\glVertexAttribL1d`](../../docs/core_catalog/bindings/image.lm2#L28464)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL1d(index := input_index; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2298)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_232a1894817cebb2).

- [`image\gpu\glVertexAttribL1dEXT`](../../docs/core_catalog/bindings/image.lm2#L28470)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL1dEXT(index := input_index; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9117)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23cb32a76993e7d1).

- [`image\gpu\glVertexAttribL1dv`](../../docs/core_catalog/bindings/image.lm2#L40291)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL1dv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2302)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3757ff78046370a).

- [`image\gpu\glVertexAttribL1dvEXT`](../../docs/core_catalog/bindings/image.lm2#L40297)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL1dvEXT(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9121)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e416fecc729f40a6).

- [`image\gpu\glVertexAttribL1i64NV`](../../docs/core_catalog/bindings/image.lm2#L33530)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL1i64NV(index := input_index; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11855)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee9e7d710883fd86).

- [`image\gpu\glVertexAttribL1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L40498)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL1i64vNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11859)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc25fb8b213fd0c0).

- [`image\gpu\glVertexAttribL1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38187)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL1ui64ARB(index := input_index; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3243)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a0a4560fbd2ad3b8).

- [`image\gpu\glVertexAttribL1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38193)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL1ui64NV(index := input_index; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11863)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de1093b0160900cc).

- [`image\gpu\glVertexAttribL1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L40832)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL1ui64vARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3244)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ddd691585350686f).

- [`image\gpu\glVertexAttribL1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40838)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL1ui64vNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11867)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_246ade00a3933502).

- [`image\gpu\glVertexAttribL2d`](../../docs/core_catalog/bindings/image.lm2#L28525)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL2d(index := input_index; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2299)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_782c3eee75d8ef12).

- [`image\gpu\glVertexAttribL2dEXT`](../../docs/core_catalog/bindings/image.lm2#L28532)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL2dEXT(index := input_index; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9118)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2488b879ccc066b8).

- [`image\gpu\glVertexAttribL2dv`](../../docs/core_catalog/bindings/image.lm2#L40303)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL2dv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2303)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eaf3e6a2880bafa8).

- [`image\gpu\glVertexAttribL2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L40309)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL2dvEXT(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9122)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91cd5d32ec2491b2).

- [`image\gpu\glVertexAttribL2i64NV`](../../docs/core_catalog/bindings/image.lm2#L33544)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL2i64NV(index := input_index; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11856)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_29fc54fc83c64fb4).

- [`image\gpu\glVertexAttribL2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L40504)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL2i64vNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11860)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57b9247c39b21ea4).

- [`image\gpu\glVertexAttribL2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38207)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL2ui64NV(index := input_index; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11864)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ade851dbda9e3c0c).

- [`image\gpu\glVertexAttribL2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40844)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL2ui64vNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11868)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35abe6561be7b67d).

- [`image\gpu\glVertexAttribL3d`](../../docs/core_catalog/bindings/image.lm2#L28572)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL3d(index := input_index; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2300)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2bbcb585d5fedac0).

- [`image\gpu\glVertexAttribL3dEXT`](../../docs/core_catalog/bindings/image.lm2#L28580)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL3dEXT(index := input_index; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9119)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5881637b3ca2b41e).

- [`image\gpu\glVertexAttribL3dv`](../../docs/core_catalog/bindings/image.lm2#L40315)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL3dv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2304)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc1c7e77ba93e99e).

- [`image\gpu\glVertexAttribL3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L40321)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL3dvEXT(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9123)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e2a89079961d20a0).

- [`image\gpu\glVertexAttribL3i64NV`](../../docs/core_catalog/bindings/image.lm2#L33560)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL3i64NV(index := input_index; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11857)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7cdb7d1e0c76b5b1).

- [`image\gpu\glVertexAttribL3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L40510)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL3i64vNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11861)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84d3c0cc4188b941).

- [`image\gpu\glVertexAttribL3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38223)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL3ui64NV(index := input_index; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11865)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5be7653ded61e6e3).

- [`image\gpu\glVertexAttribL3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40850)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL3ui64vNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11869)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5618e928c7563b0d).

- [`image\gpu\glVertexAttribL4d`](../../docs/core_catalog/bindings/image.lm2#L28625)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL4d(index := input_index; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2301)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b977f2da61fe0876).

- [`image\gpu\glVertexAttribL4dEXT`](../../docs/core_catalog/bindings/image.lm2#L28634)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL4dEXT(index := input_index; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9120)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5464cba7c82d70bf).

- [`image\gpu\glVertexAttribL4dv`](../../docs/core_catalog/bindings/image.lm2#L40327)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL4dv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2305)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e10d3e3ab93532fd).

- [`image\gpu\glVertexAttribL4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L40333)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL4dvEXT(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9124)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c28c0a4ffc2dd8f).

- [`image\gpu\glVertexAttribL4i64NV`](../../docs/core_catalog/bindings/image.lm2#L33578)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL4i64NV(index := input_index; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11858)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67509ded5202f311).

- [`image\gpu\glVertexAttribL4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L40516)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL4i64vNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11862)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7179b8016eaabd19).

- [`image\gpu\glVertexAttribL4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38241)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL4ui64NV(index := input_index; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11866)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8387e0e0b1de67fd).

- [`image\gpu\glVertexAttribL4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40856)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribL4ui64vNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11870)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_70ae2b6151d86cc1).

<a id="family-vertices-attributes"></a>
### Vertex attribute values

**Arguments**

Packed `*P*ui` forms pass one `uint`; `*P*uiv` passes its address. `type` selects packing.

| Parameters | Meaning and use |
| --- | --- |
| `index` | Vertex-attribute index. |
| `x`, `y`, `z`, `w`, `v`, `value` | Attribute components or component array; the method name specifies the component count. |
| `n`, `count`, `type`, `normalized` | Consecutive attribute count, component type and normalization on conversion. |
| `pname`, `param` | Attribute-property selector and output value. |

- [`image\gpu\glVertexAttrib1dv`](../../docs/core_catalog/bindings/image.lm2#L40219)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib1dv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1097)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5477b4cf24af6fc9).

- [`image\gpu\glVertexAttrib1dvARB`](../../docs/core_catalog/bindings/image.lm2#L40225)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib1dvARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5117)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_704add86c3e50045).

- [`image\gpu\glVertexAttrib1dvNV`](../../docs/core_catalog/bindings/image.lm2#L40231)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib1dvNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12108)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c80e2d0c6c8454dd).

- [`image\gpu\glVertexAttrib1f`](../../docs/core_catalog/bindings/image.lm2#L33036)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib1f(index := input_index; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1098)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d0de39964b49654).

- [`image\gpu\glVertexAttrib1fARB`](../../docs/core_catalog/bindings/image.lm2#L33042)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib1fARB(index := input_index; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5118)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90357a2778ec518b).

- [`image\gpu\glVertexAttrib1fNV`](../../docs/core_catalog/bindings/image.lm2#L33048)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib1fNV(index := input_index; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12109)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_427b43ead9b9f5c5).

- [`image\gpu\glVertexAttrib1fv`](../../docs/core_catalog/bindings/image.lm2#L40367)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib1fv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_926a6de93c90f840).

- [`image\gpu\glVertexAttrib1fvARB`](../../docs/core_catalog/bindings/image.lm2#L40373)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib1fvARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5119)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d1ea382275536d5).

- [`image\gpu\glVertexAttrib1fvNV`](../../docs/core_catalog/bindings/image.lm2#L40379)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib1fvNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12110)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_64e6465b0630c7ab).

- [`image\gpu\glVertexAttrib1hNV`](../../docs/core_catalog/bindings/image.lm2#L33413)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib1hNV(index := input_index; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10619)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41eae48710754c90).

- [`image\gpu\glVertexAttrib1hvNV`](../../docs/core_catalog/bindings/image.lm2#L40468)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib1hvNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10620)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_83c5a6f80f5b973a).

- [`image\gpu\glVertexAttrib1s`](../../docs/core_catalog/bindings/image.lm2#L36597)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib1s(index := input_index; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1100)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_59d22a6cf910fe04).

- [`image\gpu\glVertexAttrib1sARB`](../../docs/core_catalog/bindings/image.lm2#L36603)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib1sARB(index := input_index; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5120)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_159ad496182cfda0).

- [`image\gpu\glVertexAttrib1sNV`](../../docs/core_catalog/bindings/image.lm2#L36609)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib1sNV(index := input_index; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12111)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1443ce4f73018014).

- [`image\gpu\glVertexAttrib1sv`](../../docs/core_catalog/bindings/image.lm2#L40671)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib1sv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1101)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b13dd88198b433c).

- [`image\gpu\glVertexAttrib1svARB`](../../docs/core_catalog/bindings/image.lm2#L40677)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib1svARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5121)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c146329545204837).

- [`image\gpu\glVertexAttrib1svNV`](../../docs/core_catalog/bindings/image.lm2#L40683)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib1svNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12112)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be3ea0e1e69167ef).

- [`image\gpu\glVertexAttrib2d`](../../docs/core_catalog/bindings/image.lm2#L28504)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib2d(index := input_index; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1102)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7e68e54b20cf390).

- [`image\gpu\glVertexAttrib2dARB`](../../docs/core_catalog/bindings/image.lm2#L28511)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib2dARB(index := input_index; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5122)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9f51abcacfe6a85).

- [`image\gpu\glVertexAttrib2dNV`](../../docs/core_catalog/bindings/image.lm2#L28518)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib2dNV(index := input_index; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12113)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad7a7d6606489cbd).

- [`image\gpu\glVertexAttrib2dv`](../../docs/core_catalog/bindings/image.lm2#L40237)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib2dv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1103)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_158e00c8dfa717b8).

- [`image\gpu\glVertexAttrib2dvARB`](../../docs/core_catalog/bindings/image.lm2#L40243)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib2dvARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5123)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a15390ef49d47ea).

- [`image\gpu\glVertexAttrib2dvNV`](../../docs/core_catalog/bindings/image.lm2#L40249)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib2dvNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12114)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a37b0b12327a139).

- [`image\gpu\glVertexAttrib2f`](../../docs/core_catalog/bindings/image.lm2#L33082)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib2f(index := input_index; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1104)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_15101edabfa7d4c9).

- [`image\gpu\glVertexAttrib2fARB`](../../docs/core_catalog/bindings/image.lm2#L33089)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib2fARB(index := input_index; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5124)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_46a9c2de37f8576a).

- [`image\gpu\glVertexAttrib2fNV`](../../docs/core_catalog/bindings/image.lm2#L33096)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib2fNV(index := input_index; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12115)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_17e2e2d966a28bcc).

- [`image\gpu\glVertexAttrib2fv`](../../docs/core_catalog/bindings/image.lm2#L40385)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib2fv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1105)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61142d9779d19455).

- [`image\gpu\glVertexAttrib2fvARB`](../../docs/core_catalog/bindings/image.lm2#L40391)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib2fvARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5125)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73f5b6c514808802).

- [`image\gpu\glVertexAttrib2fvNV`](../../docs/core_catalog/bindings/image.lm2#L40397)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib2fvNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12116)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a09f8a199cc204a2).

- [`image\gpu\glVertexAttrib2hNV`](../../docs/core_catalog/bindings/image.lm2#L33427)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib2hNV(index := input_index; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10621)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6f759c749219cb3).

- [`image\gpu\glVertexAttrib2hvNV`](../../docs/core_catalog/bindings/image.lm2#L40474)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib2hvNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10622)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e2a9e0d8ec112c6).

- [`image\gpu\glVertexAttrib2s`](../../docs/core_catalog/bindings/image.lm2#L36623)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib2s(index := input_index; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1106)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_85ca2e8297066435).

- [`image\gpu\glVertexAttrib2sARB`](../../docs/core_catalog/bindings/image.lm2#L36630)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib2sARB(index := input_index; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5126)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_befa36e165c4ff38).

- [`image\gpu\glVertexAttrib2sNV`](../../docs/core_catalog/bindings/image.lm2#L36637)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib2sNV(index := input_index; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12117)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c5fa7dd5b112db0).

- [`image\gpu\glVertexAttrib2sv`](../../docs/core_catalog/bindings/image.lm2#L40689)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib2sv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1107)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3397896a06b2347).

- [`image\gpu\glVertexAttrib2svARB`](../../docs/core_catalog/bindings/image.lm2#L40695)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib2svARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5127)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_362c5c6dda795ddc).

- [`image\gpu\glVertexAttrib2svNV`](../../docs/core_catalog/bindings/image.lm2#L40701)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib2svNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12118)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_af02d2018f3b05fb).

- [`image\gpu\glVertexAttrib3d`](../../docs/core_catalog/bindings/image.lm2#L28548)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib3d(index := input_index; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1108)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_50f2b04e9df2b31c).

- [`image\gpu\glVertexAttrib3dARB`](../../docs/core_catalog/bindings/image.lm2#L28556)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib3dARB(index := input_index; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5128)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f46faf47d851a789).

- [`image\gpu\glVertexAttrib3dNV`](../../docs/core_catalog/bindings/image.lm2#L28564)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib3dNV(index := input_index; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12119)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2ffb5053c441868c).

- [`image\gpu\glVertexAttrib3dv`](../../docs/core_catalog/bindings/image.lm2#L40255)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib3dv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1109)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5abd9223fe7d532).

- [`image\gpu\glVertexAttrib3dvARB`](../../docs/core_catalog/bindings/image.lm2#L40261)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib3dvARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5129)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f4f374f5063c7a69).

- [`image\gpu\glVertexAttrib3dvNV`](../../docs/core_catalog/bindings/image.lm2#L40267)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib3dvNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12120)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23b61c8c1353efef).

- [`image\gpu\glVertexAttrib3f`](../../docs/core_catalog/bindings/image.lm2#L33138)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib3f(index := input_index; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1110)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b6e1fb0b04fad7f).

- [`image\gpu\glVertexAttrib3fARB`](../../docs/core_catalog/bindings/image.lm2#L33146)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib3fARB(index := input_index; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5130)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9aca4fae644547ba).

- [`image\gpu\glVertexAttrib3fNV`](../../docs/core_catalog/bindings/image.lm2#L33154)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib3fNV(index := input_index; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12121)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c82463c319f010d7).

- [`image\gpu\glVertexAttrib3fv`](../../docs/core_catalog/bindings/image.lm2#L40403)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib3fv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1111)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bfd41f557838f508).

- [`image\gpu\glVertexAttrib3fvARB`](../../docs/core_catalog/bindings/image.lm2#L40409)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib3fvARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5131)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3107145341962eb).

- [`image\gpu\glVertexAttrib3fvNV`](../../docs/core_catalog/bindings/image.lm2#L40415)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib3fvNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12122)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_812b6402fdde35bd).

- [`image\gpu\glVertexAttrib3hNV`](../../docs/core_catalog/bindings/image.lm2#L33443)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib3hNV(index := input_index; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10623)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b3dce87fa63c09d).

- [`image\gpu\glVertexAttrib3hvNV`](../../docs/core_catalog/bindings/image.lm2#L40480)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib3hvNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10624)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_acbe608233bcbdf1).

- [`image\gpu\glVertexAttrib3s`](../../docs/core_catalog/bindings/image.lm2#L36653)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib3s(index := input_index; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1112)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_31ea120868489cee).

- [`image\gpu\glVertexAttrib3sARB`](../../docs/core_catalog/bindings/image.lm2#L36661)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib3sARB(index := input_index; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5132)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4557770154c447cb).

- [`image\gpu\glVertexAttrib3sNV`](../../docs/core_catalog/bindings/image.lm2#L36669)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib3sNV(index := input_index; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12123)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6dc327f2a43dcecb).

- [`image\gpu\glVertexAttrib3sv`](../../docs/core_catalog/bindings/image.lm2#L40707)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib3sv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1113)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad81a02015b90dc1).

- [`image\gpu\glVertexAttrib3svARB`](../../docs/core_catalog/bindings/image.lm2#L40713)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib3svARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5133)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e3b23962d601884).

- [`image\gpu\glVertexAttrib3svNV`](../../docs/core_catalog/bindings/image.lm2#L40719)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib3svNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12124)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e2db94fa6962946a).

- [`image\gpu\glVertexAttrib4Nbv`](../../docs/core_catalog/bindings/image.lm2#L40064)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4Nbv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1114)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2529d1ab77e7bfa4).

- [`image\gpu\glVertexAttrib4NbvARB`](../../docs/core_catalog/bindings/image.lm2#L40070)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4NbvARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5134)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c669e0636ef602e).

- [`image\gpu\glVertexAttrib4Niv`](../../docs/core_catalog/bindings/image.lm2#L40545)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4Niv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1115)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_36bbe3274c1f58a9).

- [`image\gpu\glVertexAttrib4NivARB`](../../docs/core_catalog/bindings/image.lm2#L40551)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4NivARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5135)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a079c404459062b).

- [`image\gpu\glVertexAttrib4Nsv`](../../docs/core_catalog/bindings/image.lm2#L40725)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4Nsv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1116)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0bfeabb465f41e38).

- [`image\gpu\glVertexAttrib4NsvARB`](../../docs/core_catalog/bindings/image.lm2#L40731)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4NsvARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5136)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_278e1db2030d7c5b).

- [`image\gpu\glVertexAttrib4Nub`](../../docs/core_catalog/bindings/image.lm2#L38121)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4Nub(index := input_index; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1117)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ba530e84aabed02).

- [`image\gpu\glVertexAttrib4NubARB`](../../docs/core_catalog/bindings/image.lm2#L38130)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4NubARB(index := input_index; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5137)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f92c3b3f9364dea8).

- [`image\gpu\glVertexAttrib4Nubv`](../../docs/core_catalog/bindings/image.lm2#L40784)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4Nubv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1118)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dffcdbaaf4c10780).

- [`image\gpu\glVertexAttrib4NubvARB`](../../docs/core_catalog/bindings/image.lm2#L40790)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4NubvARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5138)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d770b71fcd0bbbef).

- [`image\gpu\glVertexAttrib4Nuiv`](../../docs/core_catalog/bindings/image.lm2#L40879)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4Nuiv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1119)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41229b3d73c8cb59).

- [`image\gpu\glVertexAttrib4NuivARB`](../../docs/core_catalog/bindings/image.lm2#L40885)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4NuivARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5139)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ba0d6714ca57421).

- [`image\gpu\glVertexAttrib4Nusv`](../../docs/core_catalog/bindings/image.lm2#L40968)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4Nusv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1120)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_afc9dfa3018b4c99).

- [`image\gpu\glVertexAttrib4NusvARB`](../../docs/core_catalog/bindings/image.lm2#L40974)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4NusvARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5140)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c4b3e75d5ecee5ce).

- [`image\gpu\glVertexAttrib4bv`](../../docs/core_catalog/bindings/image.lm2#L40076)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4bv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1121)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_688609fdfef473bb).

- [`image\gpu\glVertexAttrib4bvARB`](../../docs/core_catalog/bindings/image.lm2#L40082)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4bvARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5141)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef35bc3fbf6626b8).

- [`image\gpu\glVertexAttrib4d`](../../docs/core_catalog/bindings/image.lm2#L28598)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4d(index := input_index; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1122)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_68b72e2d99ded7f0).

- [`image\gpu\glVertexAttrib4dARB`](../../docs/core_catalog/bindings/image.lm2#L28607)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4dARB(index := input_index; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5142)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43ed4acf2a82b508).

- [`image\gpu\glVertexAttrib4dNV`](../../docs/core_catalog/bindings/image.lm2#L28616)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4dNV(index := input_index; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12125)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39ed4de7eaa9bf4d).

- [`image\gpu\glVertexAttrib4dv`](../../docs/core_catalog/bindings/image.lm2#L40273)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4dv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1123)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7782754a9885e08).

- [`image\gpu\glVertexAttrib4dvARB`](../../docs/core_catalog/bindings/image.lm2#L40279)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4dvARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5143)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_02ef13f7cf5548eb).

- [`image\gpu\glVertexAttrib4dvNV`](../../docs/core_catalog/bindings/image.lm2#L40285)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4dvNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12126)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa8910fe9ed6a5d1).

- [`image\gpu\glVertexAttrib4f`](../../docs/core_catalog/bindings/image.lm2#L33230)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4f(index := input_index; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1124)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a295aa3c17ec308).

- [`image\gpu\glVertexAttrib4fARB`](../../docs/core_catalog/bindings/image.lm2#L33239)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4fARB(index := input_index; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5144)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ab1c262e2f9fc2b).

- [`image\gpu\glVertexAttrib4fNV`](../../docs/core_catalog/bindings/image.lm2#L33248)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4fNV(index := input_index; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12127)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_af21505df52b971b).

- [`image\gpu\glVertexAttrib4fv`](../../docs/core_catalog/bindings/image.lm2#L40421)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4fv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1125)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd3d51c13b805ae3).

- [`image\gpu\glVertexAttrib4fvARB`](../../docs/core_catalog/bindings/image.lm2#L40427)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4fvARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5145)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee575ee5630ba861).

- [`image\gpu\glVertexAttrib4fvNV`](../../docs/core_catalog/bindings/image.lm2#L40433)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4fvNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12128)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a5aabf93dfa4d3e1).

- [`image\gpu\glVertexAttrib4hNV`](../../docs/core_catalog/bindings/image.lm2#L33461)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4hNV(index := input_index; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10625)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c87caf30978293c9).

- [`image\gpu\glVertexAttrib4hvNV`](../../docs/core_catalog/bindings/image.lm2#L40486)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4hvNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10626)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9831957447f02d8c).

- [`image\gpu\glVertexAttrib4iv`](../../docs/core_catalog/bindings/image.lm2#L40557)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4iv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1126)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a0e8e1a9430a4a91).

- [`image\gpu\glVertexAttrib4ivARB`](../../docs/core_catalog/bindings/image.lm2#L40563)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4ivARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5146)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3e9051e366ecab6).

- [`image\gpu\glVertexAttrib4s`](../../docs/core_catalog/bindings/image.lm2#L36687)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4s(index := input_index; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1127)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b00b79d03202dad).

- [`image\gpu\glVertexAttrib4sARB`](../../docs/core_catalog/bindings/image.lm2#L36696)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4sARB(index := input_index; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5147)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9ae241a4eb47a069).

- [`image\gpu\glVertexAttrib4sNV`](../../docs/core_catalog/bindings/image.lm2#L36705)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4sNV(index := input_index; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12129)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f6170417580c042f).

- [`image\gpu\glVertexAttrib4sv`](../../docs/core_catalog/bindings/image.lm2#L40737)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4sv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1128)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48564a58df9de440).

- [`image\gpu\glVertexAttrib4svARB`](../../docs/core_catalog/bindings/image.lm2#L40743)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4svARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5148)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c59d2208182bfbb).

- [`image\gpu\glVertexAttrib4svNV`](../../docs/core_catalog/bindings/image.lm2#L40749)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4svNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12130)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d4d8e24e53124c1).

- [`image\gpu\glVertexAttrib4ubNV`](../../docs/core_catalog/bindings/image.lm2#L38139)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4ubNV(index := input_index; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12131)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32a6b3b0a3d89e03).

- [`image\gpu\glVertexAttrib4ubv`](../../docs/core_catalog/bindings/image.lm2#L40796)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4ubv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1129)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_542f2908be4ec2d1).

- [`image\gpu\glVertexAttrib4ubvARB`](../../docs/core_catalog/bindings/image.lm2#L40802)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4ubvARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5149)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7065a8c40a6b9155).

- [`image\gpu\glVertexAttrib4ubvNV`](../../docs/core_catalog/bindings/image.lm2#L40808)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4ubvNV(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12132)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_820c5cf3ff832ffd).

- [`image\gpu\glVertexAttrib4uiv`](../../docs/core_catalog/bindings/image.lm2#L40891)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4uiv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1130)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35199165a9d57630).

- [`image\gpu\glVertexAttrib4uivARB`](../../docs/core_catalog/bindings/image.lm2#L40897)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4uivARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5150)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3757b10395be7a8).

- [`image\gpu\glVertexAttrib4usv`](../../docs/core_catalog/bindings/image.lm2#L40980)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4usv(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1131)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6eac54dc3871ac68).

- [`image\gpu\glVertexAttrib4usvARB`](../../docs/core_catalog/bindings/image.lm2#L40986)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttrib4usvARB(index := input_index; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5151)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e23c5a3b5689b6f1).

- [`image\gpu\glVertexAttribP1ui`](../../docs/core_catalog/bindings/image.lm2#L28956)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribP1ui(index := input_index; type := input_type; normalized := input_normalized; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1888)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d02ca958afe445d).

- [`image\gpu\glVertexAttribP1uiv`](../../docs/core_catalog/bindings/image.lm2#L28996)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribP1uiv(index := input_index; type := input_type; normalized := input_normalized; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1889)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1724bc856b347b75).

- [`image\gpu\glVertexAttribP2ui`](../../docs/core_catalog/bindings/image.lm2#L28964)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribP2ui(index := input_index; type := input_type; normalized := input_normalized; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1890)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ae849494354f0d8).

- [`image\gpu\glVertexAttribP2uiv`](../../docs/core_catalog/bindings/image.lm2#L29004)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribP2uiv(index := input_index; type := input_type; normalized := input_normalized; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1891)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b2357ec1a3f5154).

- [`image\gpu\glVertexAttribP3ui`](../../docs/core_catalog/bindings/image.lm2#L28972)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribP3ui(index := input_index; type := input_type; normalized := input_normalized; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1892)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_46784d77f27cdeaf).

- [`image\gpu\glVertexAttribP3uiv`](../../docs/core_catalog/bindings/image.lm2#L29012)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribP3uiv(index := input_index; type := input_type; normalized := input_normalized; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1893)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88d5f4f742fb5b18).

- [`image\gpu\glVertexAttribP4ui`](../../docs/core_catalog/bindings/image.lm2#L28980)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribP4ui(index := input_index; type := input_type; normalized := input_normalized; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1894)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e88daf39c00b2519).

- [`image\gpu\glVertexAttribP4uiv`](../../docs/core_catalog/bindings/image.lm2#L29020)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribP4uiv(index := input_index; type := input_type; normalized := input_normalized; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1895)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_808470fea12c0c61).

- [`image\gpu\glVertexAttribParameteriAMD`](../../docs/core_catalog/bindings/image.lm2#L29684)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribParameteriAMD(index := input_index; pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5908)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f4b20b4a8c0c780).

- [`image\gpu\glVertexAttribs1dvNV`](../../docs/core_catalog/bindings/image.lm2#L37228)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribs1dvNV(index := input_index; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12133)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_731507ab5aec2c06).

- [`image\gpu\glVertexAttribs1fvNV`](../../docs/core_catalog/bindings/image.lm2#L37366)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribs1fvNV(index := input_index; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12134)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_189485ec894ee3f8).

- [`image\gpu\glVertexAttribs1hvNV`](../../docs/core_catalog/bindings/image.lm2#L37414)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribs1hvNV(index := input_index; n := input_n; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10627)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8dd9e0405efe654).

- [`image\gpu\glVertexAttribs1svNV`](../../docs/core_catalog/bindings/image.lm2#L37506)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribs1svNV(index := input_index; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12135)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5078cdcea7f3005a).

- [`image\gpu\glVertexAttribs2dvNV`](../../docs/core_catalog/bindings/image.lm2#L37235)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribs2dvNV(index := input_index; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12136)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8081f206e25f3c8b).

- [`image\gpu\glVertexAttribs2fvNV`](../../docs/core_catalog/bindings/image.lm2#L37373)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribs2fvNV(index := input_index; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12137)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b672b736875f6300).

- [`image\gpu\glVertexAttribs2hvNV`](../../docs/core_catalog/bindings/image.lm2#L37421)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribs2hvNV(index := input_index; n := input_n; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10628)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9dc66c8ee63d6900).

- [`image\gpu\glVertexAttribs2svNV`](../../docs/core_catalog/bindings/image.lm2#L37513)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribs2svNV(index := input_index; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12138)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c8b034e10597b94f).

- [`image\gpu\glVertexAttribs3dvNV`](../../docs/core_catalog/bindings/image.lm2#L37242)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribs3dvNV(index := input_index; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12139)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6026c2c5ea734c53).

- [`image\gpu\glVertexAttribs3fvNV`](../../docs/core_catalog/bindings/image.lm2#L37380)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribs3fvNV(index := input_index; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12140)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c47a4630410b8ad6).

- [`image\gpu\glVertexAttribs3hvNV`](../../docs/core_catalog/bindings/image.lm2#L37428)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribs3hvNV(index := input_index; n := input_n; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10629)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f18aeef3810fa8a).

- [`image\gpu\glVertexAttribs3svNV`](../../docs/core_catalog/bindings/image.lm2#L37520)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribs3svNV(index := input_index; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12141)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_05027bbf4979cc58).

- [`image\gpu\glVertexAttribs4dvNV`](../../docs/core_catalog/bindings/image.lm2#L37249)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribs4dvNV(index := input_index; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12142)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f1a26f1b67dc52e).

- [`image\gpu\glVertexAttribs4fvNV`](../../docs/core_catalog/bindings/image.lm2#L37387)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribs4fvNV(index := input_index; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12143)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_640863d373e3461e).

- [`image\gpu\glVertexAttribs4hvNV`](../../docs/core_catalog/bindings/image.lm2#L37435)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribs4hvNV(index := input_index; n := input_n; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10630)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d2a694a3695dee46).

- [`image\gpu\glVertexAttribs4svNV`](../../docs/core_catalog/bindings/image.lm2#L37527)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribs4svNV(index := input_index; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12144)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6f094f71691d360).

- [`image\gpu\glVertexAttribs4ubvNV`](../../docs/core_catalog/bindings/image.lm2#L37627)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexAttribs4ubvNV(index := input_index; count := input_count; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12145)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f9ff61bac9a835d).

<a id="family-vertices-vertex"></a>
### Vertex coordinates

**Arguments**

Packed `*P*ui` forms pass one `uint`; `*P*uiv` passes its address. `type` selects packing.

| Parameters | Meaning and use |
| --- | --- |
| `x`, `y`, `z`, `w`, `coords` | Vertex coordinates as components or an array; w is the homogeneous coordinate. |
| `stream` | Extension vertex-stream index. |
| `count`, `type`, `pname`, `param`, `value`, `weight` | Primitive mode, value count/type and vertex-blending parameters; weight is a blending weight. |

- [`image\gpu\glVertexBlendARB`](../../docs/core_catalog/bindings/image.lm2#L5487)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexBlendARB(count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4989)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa0c19e3591e8f02).

- [`image\gpu\glVertexBlendEnvfATI`](../../docs/core_catalog/bindings/image.lm2#L16519)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexBlendEnvfATI(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6763)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_34661806adb998f4).

- [`image\gpu\glVertexBlendEnviATI`](../../docs/core_catalog/bindings/image.lm2#L16987)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexBlendEnviATI(pname := input_pname; param := input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6762)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2de1400c05fa8f5d).

- [`image\gpu\glVertexP2ui`](../../docs/core_catalog/bindings/image.lm2#L21123)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexP2ui(type := input_type; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1896)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b4eddd21a2ff97b).

- [`image\gpu\glVertexP2uiv`](../../docs/core_catalog/bindings/image.lm2#L23919)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexP2uiv(type := input_type; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1897)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90216a4ee68ed7a9).

- [`image\gpu\glVertexP3ui`](../../docs/core_catalog/bindings/image.lm2#L21129)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexP3ui(type := input_type; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1898)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24c7b060562e3229).

- [`image\gpu\glVertexP3uiv`](../../docs/core_catalog/bindings/image.lm2#L23925)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexP3uiv(type := input_type; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1899)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55d949561b9aed67).

- [`image\gpu\glVertexP4ui`](../../docs/core_catalog/bindings/image.lm2#L21135)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexP4ui(type := input_type; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1900)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb47ef53ef2c8aca).

- [`image\gpu\glVertexP4uiv`](../../docs/core_catalog/bindings/image.lm2#L23931)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexP4uiv(type := input_type; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1901)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_757b6baa13366a88).

- [`image\gpu\glVertexStream1dATI`](../../docs/core_catalog/bindings/image.lm2#L11581)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream1dATI(stream := input_stream; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6725)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_147379ed564b9e2a).

- [`image\gpu\glVertexStream1dvATI`](../../docs/core_catalog/bindings/image.lm2#L23041)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream1dvATI(stream := input_stream; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6726)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33a330b7fc8baa10).

- [`image\gpu\glVertexStream1fATI`](../../docs/core_catalog/bindings/image.lm2#L16571)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream1fATI(stream := input_stream; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6723)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e2a14f757f633ce).

- [`image\gpu\glVertexStream1fvATI`](../../docs/core_catalog/bindings/image.lm2#L23372)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream1fvATI(stream := input_stream; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6724)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e6b633b01f47565).

- [`image\gpu\glVertexStream1iATI`](../../docs/core_catalog/bindings/image.lm2#L17072)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream1iATI(stream := input_stream; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6721)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cac00abe8f15849e).

- [`image\gpu\glVertexStream1ivATI`](../../docs/core_catalog/bindings/image.lm2#L23560)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream1ivATI(stream := input_stream; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6722)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee8a051c7bddf0bc).

- [`image\gpu\glVertexStream1sATI`](../../docs/core_catalog/bindings/image.lm2#L19138)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream1sATI(stream := input_stream; x := input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6719)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_caaefbb2fe393bc0).

- [`image\gpu\glVertexStream1svATI`](../../docs/core_catalog/bindings/image.lm2#L23688)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream1svATI(stream := input_stream; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6720)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d368c64f8b7494f).

- [`image\gpu\glVertexStream2dATI`](../../docs/core_catalog/bindings/image.lm2#L11612)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream2dATI(stream := input_stream; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6733)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0f99e3718a1e8431).

- [`image\gpu\glVertexStream2dvATI`](../../docs/core_catalog/bindings/image.lm2#L23047)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream2dvATI(stream := input_stream; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6734)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ae559a4200e9355).

- [`image\gpu\glVertexStream2fATI`](../../docs/core_catalog/bindings/image.lm2#L16602)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream2fATI(stream := input_stream; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6731)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8cb17afa71ca1615).

- [`image\gpu\glVertexStream2fvATI`](../../docs/core_catalog/bindings/image.lm2#L23378)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream2fvATI(stream := input_stream; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6732)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d9ae84d12280ab14).

- [`image\gpu\glVertexStream2iATI`](../../docs/core_catalog/bindings/image.lm2#L17641)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream2iATI(stream := input_stream; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6729)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ca21d2edac77673).

- [`image\gpu\glVertexStream2ivATI`](../../docs/core_catalog/bindings/image.lm2#L23566)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream2ivATI(stream := input_stream; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6730)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd2bff65b2b0850f).

- [`image\gpu\glVertexStream2sATI`](../../docs/core_catalog/bindings/image.lm2#L19169)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream2sATI(stream := input_stream; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6727)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3798cbe151621a76).

- [`image\gpu\glVertexStream2svATI`](../../docs/core_catalog/bindings/image.lm2#L23694)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream2svATI(stream := input_stream; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6728)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b489a149ba1c4791).

- [`image\gpu\glVertexStream3dATI`](../../docs/core_catalog/bindings/image.lm2#L11686)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream3dATI(stream := input_stream; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6741)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4a627b7e36bba0fa).

- [`image\gpu\glVertexStream3dvATI`](../../docs/core_catalog/bindings/image.lm2#L23053)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream3dvATI(stream := input_stream; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6742)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_96b3a13459312cc9).

- [`image\gpu\glVertexStream3fATI`](../../docs/core_catalog/bindings/image.lm2#L16676)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream3fATI(stream := input_stream; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6739)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b36f04cdccff4cd9).

- [`image\gpu\glVertexStream3fvATI`](../../docs/core_catalog/bindings/image.lm2#L23384)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream3fvATI(stream := input_stream; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6740)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e08af9983575b798).

- [`image\gpu\glVertexStream3iATI`](../../docs/core_catalog/bindings/image.lm2#L17692)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream3iATI(stream := input_stream; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6737)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df173f396283bdf4).

- [`image\gpu\glVertexStream3ivATI`](../../docs/core_catalog/bindings/image.lm2#L23572)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream3ivATI(stream := input_stream; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6738)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cedfabbe04915480).

- [`image\gpu\glVertexStream3sATI`](../../docs/core_catalog/bindings/image.lm2#L19220)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream3sATI(stream := input_stream; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6735)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c6877ee6f9f6b7e7).

- [`image\gpu\glVertexStream3svATI`](../../docs/core_catalog/bindings/image.lm2#L23700)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream3svATI(stream := input_stream; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6736)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_13874c8a46378746).

- [`image\gpu\glVertexStream4dATI`](../../docs/core_catalog/bindings/image.lm2#L11744)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream4dATI(stream := input_stream; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6749)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e4d550562ab4cdf7).

- [`image\gpu\glVertexStream4dvATI`](../../docs/core_catalog/bindings/image.lm2#L23059)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream4dvATI(stream := input_stream; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6750)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21cfd27b4fa264d7).

- [`image\gpu\glVertexStream4fATI`](../../docs/core_catalog/bindings/image.lm2#L16734)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream4fATI(stream := input_stream; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6747)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3935f039a2748d29).

- [`image\gpu\glVertexStream4fvATI`](../../docs/core_catalog/bindings/image.lm2#L23390)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream4fvATI(stream := input_stream; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6748)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43e76d193b13b55d).

- [`image\gpu\glVertexStream4iATI`](../../docs/core_catalog/bindings/image.lm2#L17750)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream4iATI(stream := input_stream; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6745)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c31aae4eba97cf8).

- [`image\gpu\glVertexStream4ivATI`](../../docs/core_catalog/bindings/image.lm2#L23578)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream4ivATI(stream := input_stream; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6746)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4992637ed9259b77).

- [`image\gpu\glVertexStream4sATI`](../../docs/core_catalog/bindings/image.lm2#L19261)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream4sATI(stream := input_stream; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6743)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7cc63dfd99e3f7a5).

- [`image\gpu\glVertexStream4svATI`](../../docs/core_catalog/bindings/image.lm2#L23706)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexStream4svATI(stream := input_stream; coords := input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6744)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5832738092d79560).

- [`image\gpu\glVertexWeightfEXT`](../../docs/core_catalog/bindings/image.lm2#L5066)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexWeightfEXT(weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9349)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_62adaad5a4a17d18).

- [`image\gpu\glVertexWeightfvEXT`](../../docs/core_catalog/bindings/image.lm2#L8760)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexWeightfvEXT(weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9350)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2da92da8ed474c25).

- [`image\gpu\glVertexWeighthNV`](../../docs/core_catalog/bindings/image.lm2#L5356)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexWeighthNV(weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10617)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f384793963be938).

- [`image\gpu\glVertexWeighthvNV`](../../docs/core_catalog/bindings/image.lm2#L8838)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glVertexWeighthvNV(weight := input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10618)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4660e0b902d1fa63).

<a id="family-vertices-weights"></a>
### Weights

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `weights`, `size` | Blending-weight array and element count. |

- [`image\gpu\glWeightbvARB`](../../docs/core_catalog/bindings/image.lm2#L26408)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glWeightbvARB(size := input_size; weights := input_weights)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4980)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a06cc3a4884f19b2).

- [`image\gpu\glWeightdvARB`](../../docs/core_catalog/bindings/image.lm2#L26488)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glWeightdvARB(size := input_size; weights := input_weights)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4984)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6ab724c0ec9c7fa).

- [`image\gpu\glWeightfvARB`](../../docs/core_catalog/bindings/image.lm2#L26514)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glWeightfvARB(size := input_size; weights := input_weights)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4983)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c4cfbe2a8548b77).

- [`image\gpu\glWeightivARB`](../../docs/core_catalog/bindings/image.lm2#L26526)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glWeightivARB(size := input_size; weights := input_weights)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4982)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1df52a9252740aad).

- [`image\gpu\glWeightsvARB`](../../docs/core_catalog/bindings/image.lm2#L26538)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glWeightsvARB(size := input_size; weights := input_weights)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4981)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ced34690980e8a8).

- [`image\gpu\glWeightubvARB`](../../docs/core_catalog/bindings/image.lm2#L26561)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glWeightubvARB(size := input_size; weights := input_weights)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4985)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ac4e2f719fcc10dd).

- [`image\gpu\glWeightuivARB`](../../docs/core_catalog/bindings/image.lm2#L26584)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glWeightuivARB(size := input_size; weights := input_weights)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4987)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_310273224d865d99).

- [`image\gpu\glWeightusvARB`](../../docs/core_catalog/bindings/image.lm2#L26607)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glWeightusvARB(size := input_size; weights := input_weights)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4986)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f23ac9ae27c0dd6).

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
