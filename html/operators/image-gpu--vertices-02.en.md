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

  **Call shape [`glVertexAttribArrayObjectATI`](../../docs/core_catalog/bindings/image.lm2#L33795):**

  ```lm2
  image\gpu\sdl\glVertexAttribArrayObjectATI(input_index input_size input_type input_normalized input_stride input_buffer input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6655) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3947323d77b8e082).

- [`image\gpu\glVertexAttribBinding`](../../docs/core_catalog/bindings/image.lm2#L6440)

  **Call shape [`glVertexAttribBinding`](../../docs/core_catalog/bindings/image.lm2#L6440):**

  ```lm2
  image\gpu\sdl\glVertexAttribBinding(input_attribindex input_bindingindex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2800) · [glVertexAttribBinding.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribBinding.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56dbded1bf5d4c6b).

- [`image\gpu\glVertexAttribDivisor`](../../docs/core_catalog/bindings/image.lm2#L6748)

  **Call shape [`glVertexAttribDivisor`](../../docs/core_catalog/bindings/image.lm2#L6748):**

  ```lm2
  image\gpu\sdl\glVertexAttribDivisor(input_index input_divisor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1887) · [glVertexAttribDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribDivisor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2ffc7a91b6f99a1e).

- [`image\gpu\glVertexAttribDivisorANGLE`](../../docs/core_catalog/bindings/image.lm2#L6765)

  **Call shape [`glVertexAttribDivisorANGLE`](../../docs/core_catalog/bindings/image.lm2#L6765):**

  ```lm2
  image\gpu\sdl\glVertexAttribDivisorANGLE(input_index input_divisor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L897) · [glVertexAttribDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribDivisor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eaba5295f3d15f03).

- [`image\gpu\glVertexAttribDivisorARB`](../../docs/core_catalog/bindings/image.lm2#L6754)

  **Call shape [`glVertexAttribDivisorARB`](../../docs/core_catalog/bindings/image.lm2#L6754):**

  ```lm2
  image\gpu\sdl\glVertexAttribDivisorARB(input_index input_divisor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3918) · [glVertexAttribDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribDivisor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8da64876872b0866).

- [`image\gpu\glVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L6771)

  **Call shape [`glVertexAttribDivisorEXT`](../../docs/core_catalog/bindings/image.lm2#L6771):**

  ```lm2
  image\gpu\sdl\glVertexAttribDivisorEXT(input_index input_divisor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1516) · [glVertexAttribDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribDivisor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27c6977042dd5cc8).

- [`image\gpu\glVertexAttribDivisorNV`](../../docs/core_catalog/bindings/image.lm2#L6777)

  **Call shape [`glVertexAttribDivisorNV`](../../docs/core_catalog/bindings/image.lm2#L6777):**

  ```lm2
  image\gpu\sdl\glVertexAttribDivisorNV(input_index input_divisor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3043) · [glVertexAttribDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribDivisor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_deb23c45f7fc3cf8).

- [`image\gpu\glVertexAttribFormat`](../../docs/core_catalog/bindings/image.lm2#L33843)

  **Call shape [`glVertexAttribFormat`](../../docs/core_catalog/bindings/image.lm2#L33843):**

  ```lm2
  image\gpu\sdl\glVertexAttribFormat(input_attribindex input_size input_type input_normalized input_relativeoffset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2797) · [glVertexAttribFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribFormat.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e068a5db6f434e8a).

- [`image\gpu\glVertexAttribFormatNV`](../../docs/core_catalog/bindings/image.lm2#L33773)

  **Call shape [`glVertexAttribFormatNV`](../../docs/core_catalog/bindings/image.lm2#L33773):**

  ```lm2
  image\gpu\sdl\glVertexAttribFormatNV(input_index input_size input_type input_normalized input_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11926)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d22683ec4b68988).

- [`image\gpu\glVertexAttribIFormat`](../../docs/core_catalog/bindings/image.lm2#L34018)

  **Call shape [`glVertexAttribIFormat`](../../docs/core_catalog/bindings/image.lm2#L34018):**

  ```lm2
  image\gpu\sdl\glVertexAttribIFormat(input_attribindex input_size input_type input_relativeoffset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2798) · [glVertexAttribFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribFormat.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_246aeeea150ca3b7).

- [`image\gpu\glVertexAttribIFormatNV`](../../docs/core_catalog/bindings/image.lm2#L33932)

  **Call shape [`glVertexAttribIFormatNV`](../../docs/core_catalog/bindings/image.lm2#L33932):**

  ```lm2
  image\gpu\sdl\glVertexAttribIFormatNV(input_index input_size input_type input_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11927)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1dada8779111a6c7).

- [`image\gpu\glVertexAttribIPointer`](../../docs/core_catalog/bindings/image.lm2#L33975)

  **Call shape [`glVertexAttribIPointer`](../../docs/core_catalog/bindings/image.lm2#L33975):**

  ```lm2
  image\gpu\sdl\glVertexAttribIPointer(input_index input_size input_type input_stride input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1517) · [glVertexAttribPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14a6f5ffded8e482).

- [`image\gpu\glVertexAttribIPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L33984)

  **Call shape [`glVertexAttribIPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L33984):**

  ```lm2
  image\gpu\sdl\glVertexAttribIPointerEXT(input_index input_size input_type input_stride input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7936) · [glVertexAttribPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ade50c9cb38b7d2b).

- [`image\gpu\glVertexAttribLFormat`](../../docs/core_catalog/bindings/image.lm2#L34026)

  **Call shape [`glVertexAttribLFormat`](../../docs/core_catalog/bindings/image.lm2#L34026):**

  ```lm2
  image\gpu\sdl\glVertexAttribLFormat(input_attribindex input_size input_type input_relativeoffset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2799) · [glVertexAttribFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribFormat.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe6bbfbf939dd858).

- [`image\gpu\glVertexAttribLFormatNV`](../../docs/core_catalog/bindings/image.lm2#L33940)

  **Call shape [`glVertexAttribLFormatNV`](../../docs/core_catalog/bindings/image.lm2#L33940):**

  ```lm2
  image\gpu\sdl\glVertexAttribLFormatNV(input_index input_size input_type input_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11873)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a9c11aa02738398c).

- [`image\gpu\glVertexAttribLPointer`](../../docs/core_catalog/bindings/image.lm2#L33993)

  **Call shape [`glVertexAttribLPointer`](../../docs/core_catalog/bindings/image.lm2#L33993):**

  ```lm2
  image\gpu\sdl\glVertexAttribLPointer(input_index input_size input_type input_stride input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2306) · [glVertexAttribPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9cb69c436e37abce).

- [`image\gpu\glVertexAttribLPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L34002)

  **Call shape [`glVertexAttribLPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L34002):**

  ```lm2
  image\gpu\sdl\glVertexAttribLPointerEXT(input_index input_size input_type input_stride input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9125) · [glVertexAttribPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_17101ae1c9ee18b5).

- [`image\gpu\glVertexAttribPointer`](../../docs/core_catalog/bindings/image.lm2#L33815)

  **Call shape [`glVertexAttribPointer`](../../docs/core_catalog/bindings/image.lm2#L33815):**

  ```lm2
  image\gpu\sdl\glVertexAttribPointer(input_index input_size input_type input_normalized input_stride input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1132) · [glVertexAttribPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3d0ff18d9d5a082).

- [`image\gpu\glVertexAttribPointerARB`](../../docs/core_catalog/bindings/image.lm2#L33825)

  **Call shape [`glVertexAttribPointerARB`](../../docs/core_catalog/bindings/image.lm2#L33825):**

  ```lm2
  image\gpu\sdl\glVertexAttribPointerARB(input_index input_size input_type input_normalized input_stride input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5152) · [glVertexAttribPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttribPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8879ad53e50e0466).

- [`image\gpu\glVertexAttribPointerNV`](../../docs/core_catalog/bindings/image.lm2#L33958)

  **Call shape [`glVertexAttribPointerNV`](../../docs/core_catalog/bindings/image.lm2#L33958):**

  ```lm2
  image\gpu\sdl\glVertexAttribPointerNV(input_index input_fsize input_type input_stride input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12106)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e4a9c12ed8bbbd63).

- [`image\gpu\glVertexBindingDivisor`](../../docs/core_catalog/bindings/image.lm2#L6460)

  **Call shape [`glVertexBindingDivisor`](../../docs/core_catalog/bindings/image.lm2#L6460):**

  ```lm2
  image\gpu\sdl\glVertexBindingDivisor(input_bindingindex input_divisor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2801) · [glVertexBindingDivisor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexBindingDivisor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a2d78dc61be9d89).

- [`image\gpu\glVertexFormatNV`](../../docs/core_catalog/bindings/image.lm2#L24819)

  **Call shape [`glVertexFormatNV`](../../docs/core_catalog/bindings/image.lm2#L24819):**

  ```lm2
  image\gpu\sdl\glVertexFormatNV(input_size input_type input_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11918) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f35f433a5268a6e).

- [`image\gpu\glVertexPointer`](../../docs/core_catalog/bindings/image.lm2#L24888)

  Vertex Arrays (1.1)

  **Call shape [`glVertexPointer`](../../docs/core_catalog/bindings/image.lm2#L24888):**

  ```lm2
  image\gpu\sdl\glVertexPointer(input_size input_type input_stride input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:1159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1159) · [SDL_opengl.h:1163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1163)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e23dd661311a57a).

- [`image\gpu\glVertexPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L24855)

  **Call shape [`glVertexPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L24855):**

  ```lm2
  image\gpu\sdl\glVertexPointerEXT(input_size input_type input_stride input_count input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9084) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae261bb4c9871f89).

- [`image\gpu\glVertexPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L24784)

  **Call shape [`glVertexPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L24784):**

  ```lm2
  image\gpu\sdl\glVertexPointerListIBM(input_size input_type input_stride input_pointer input_ptrstride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9527) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b843ea00614b82b9).

- [`image\gpu\glVertexPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L24964)

  **Call shape [`glVertexPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L24964):**

  ```lm2
  image\gpu\sdl\glVertexPointervINTEL(input_size input_type input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9606) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21bca1c4c66c280f).

- [`image\gpu\glVertexWeightPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L24928)

  **Call shape [`glVertexWeightPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L24928):**

  ```lm2
  image\gpu\sdl\glVertexWeightPointerEXT(input_size input_type input_stride input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9351)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_009e5757e341a17d).

- [`image\gpu\glWeightPointerARB`](../../docs/core_catalog/bindings/image.lm2#L24936)

  **Call shape [`glWeightPointerARB`](../../docs/core_catalog/bindings/image.lm2#L24936):**

  ```lm2
  image\gpu\sdl\glWeightPointerARB(input_size input_type input_stride input_pointer)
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

  **Call shape [`glVertexAttribI1i`](../../docs/core_catalog/bindings/image.lm2#L33473):**

  ```lm2
  image\gpu\sdl\glVertexAttribI1i(input_index input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1520) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c55ba6ea99ae6de).

- [`image\gpu\glVertexAttribI1iEXT`](../../docs/core_catalog/bindings/image.lm2#L33479)

  **Call shape [`glVertexAttribI1iEXT`](../../docs/core_catalog/bindings/image.lm2#L33479):**

  ```lm2
  image\gpu\sdl\glVertexAttribI1iEXT(input_index input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7916) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8bbfd7c6587ecda3).

- [`image\gpu\glVertexAttribI1iv`](../../docs/core_catalog/bindings/image.lm2#L40569)

  **Call shape [`glVertexAttribI1iv`](../../docs/core_catalog/bindings/image.lm2#L40569):**

  ```lm2
  image\gpu\sdl\glVertexAttribI1iv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1528) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7941406d04908924).

- [`image\gpu\glVertexAttribI1ivEXT`](../../docs/core_catalog/bindings/image.lm2#L40575)

  **Call shape [`glVertexAttribI1ivEXT`](../../docs/core_catalog/bindings/image.lm2#L40575):**

  ```lm2
  image\gpu\sdl\glVertexAttribI1ivEXT(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7924) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8801c9ae1243764c).

- [`image\gpu\glVertexAttribI1ui`](../../docs/core_catalog/bindings/image.lm2#L6822)

  **Call shape [`glVertexAttribI1ui`](../../docs/core_catalog/bindings/image.lm2#L6822):**

  ```lm2
  image\gpu\sdl\glVertexAttribI1ui(input_index input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1524) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d11419e9ef3262be).

- [`image\gpu\glVertexAttribI1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L6828)

  **Call shape [`glVertexAttribI1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L6828):**

  ```lm2
  image\gpu\sdl\glVertexAttribI1uiEXT(input_index input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7920) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c7da73c830c40099).

- [`image\gpu\glVertexAttribI1uiv`](../../docs/core_catalog/bindings/image.lm2#L40903)

  **Call shape [`glVertexAttribI1uiv`](../../docs/core_catalog/bindings/image.lm2#L40903):**

  ```lm2
  image\gpu\sdl\glVertexAttribI1uiv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1532) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3a53ac4031da20a).

- [`image\gpu\glVertexAttribI1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L40909)

  **Call shape [`glVertexAttribI1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L40909):**

  ```lm2
  image\gpu\sdl\glVertexAttribI1uivEXT(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7928) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c58abea36d31c0d).

- [`image\gpu\glVertexAttribI2i`](../../docs/core_catalog/bindings/image.lm2#L34174)

  **Call shape [`glVertexAttribI2i`](../../docs/core_catalog/bindings/image.lm2#L34174):**

  ```lm2
  image\gpu\sdl\glVertexAttribI2i(input_index input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1521) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c6b1709259cf545).

- [`image\gpu\glVertexAttribI2iEXT`](../../docs/core_catalog/bindings/image.lm2#L34181)

  **Call shape [`glVertexAttribI2iEXT`](../../docs/core_catalog/bindings/image.lm2#L34181):**

  ```lm2
  image\gpu\sdl\glVertexAttribI2iEXT(input_index input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7917) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39502429856c7133).

- [`image\gpu\glVertexAttribI2iv`](../../docs/core_catalog/bindings/image.lm2#L40581)

  **Call shape [`glVertexAttribI2iv`](../../docs/core_catalog/bindings/image.lm2#L40581):**

  ```lm2
  image\gpu\sdl\glVertexAttribI2iv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1529) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4d6489c38529a4a0).

- [`image\gpu\glVertexAttribI2ivEXT`](../../docs/core_catalog/bindings/image.lm2#L40587)

  **Call shape [`glVertexAttribI2ivEXT`](../../docs/core_catalog/bindings/image.lm2#L40587):**

  ```lm2
  image\gpu\sdl\glVertexAttribI2ivEXT(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7925) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_925d432211a31724).

- [`image\gpu\glVertexAttribI2ui`](../../docs/core_catalog/bindings/image.lm2#L6841)

  **Call shape [`glVertexAttribI2ui`](../../docs/core_catalog/bindings/image.lm2#L6841):**

  ```lm2
  image\gpu\sdl\glVertexAttribI2ui(input_index input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1525) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_173d7a21ccaa3c02).

- [`image\gpu\glVertexAttribI2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L6848)

  **Call shape [`glVertexAttribI2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L6848):**

  ```lm2
  image\gpu\sdl\glVertexAttribI2uiEXT(input_index input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7921) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b2059909d8343558).

- [`image\gpu\glVertexAttribI2uiv`](../../docs/core_catalog/bindings/image.lm2#L40915)

  **Call shape [`glVertexAttribI2uiv`](../../docs/core_catalog/bindings/image.lm2#L40915):**

  ```lm2
  image\gpu\sdl\glVertexAttribI2uiv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1533) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a394f89d73ae33c).

- [`image\gpu\glVertexAttribI2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L40921)

  **Call shape [`glVertexAttribI2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L40921):**

  ```lm2
  image\gpu\sdl\glVertexAttribI2uivEXT(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7929) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_298752ca2c4af0c6).

- [`image\gpu\glVertexAttribI3i`](../../docs/core_catalog/bindings/image.lm2#L34353)

  **Call shape [`glVertexAttribI3i`](../../docs/core_catalog/bindings/image.lm2#L34353):**

  ```lm2
  image\gpu\sdl\glVertexAttribI3i(input_index input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1522) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea613c63e26fbf79).

- [`image\gpu\glVertexAttribI3iEXT`](../../docs/core_catalog/bindings/image.lm2#L34361)

  **Call shape [`glVertexAttribI3iEXT`](../../docs/core_catalog/bindings/image.lm2#L34361):**

  ```lm2
  image\gpu\sdl\glVertexAttribI3iEXT(input_index input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7918) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_38d83cd4e906df20).

- [`image\gpu\glVertexAttribI3iv`](../../docs/core_catalog/bindings/image.lm2#L40593)

  **Call shape [`glVertexAttribI3iv`](../../docs/core_catalog/bindings/image.lm2#L40593):**

  ```lm2
  image\gpu\sdl\glVertexAttribI3iv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1530) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_07cb6542af81975a).

- [`image\gpu\glVertexAttribI3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L40599)

  **Call shape [`glVertexAttribI3ivEXT`](../../docs/core_catalog/bindings/image.lm2#L40599):**

  ```lm2
  image\gpu\sdl\glVertexAttribI3ivEXT(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7926) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c263a6273b6e4e94).

- [`image\gpu\glVertexAttribI3ui`](../../docs/core_catalog/bindings/image.lm2#L6863)

  **Call shape [`glVertexAttribI3ui`](../../docs/core_catalog/bindings/image.lm2#L6863):**

  ```lm2
  image\gpu\sdl\glVertexAttribI3ui(input_index input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1526) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73b435d3659cac45).

- [`image\gpu\glVertexAttribI3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L6871)

  **Call shape [`glVertexAttribI3uiEXT`](../../docs/core_catalog/bindings/image.lm2#L6871):**

  ```lm2
  image\gpu\sdl\glVertexAttribI3uiEXT(input_index input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7922) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39678c4691acdbe4).

- [`image\gpu\glVertexAttribI3uiv`](../../docs/core_catalog/bindings/image.lm2#L40927)

  **Call shape [`glVertexAttribI3uiv`](../../docs/core_catalog/bindings/image.lm2#L40927):**

  ```lm2
  image\gpu\sdl\glVertexAttribI3uiv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1534) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e78b86236cfbd0d8).

- [`image\gpu\glVertexAttribI3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L40933)

  **Call shape [`glVertexAttribI3uivEXT`](../../docs/core_catalog/bindings/image.lm2#L40933):**

  ```lm2
  image\gpu\sdl\glVertexAttribI3uivEXT(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7930) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f4dbef9f756759c).

- [`image\gpu\glVertexAttribI4bv`](../../docs/core_catalog/bindings/image.lm2#L40088)

  **Call shape [`glVertexAttribI4bv`](../../docs/core_catalog/bindings/image.lm2#L40088):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4bv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1536) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ef621777c1b2fb8).

- [`image\gpu\glVertexAttribI4bvEXT`](../../docs/core_catalog/bindings/image.lm2#L40094)

  **Call shape [`glVertexAttribI4bvEXT`](../../docs/core_catalog/bindings/image.lm2#L40094):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4bvEXT(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7932) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c9d087cce1cbbc3).

- [`image\gpu\glVertexAttribI4i`](../../docs/core_catalog/bindings/image.lm2#L34402)

  **Call shape [`glVertexAttribI4i`](../../docs/core_catalog/bindings/image.lm2#L34402):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4i(input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1523) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0546f66027e328e9).

- [`image\gpu\glVertexAttribI4iEXT`](../../docs/core_catalog/bindings/image.lm2#L34411)

  **Call shape [`glVertexAttribI4iEXT`](../../docs/core_catalog/bindings/image.lm2#L34411):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4iEXT(input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7919) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54e9559b4f2303fc).

- [`image\gpu\glVertexAttribI4iv`](../../docs/core_catalog/bindings/image.lm2#L40605)

  **Call shape [`glVertexAttribI4iv`](../../docs/core_catalog/bindings/image.lm2#L40605):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4iv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1531) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21bc8e2f0c4af33d).

- [`image\gpu\glVertexAttribI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L40611)

  **Call shape [`glVertexAttribI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L40611):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4ivEXT(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7927) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a48761fe7e63adfd).

- [`image\gpu\glVertexAttribI4sv`](../../docs/core_catalog/bindings/image.lm2#L40755)

  **Call shape [`glVertexAttribI4sv`](../../docs/core_catalog/bindings/image.lm2#L40755):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4sv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1537) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a730bcb5d6a13b09).

- [`image\gpu\glVertexAttribI4svEXT`](../../docs/core_catalog/bindings/image.lm2#L40761)

  **Call shape [`glVertexAttribI4svEXT`](../../docs/core_catalog/bindings/image.lm2#L40761):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4svEXT(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7933) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3ba6bdf294cc838).

- [`image\gpu\glVertexAttribI4ubv`](../../docs/core_catalog/bindings/image.lm2#L40814)

  **Call shape [`glVertexAttribI4ubv`](../../docs/core_catalog/bindings/image.lm2#L40814):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4ubv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1538) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca4e131edb1bd2ad).

- [`image\gpu\glVertexAttribI4ubvEXT`](../../docs/core_catalog/bindings/image.lm2#L40820)

  **Call shape [`glVertexAttribI4ubvEXT`](../../docs/core_catalog/bindings/image.lm2#L40820):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4ubvEXT(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7934) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b472479e9cf9db31).

- [`image\gpu\glVertexAttribI4ui`](../../docs/core_catalog/bindings/image.lm2#L6888)

  **Call shape [`glVertexAttribI4ui`](../../docs/core_catalog/bindings/image.lm2#L6888):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4ui(input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1527) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c71051eed254d88).

- [`image\gpu\glVertexAttribI4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L6897)

  **Call shape [`glVertexAttribI4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L6897):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4uiEXT(input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7923) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88263f072886d4ab).

- [`image\gpu\glVertexAttribI4uiv`](../../docs/core_catalog/bindings/image.lm2#L40939)

  **Call shape [`glVertexAttribI4uiv`](../../docs/core_catalog/bindings/image.lm2#L40939):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4uiv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1535) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b1674f6facc741d6).

- [`image\gpu\glVertexAttribI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L40945)

  **Call shape [`glVertexAttribI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L40945):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4uivEXT(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7931) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b36d5843359bea59).

- [`image\gpu\glVertexAttribI4usv`](../../docs/core_catalog/bindings/image.lm2#L40992)

  **Call shape [`glVertexAttribI4usv`](../../docs/core_catalog/bindings/image.lm2#L40992):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4usv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1539) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_839c62c6e285e715).

- [`image\gpu\glVertexAttribI4usvEXT`](../../docs/core_catalog/bindings/image.lm2#L40998)

  **Call shape [`glVertexAttribI4usvEXT`](../../docs/core_catalog/bindings/image.lm2#L40998):**

  ```lm2
  image\gpu\sdl\glVertexAttribI4usvEXT(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7935) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f3987d8cae3ab3e).

<a id="family-vertices-long"></a>
### 64-bit attributes

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `index` | Vertex-attribute index. |
| `x`, `y`, `z`, `w`, `v` | Attribute value as separate components or an array. The method name determines component type and count. |

- [`image\gpu\glVertexAttribL1d`](../../docs/core_catalog/bindings/image.lm2#L28464)

  **Call shape [`glVertexAttribL1d`](../../docs/core_catalog/bindings/image.lm2#L28464):**

  ```lm2
  image\gpu\sdl\glVertexAttribL1d(input_index input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2298) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_232a1894817cebb2).

- [`image\gpu\glVertexAttribL1dEXT`](../../docs/core_catalog/bindings/image.lm2#L28470)

  **Call shape [`glVertexAttribL1dEXT`](../../docs/core_catalog/bindings/image.lm2#L28470):**

  ```lm2
  image\gpu\sdl\glVertexAttribL1dEXT(input_index input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9117) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23cb32a76993e7d1).

- [`image\gpu\glVertexAttribL1dv`](../../docs/core_catalog/bindings/image.lm2#L40291)

  **Call shape [`glVertexAttribL1dv`](../../docs/core_catalog/bindings/image.lm2#L40291):**

  ```lm2
  image\gpu\sdl\glVertexAttribL1dv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2302) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3757ff78046370a).

- [`image\gpu\glVertexAttribL1dvEXT`](../../docs/core_catalog/bindings/image.lm2#L40297)

  **Call shape [`glVertexAttribL1dvEXT`](../../docs/core_catalog/bindings/image.lm2#L40297):**

  ```lm2
  image\gpu\sdl\glVertexAttribL1dvEXT(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9121) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e416fecc729f40a6).

- [`image\gpu\glVertexAttribL1i64NV`](../../docs/core_catalog/bindings/image.lm2#L33530)

  **Call shape [`glVertexAttribL1i64NV`](../../docs/core_catalog/bindings/image.lm2#L33530):**

  ```lm2
  image\gpu\sdl\glVertexAttribL1i64NV(input_index input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11855)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee9e7d710883fd86).

- [`image\gpu\glVertexAttribL1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L40498)

  **Call shape [`glVertexAttribL1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L40498):**

  ```lm2
  image\gpu\sdl\glVertexAttribL1i64vNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11859)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc25fb8b213fd0c0).

- [`image\gpu\glVertexAttribL1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38187)

  **Call shape [`glVertexAttribL1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38187):**

  ```lm2
  image\gpu\sdl\glVertexAttribL1ui64ARB(input_index input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3243)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a0a4560fbd2ad3b8).

- [`image\gpu\glVertexAttribL1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38193)

  **Call shape [`glVertexAttribL1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38193):**

  ```lm2
  image\gpu\sdl\glVertexAttribL1ui64NV(input_index input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11863)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de1093b0160900cc).

- [`image\gpu\glVertexAttribL1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L40832)

  **Call shape [`glVertexAttribL1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L40832):**

  ```lm2
  image\gpu\sdl\glVertexAttribL1ui64vARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3244)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ddd691585350686f).

- [`image\gpu\glVertexAttribL1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40838)

  **Call shape [`glVertexAttribL1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40838):**

  ```lm2
  image\gpu\sdl\glVertexAttribL1ui64vNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11867)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_246ade00a3933502).

- [`image\gpu\glVertexAttribL2d`](../../docs/core_catalog/bindings/image.lm2#L28525)

  **Call shape [`glVertexAttribL2d`](../../docs/core_catalog/bindings/image.lm2#L28525):**

  ```lm2
  image\gpu\sdl\glVertexAttribL2d(input_index input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2299) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_782c3eee75d8ef12).

- [`image\gpu\glVertexAttribL2dEXT`](../../docs/core_catalog/bindings/image.lm2#L28532)

  **Call shape [`glVertexAttribL2dEXT`](../../docs/core_catalog/bindings/image.lm2#L28532):**

  ```lm2
  image\gpu\sdl\glVertexAttribL2dEXT(input_index input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9118) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2488b879ccc066b8).

- [`image\gpu\glVertexAttribL2dv`](../../docs/core_catalog/bindings/image.lm2#L40303)

  **Call shape [`glVertexAttribL2dv`](../../docs/core_catalog/bindings/image.lm2#L40303):**

  ```lm2
  image\gpu\sdl\glVertexAttribL2dv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2303) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eaf3e6a2880bafa8).

- [`image\gpu\glVertexAttribL2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L40309)

  **Call shape [`glVertexAttribL2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L40309):**

  ```lm2
  image\gpu\sdl\glVertexAttribL2dvEXT(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9122) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91cd5d32ec2491b2).

- [`image\gpu\glVertexAttribL2i64NV`](../../docs/core_catalog/bindings/image.lm2#L33544)

  **Call shape [`glVertexAttribL2i64NV`](../../docs/core_catalog/bindings/image.lm2#L33544):**

  ```lm2
  image\gpu\sdl\glVertexAttribL2i64NV(input_index input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11856)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_29fc54fc83c64fb4).

- [`image\gpu\glVertexAttribL2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L40504)

  **Call shape [`glVertexAttribL2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L40504):**

  ```lm2
  image\gpu\sdl\glVertexAttribL2i64vNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11860)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57b9247c39b21ea4).

- [`image\gpu\glVertexAttribL2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38207)

  **Call shape [`glVertexAttribL2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38207):**

  ```lm2
  image\gpu\sdl\glVertexAttribL2ui64NV(input_index input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11864)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ade851dbda9e3c0c).

- [`image\gpu\glVertexAttribL2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40844)

  **Call shape [`glVertexAttribL2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40844):**

  ```lm2
  image\gpu\sdl\glVertexAttribL2ui64vNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11868)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35abe6561be7b67d).

- [`image\gpu\glVertexAttribL3d`](../../docs/core_catalog/bindings/image.lm2#L28572)

  **Call shape [`glVertexAttribL3d`](../../docs/core_catalog/bindings/image.lm2#L28572):**

  ```lm2
  image\gpu\sdl\glVertexAttribL3d(input_index input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2300) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2bbcb585d5fedac0).

- [`image\gpu\glVertexAttribL3dEXT`](../../docs/core_catalog/bindings/image.lm2#L28580)

  **Call shape [`glVertexAttribL3dEXT`](../../docs/core_catalog/bindings/image.lm2#L28580):**

  ```lm2
  image\gpu\sdl\glVertexAttribL3dEXT(input_index input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9119) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5881637b3ca2b41e).

- [`image\gpu\glVertexAttribL3dv`](../../docs/core_catalog/bindings/image.lm2#L40315)

  **Call shape [`glVertexAttribL3dv`](../../docs/core_catalog/bindings/image.lm2#L40315):**

  ```lm2
  image\gpu\sdl\glVertexAttribL3dv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2304) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc1c7e77ba93e99e).

- [`image\gpu\glVertexAttribL3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L40321)

  **Call shape [`glVertexAttribL3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L40321):**

  ```lm2
  image\gpu\sdl\glVertexAttribL3dvEXT(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9123) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e2a89079961d20a0).

- [`image\gpu\glVertexAttribL3i64NV`](../../docs/core_catalog/bindings/image.lm2#L33560)

  **Call shape [`glVertexAttribL3i64NV`](../../docs/core_catalog/bindings/image.lm2#L33560):**

  ```lm2
  image\gpu\sdl\glVertexAttribL3i64NV(input_index input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11857)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7cdb7d1e0c76b5b1).

- [`image\gpu\glVertexAttribL3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L40510)

  **Call shape [`glVertexAttribL3i64vNV`](../../docs/core_catalog/bindings/image.lm2#L40510):**

  ```lm2
  image\gpu\sdl\glVertexAttribL3i64vNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11861)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84d3c0cc4188b941).

- [`image\gpu\glVertexAttribL3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38223)

  **Call shape [`glVertexAttribL3ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38223):**

  ```lm2
  image\gpu\sdl\glVertexAttribL3ui64NV(input_index input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11865)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5be7653ded61e6e3).

- [`image\gpu\glVertexAttribL3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40850)

  **Call shape [`glVertexAttribL3ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40850):**

  ```lm2
  image\gpu\sdl\glVertexAttribL3ui64vNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11869)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5618e928c7563b0d).

- [`image\gpu\glVertexAttribL4d`](../../docs/core_catalog/bindings/image.lm2#L28625)

  **Call shape [`glVertexAttribL4d`](../../docs/core_catalog/bindings/image.lm2#L28625):**

  ```lm2
  image\gpu\sdl\glVertexAttribL4d(input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2301) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b977f2da61fe0876).

- [`image\gpu\glVertexAttribL4dEXT`](../../docs/core_catalog/bindings/image.lm2#L28634)

  **Call shape [`glVertexAttribL4dEXT`](../../docs/core_catalog/bindings/image.lm2#L28634):**

  ```lm2
  image\gpu\sdl\glVertexAttribL4dEXT(input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9120) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5464cba7c82d70bf).

- [`image\gpu\glVertexAttribL4dv`](../../docs/core_catalog/bindings/image.lm2#L40327)

  **Call shape [`glVertexAttribL4dv`](../../docs/core_catalog/bindings/image.lm2#L40327):**

  ```lm2
  image\gpu\sdl\glVertexAttribL4dv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2305) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e10d3e3ab93532fd).

- [`image\gpu\glVertexAttribL4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L40333)

  **Call shape [`glVertexAttribL4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L40333):**

  ```lm2
  image\gpu\sdl\glVertexAttribL4dvEXT(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9124) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c28c0a4ffc2dd8f).

- [`image\gpu\glVertexAttribL4i64NV`](../../docs/core_catalog/bindings/image.lm2#L33578)

  **Call shape [`glVertexAttribL4i64NV`](../../docs/core_catalog/bindings/image.lm2#L33578):**

  ```lm2
  image\gpu\sdl\glVertexAttribL4i64NV(input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11858)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67509ded5202f311).

- [`image\gpu\glVertexAttribL4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L40516)

  **Call shape [`glVertexAttribL4i64vNV`](../../docs/core_catalog/bindings/image.lm2#L40516):**

  ```lm2
  image\gpu\sdl\glVertexAttribL4i64vNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11862)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7179b8016eaabd19).

- [`image\gpu\glVertexAttribL4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38241)

  **Call shape [`glVertexAttribL4ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38241):**

  ```lm2
  image\gpu\sdl\glVertexAttribL4ui64NV(input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11866)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8387e0e0b1de67fd).

- [`image\gpu\glVertexAttribL4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40856)

  **Call shape [`glVertexAttribL4ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40856):**

  ```lm2
  image\gpu\sdl\glVertexAttribL4ui64vNV(input_index input_v)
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

  **Call shape [`glVertexAttrib1dv`](../../docs/core_catalog/bindings/image.lm2#L40219):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1dv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1097) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5477b4cf24af6fc9).

- [`image\gpu\glVertexAttrib1dvARB`](../../docs/core_catalog/bindings/image.lm2#L40225)

  **Call shape [`glVertexAttrib1dvARB`](../../docs/core_catalog/bindings/image.lm2#L40225):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1dvARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5117) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_704add86c3e50045).

- [`image\gpu\glVertexAttrib1dvNV`](../../docs/core_catalog/bindings/image.lm2#L40231)

  **Call shape [`glVertexAttrib1dvNV`](../../docs/core_catalog/bindings/image.lm2#L40231):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1dvNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12108) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c80e2d0c6c8454dd).

- [`image\gpu\glVertexAttrib1f`](../../docs/core_catalog/bindings/image.lm2#L33036)

  **Call shape [`glVertexAttrib1f`](../../docs/core_catalog/bindings/image.lm2#L33036):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1f(input_index input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1098) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d0de39964b49654).

- [`image\gpu\glVertexAttrib1fARB`](../../docs/core_catalog/bindings/image.lm2#L33042)

  **Call shape [`glVertexAttrib1fARB`](../../docs/core_catalog/bindings/image.lm2#L33042):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1fARB(input_index input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5118) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90357a2778ec518b).

- [`image\gpu\glVertexAttrib1fNV`](../../docs/core_catalog/bindings/image.lm2#L33048)

  **Call shape [`glVertexAttrib1fNV`](../../docs/core_catalog/bindings/image.lm2#L33048):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1fNV(input_index input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12109) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_427b43ead9b9f5c5).

- [`image\gpu\glVertexAttrib1fv`](../../docs/core_catalog/bindings/image.lm2#L40367)

  **Call shape [`glVertexAttrib1fv`](../../docs/core_catalog/bindings/image.lm2#L40367):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1fv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1099) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_926a6de93c90f840).

- [`image\gpu\glVertexAttrib1fvARB`](../../docs/core_catalog/bindings/image.lm2#L40373)

  **Call shape [`glVertexAttrib1fvARB`](../../docs/core_catalog/bindings/image.lm2#L40373):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1fvARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5119) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d1ea382275536d5).

- [`image\gpu\glVertexAttrib1fvNV`](../../docs/core_catalog/bindings/image.lm2#L40379)

  **Call shape [`glVertexAttrib1fvNV`](../../docs/core_catalog/bindings/image.lm2#L40379):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1fvNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12110) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_64e6465b0630c7ab).

- [`image\gpu\glVertexAttrib1hNV`](../../docs/core_catalog/bindings/image.lm2#L33413)

  **Call shape [`glVertexAttrib1hNV`](../../docs/core_catalog/bindings/image.lm2#L33413):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1hNV(input_index input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10619)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41eae48710754c90).

- [`image\gpu\glVertexAttrib1hvNV`](../../docs/core_catalog/bindings/image.lm2#L40468)

  **Call shape [`glVertexAttrib1hvNV`](../../docs/core_catalog/bindings/image.lm2#L40468):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1hvNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10620)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_83c5a6f80f5b973a).

- [`image\gpu\glVertexAttrib1s`](../../docs/core_catalog/bindings/image.lm2#L36597)

  **Call shape [`glVertexAttrib1s`](../../docs/core_catalog/bindings/image.lm2#L36597):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1s(input_index input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1100) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_59d22a6cf910fe04).

- [`image\gpu\glVertexAttrib1sARB`](../../docs/core_catalog/bindings/image.lm2#L36603)

  **Call shape [`glVertexAttrib1sARB`](../../docs/core_catalog/bindings/image.lm2#L36603):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1sARB(input_index input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5120) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_159ad496182cfda0).

- [`image\gpu\glVertexAttrib1sNV`](../../docs/core_catalog/bindings/image.lm2#L36609)

  **Call shape [`glVertexAttrib1sNV`](../../docs/core_catalog/bindings/image.lm2#L36609):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1sNV(input_index input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12111) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1443ce4f73018014).

- [`image\gpu\glVertexAttrib1sv`](../../docs/core_catalog/bindings/image.lm2#L40671)

  **Call shape [`glVertexAttrib1sv`](../../docs/core_catalog/bindings/image.lm2#L40671):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1sv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1101) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b13dd88198b433c).

- [`image\gpu\glVertexAttrib1svARB`](../../docs/core_catalog/bindings/image.lm2#L40677)

  **Call shape [`glVertexAttrib1svARB`](../../docs/core_catalog/bindings/image.lm2#L40677):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1svARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5121) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c146329545204837).

- [`image\gpu\glVertexAttrib1svNV`](../../docs/core_catalog/bindings/image.lm2#L40683)

  **Call shape [`glVertexAttrib1svNV`](../../docs/core_catalog/bindings/image.lm2#L40683):**

  ```lm2
  image\gpu\sdl\glVertexAttrib1svNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12112) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be3ea0e1e69167ef).

- [`image\gpu\glVertexAttrib2d`](../../docs/core_catalog/bindings/image.lm2#L28504)

  **Call shape [`glVertexAttrib2d`](../../docs/core_catalog/bindings/image.lm2#L28504):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2d(input_index input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1102) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7e68e54b20cf390).

- [`image\gpu\glVertexAttrib2dARB`](../../docs/core_catalog/bindings/image.lm2#L28511)

  **Call shape [`glVertexAttrib2dARB`](../../docs/core_catalog/bindings/image.lm2#L28511):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2dARB(input_index input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5122) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9f51abcacfe6a85).

- [`image\gpu\glVertexAttrib2dNV`](../../docs/core_catalog/bindings/image.lm2#L28518)

  **Call shape [`glVertexAttrib2dNV`](../../docs/core_catalog/bindings/image.lm2#L28518):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2dNV(input_index input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12113) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad7a7d6606489cbd).

- [`image\gpu\glVertexAttrib2dv`](../../docs/core_catalog/bindings/image.lm2#L40237)

  **Call shape [`glVertexAttrib2dv`](../../docs/core_catalog/bindings/image.lm2#L40237):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2dv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1103) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_158e00c8dfa717b8).

- [`image\gpu\glVertexAttrib2dvARB`](../../docs/core_catalog/bindings/image.lm2#L40243)

  **Call shape [`glVertexAttrib2dvARB`](../../docs/core_catalog/bindings/image.lm2#L40243):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2dvARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5123) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a15390ef49d47ea).

- [`image\gpu\glVertexAttrib2dvNV`](../../docs/core_catalog/bindings/image.lm2#L40249)

  **Call shape [`glVertexAttrib2dvNV`](../../docs/core_catalog/bindings/image.lm2#L40249):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2dvNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12114) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a37b0b12327a139).

- [`image\gpu\glVertexAttrib2f`](../../docs/core_catalog/bindings/image.lm2#L33082)

  **Call shape [`glVertexAttrib2f`](../../docs/core_catalog/bindings/image.lm2#L33082):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2f(input_index input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1104) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_15101edabfa7d4c9).

- [`image\gpu\glVertexAttrib2fARB`](../../docs/core_catalog/bindings/image.lm2#L33089)

  **Call shape [`glVertexAttrib2fARB`](../../docs/core_catalog/bindings/image.lm2#L33089):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2fARB(input_index input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5124) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_46a9c2de37f8576a).

- [`image\gpu\glVertexAttrib2fNV`](../../docs/core_catalog/bindings/image.lm2#L33096)

  **Call shape [`glVertexAttrib2fNV`](../../docs/core_catalog/bindings/image.lm2#L33096):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2fNV(input_index input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12115) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_17e2e2d966a28bcc).

- [`image\gpu\glVertexAttrib2fv`](../../docs/core_catalog/bindings/image.lm2#L40385)

  **Call shape [`glVertexAttrib2fv`](../../docs/core_catalog/bindings/image.lm2#L40385):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2fv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1105) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61142d9779d19455).

- [`image\gpu\glVertexAttrib2fvARB`](../../docs/core_catalog/bindings/image.lm2#L40391)

  **Call shape [`glVertexAttrib2fvARB`](../../docs/core_catalog/bindings/image.lm2#L40391):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2fvARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5125) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73f5b6c514808802).

- [`image\gpu\glVertexAttrib2fvNV`](../../docs/core_catalog/bindings/image.lm2#L40397)

  **Call shape [`glVertexAttrib2fvNV`](../../docs/core_catalog/bindings/image.lm2#L40397):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2fvNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12116) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a09f8a199cc204a2).

- [`image\gpu\glVertexAttrib2hNV`](../../docs/core_catalog/bindings/image.lm2#L33427)

  **Call shape [`glVertexAttrib2hNV`](../../docs/core_catalog/bindings/image.lm2#L33427):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2hNV(input_index input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10621)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6f759c749219cb3).

- [`image\gpu\glVertexAttrib2hvNV`](../../docs/core_catalog/bindings/image.lm2#L40474)

  **Call shape [`glVertexAttrib2hvNV`](../../docs/core_catalog/bindings/image.lm2#L40474):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2hvNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10622)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e2a9e0d8ec112c6).

- [`image\gpu\glVertexAttrib2s`](../../docs/core_catalog/bindings/image.lm2#L36623)

  **Call shape [`glVertexAttrib2s`](../../docs/core_catalog/bindings/image.lm2#L36623):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2s(input_index input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1106) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_85ca2e8297066435).

- [`image\gpu\glVertexAttrib2sARB`](../../docs/core_catalog/bindings/image.lm2#L36630)

  **Call shape [`glVertexAttrib2sARB`](../../docs/core_catalog/bindings/image.lm2#L36630):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2sARB(input_index input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5126) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_befa36e165c4ff38).

- [`image\gpu\glVertexAttrib2sNV`](../../docs/core_catalog/bindings/image.lm2#L36637)

  **Call shape [`glVertexAttrib2sNV`](../../docs/core_catalog/bindings/image.lm2#L36637):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2sNV(input_index input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12117) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c5fa7dd5b112db0).

- [`image\gpu\glVertexAttrib2sv`](../../docs/core_catalog/bindings/image.lm2#L40689)

  **Call shape [`glVertexAttrib2sv`](../../docs/core_catalog/bindings/image.lm2#L40689):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2sv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1107) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3397896a06b2347).

- [`image\gpu\glVertexAttrib2svARB`](../../docs/core_catalog/bindings/image.lm2#L40695)

  **Call shape [`glVertexAttrib2svARB`](../../docs/core_catalog/bindings/image.lm2#L40695):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2svARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5127) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_362c5c6dda795ddc).

- [`image\gpu\glVertexAttrib2svNV`](../../docs/core_catalog/bindings/image.lm2#L40701)

  **Call shape [`glVertexAttrib2svNV`](../../docs/core_catalog/bindings/image.lm2#L40701):**

  ```lm2
  image\gpu\sdl\glVertexAttrib2svNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12118) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_af02d2018f3b05fb).

- [`image\gpu\glVertexAttrib3d`](../../docs/core_catalog/bindings/image.lm2#L28548)

  **Call shape [`glVertexAttrib3d`](../../docs/core_catalog/bindings/image.lm2#L28548):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3d(input_index input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1108) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_50f2b04e9df2b31c).

- [`image\gpu\glVertexAttrib3dARB`](../../docs/core_catalog/bindings/image.lm2#L28556)

  **Call shape [`glVertexAttrib3dARB`](../../docs/core_catalog/bindings/image.lm2#L28556):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3dARB(input_index input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5128) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f46faf47d851a789).

- [`image\gpu\glVertexAttrib3dNV`](../../docs/core_catalog/bindings/image.lm2#L28564)

  **Call shape [`glVertexAttrib3dNV`](../../docs/core_catalog/bindings/image.lm2#L28564):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3dNV(input_index input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12119) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2ffb5053c441868c).

- [`image\gpu\glVertexAttrib3dv`](../../docs/core_catalog/bindings/image.lm2#L40255)

  **Call shape [`glVertexAttrib3dv`](../../docs/core_catalog/bindings/image.lm2#L40255):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3dv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1109) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5abd9223fe7d532).

- [`image\gpu\glVertexAttrib3dvARB`](../../docs/core_catalog/bindings/image.lm2#L40261)

  **Call shape [`glVertexAttrib3dvARB`](../../docs/core_catalog/bindings/image.lm2#L40261):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3dvARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5129) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f4f374f5063c7a69).

- [`image\gpu\glVertexAttrib3dvNV`](../../docs/core_catalog/bindings/image.lm2#L40267)

  **Call shape [`glVertexAttrib3dvNV`](../../docs/core_catalog/bindings/image.lm2#L40267):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3dvNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12120) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23b61c8c1353efef).

- [`image\gpu\glVertexAttrib3f`](../../docs/core_catalog/bindings/image.lm2#L33138)

  **Call shape [`glVertexAttrib3f`](../../docs/core_catalog/bindings/image.lm2#L33138):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3f(input_index input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1110) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b6e1fb0b04fad7f).

- [`image\gpu\glVertexAttrib3fARB`](../../docs/core_catalog/bindings/image.lm2#L33146)

  **Call shape [`glVertexAttrib3fARB`](../../docs/core_catalog/bindings/image.lm2#L33146):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3fARB(input_index input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5130) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9aca4fae644547ba).

- [`image\gpu\glVertexAttrib3fNV`](../../docs/core_catalog/bindings/image.lm2#L33154)

  **Call shape [`glVertexAttrib3fNV`](../../docs/core_catalog/bindings/image.lm2#L33154):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3fNV(input_index input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12121) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c82463c319f010d7).

- [`image\gpu\glVertexAttrib3fv`](../../docs/core_catalog/bindings/image.lm2#L40403)

  **Call shape [`glVertexAttrib3fv`](../../docs/core_catalog/bindings/image.lm2#L40403):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3fv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1111) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bfd41f557838f508).

- [`image\gpu\glVertexAttrib3fvARB`](../../docs/core_catalog/bindings/image.lm2#L40409)

  **Call shape [`glVertexAttrib3fvARB`](../../docs/core_catalog/bindings/image.lm2#L40409):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3fvARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5131) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3107145341962eb).

- [`image\gpu\glVertexAttrib3fvNV`](../../docs/core_catalog/bindings/image.lm2#L40415)

  **Call shape [`glVertexAttrib3fvNV`](../../docs/core_catalog/bindings/image.lm2#L40415):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3fvNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12122) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_812b6402fdde35bd).

- [`image\gpu\glVertexAttrib3hNV`](../../docs/core_catalog/bindings/image.lm2#L33443)

  **Call shape [`glVertexAttrib3hNV`](../../docs/core_catalog/bindings/image.lm2#L33443):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3hNV(input_index input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10623)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b3dce87fa63c09d).

- [`image\gpu\glVertexAttrib3hvNV`](../../docs/core_catalog/bindings/image.lm2#L40480)

  **Call shape [`glVertexAttrib3hvNV`](../../docs/core_catalog/bindings/image.lm2#L40480):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3hvNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10624)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_acbe608233bcbdf1).

- [`image\gpu\glVertexAttrib3s`](../../docs/core_catalog/bindings/image.lm2#L36653)

  **Call shape [`glVertexAttrib3s`](../../docs/core_catalog/bindings/image.lm2#L36653):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3s(input_index input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1112) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_31ea120868489cee).

- [`image\gpu\glVertexAttrib3sARB`](../../docs/core_catalog/bindings/image.lm2#L36661)

  **Call shape [`glVertexAttrib3sARB`](../../docs/core_catalog/bindings/image.lm2#L36661):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3sARB(input_index input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5132) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4557770154c447cb).

- [`image\gpu\glVertexAttrib3sNV`](../../docs/core_catalog/bindings/image.lm2#L36669)

  **Call shape [`glVertexAttrib3sNV`](../../docs/core_catalog/bindings/image.lm2#L36669):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3sNV(input_index input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12123) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6dc327f2a43dcecb).

- [`image\gpu\glVertexAttrib3sv`](../../docs/core_catalog/bindings/image.lm2#L40707)

  **Call shape [`glVertexAttrib3sv`](../../docs/core_catalog/bindings/image.lm2#L40707):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3sv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1113) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad81a02015b90dc1).

- [`image\gpu\glVertexAttrib3svARB`](../../docs/core_catalog/bindings/image.lm2#L40713)

  **Call shape [`glVertexAttrib3svARB`](../../docs/core_catalog/bindings/image.lm2#L40713):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3svARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5133) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e3b23962d601884).

- [`image\gpu\glVertexAttrib3svNV`](../../docs/core_catalog/bindings/image.lm2#L40719)

  **Call shape [`glVertexAttrib3svNV`](../../docs/core_catalog/bindings/image.lm2#L40719):**

  ```lm2
  image\gpu\sdl\glVertexAttrib3svNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12124) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e2db94fa6962946a).

- [`image\gpu\glVertexAttrib4Nbv`](../../docs/core_catalog/bindings/image.lm2#L40064)

  **Call shape [`glVertexAttrib4Nbv`](../../docs/core_catalog/bindings/image.lm2#L40064):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4Nbv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1114) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2529d1ab77e7bfa4).

- [`image\gpu\glVertexAttrib4NbvARB`](../../docs/core_catalog/bindings/image.lm2#L40070)

  **Call shape [`glVertexAttrib4NbvARB`](../../docs/core_catalog/bindings/image.lm2#L40070):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4NbvARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5134) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c669e0636ef602e).

- [`image\gpu\glVertexAttrib4Niv`](../../docs/core_catalog/bindings/image.lm2#L40545)

  **Call shape [`glVertexAttrib4Niv`](../../docs/core_catalog/bindings/image.lm2#L40545):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4Niv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1115) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_36bbe3274c1f58a9).

- [`image\gpu\glVertexAttrib4NivARB`](../../docs/core_catalog/bindings/image.lm2#L40551)

  **Call shape [`glVertexAttrib4NivARB`](../../docs/core_catalog/bindings/image.lm2#L40551):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4NivARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5135) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a079c404459062b).

- [`image\gpu\glVertexAttrib4Nsv`](../../docs/core_catalog/bindings/image.lm2#L40725)

  **Call shape [`glVertexAttrib4Nsv`](../../docs/core_catalog/bindings/image.lm2#L40725):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4Nsv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1116) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0bfeabb465f41e38).

- [`image\gpu\glVertexAttrib4NsvARB`](../../docs/core_catalog/bindings/image.lm2#L40731)

  **Call shape [`glVertexAttrib4NsvARB`](../../docs/core_catalog/bindings/image.lm2#L40731):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4NsvARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5136) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_278e1db2030d7c5b).

- [`image\gpu\glVertexAttrib4Nub`](../../docs/core_catalog/bindings/image.lm2#L38121)

  **Call shape [`glVertexAttrib4Nub`](../../docs/core_catalog/bindings/image.lm2#L38121):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4Nub(input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1117) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ba530e84aabed02).

- [`image\gpu\glVertexAttrib4NubARB`](../../docs/core_catalog/bindings/image.lm2#L38130)

  **Call shape [`glVertexAttrib4NubARB`](../../docs/core_catalog/bindings/image.lm2#L38130):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4NubARB(input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5137) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f92c3b3f9364dea8).

- [`image\gpu\glVertexAttrib4Nubv`](../../docs/core_catalog/bindings/image.lm2#L40784)

  **Call shape [`glVertexAttrib4Nubv`](../../docs/core_catalog/bindings/image.lm2#L40784):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4Nubv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1118) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dffcdbaaf4c10780).

- [`image\gpu\glVertexAttrib4NubvARB`](../../docs/core_catalog/bindings/image.lm2#L40790)

  **Call shape [`glVertexAttrib4NubvARB`](../../docs/core_catalog/bindings/image.lm2#L40790):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4NubvARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5138) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d770b71fcd0bbbef).

- [`image\gpu\glVertexAttrib4Nuiv`](../../docs/core_catalog/bindings/image.lm2#L40879)

  **Call shape [`glVertexAttrib4Nuiv`](../../docs/core_catalog/bindings/image.lm2#L40879):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4Nuiv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1119) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41229b3d73c8cb59).

- [`image\gpu\glVertexAttrib4NuivARB`](../../docs/core_catalog/bindings/image.lm2#L40885)

  **Call shape [`glVertexAttrib4NuivARB`](../../docs/core_catalog/bindings/image.lm2#L40885):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4NuivARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5139) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ba0d6714ca57421).

- [`image\gpu\glVertexAttrib4Nusv`](../../docs/core_catalog/bindings/image.lm2#L40968)

  **Call shape [`glVertexAttrib4Nusv`](../../docs/core_catalog/bindings/image.lm2#L40968):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4Nusv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1120) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_afc9dfa3018b4c99).

- [`image\gpu\glVertexAttrib4NusvARB`](../../docs/core_catalog/bindings/image.lm2#L40974)

  **Call shape [`glVertexAttrib4NusvARB`](../../docs/core_catalog/bindings/image.lm2#L40974):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4NusvARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5140) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c4b3e75d5ecee5ce).

- [`image\gpu\glVertexAttrib4bv`](../../docs/core_catalog/bindings/image.lm2#L40076)

  **Call shape [`glVertexAttrib4bv`](../../docs/core_catalog/bindings/image.lm2#L40076):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4bv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1121) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_688609fdfef473bb).

- [`image\gpu\glVertexAttrib4bvARB`](../../docs/core_catalog/bindings/image.lm2#L40082)

  **Call shape [`glVertexAttrib4bvARB`](../../docs/core_catalog/bindings/image.lm2#L40082):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4bvARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5141) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef35bc3fbf6626b8).

- [`image\gpu\glVertexAttrib4d`](../../docs/core_catalog/bindings/image.lm2#L28598)

  **Call shape [`glVertexAttrib4d`](../../docs/core_catalog/bindings/image.lm2#L28598):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4d(input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1122) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_68b72e2d99ded7f0).

- [`image\gpu\glVertexAttrib4dARB`](../../docs/core_catalog/bindings/image.lm2#L28607)

  **Call shape [`glVertexAttrib4dARB`](../../docs/core_catalog/bindings/image.lm2#L28607):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4dARB(input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5142) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43ed4acf2a82b508).

- [`image\gpu\glVertexAttrib4dNV`](../../docs/core_catalog/bindings/image.lm2#L28616)

  **Call shape [`glVertexAttrib4dNV`](../../docs/core_catalog/bindings/image.lm2#L28616):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4dNV(input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12125) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39ed4de7eaa9bf4d).

- [`image\gpu\glVertexAttrib4dv`](../../docs/core_catalog/bindings/image.lm2#L40273)

  **Call shape [`glVertexAttrib4dv`](../../docs/core_catalog/bindings/image.lm2#L40273):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4dv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1123) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7782754a9885e08).

- [`image\gpu\glVertexAttrib4dvARB`](../../docs/core_catalog/bindings/image.lm2#L40279)

  **Call shape [`glVertexAttrib4dvARB`](../../docs/core_catalog/bindings/image.lm2#L40279):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4dvARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5143) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_02ef13f7cf5548eb).

- [`image\gpu\glVertexAttrib4dvNV`](../../docs/core_catalog/bindings/image.lm2#L40285)

  **Call shape [`glVertexAttrib4dvNV`](../../docs/core_catalog/bindings/image.lm2#L40285):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4dvNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12126) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa8910fe9ed6a5d1).

- [`image\gpu\glVertexAttrib4f`](../../docs/core_catalog/bindings/image.lm2#L33230)

  **Call shape [`glVertexAttrib4f`](../../docs/core_catalog/bindings/image.lm2#L33230):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4f(input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1124) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a295aa3c17ec308).

- [`image\gpu\glVertexAttrib4fARB`](../../docs/core_catalog/bindings/image.lm2#L33239)

  **Call shape [`glVertexAttrib4fARB`](../../docs/core_catalog/bindings/image.lm2#L33239):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4fARB(input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5144) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ab1c262e2f9fc2b).

- [`image\gpu\glVertexAttrib4fNV`](../../docs/core_catalog/bindings/image.lm2#L33248)

  **Call shape [`glVertexAttrib4fNV`](../../docs/core_catalog/bindings/image.lm2#L33248):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4fNV(input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12127) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_af21505df52b971b).

- [`image\gpu\glVertexAttrib4fv`](../../docs/core_catalog/bindings/image.lm2#L40421)

  **Call shape [`glVertexAttrib4fv`](../../docs/core_catalog/bindings/image.lm2#L40421):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4fv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1125) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd3d51c13b805ae3).

- [`image\gpu\glVertexAttrib4fvARB`](../../docs/core_catalog/bindings/image.lm2#L40427)

  **Call shape [`glVertexAttrib4fvARB`](../../docs/core_catalog/bindings/image.lm2#L40427):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4fvARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5145) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee575ee5630ba861).

- [`image\gpu\glVertexAttrib4fvNV`](../../docs/core_catalog/bindings/image.lm2#L40433)

  **Call shape [`glVertexAttrib4fvNV`](../../docs/core_catalog/bindings/image.lm2#L40433):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4fvNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12128) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a5aabf93dfa4d3e1).

- [`image\gpu\glVertexAttrib4hNV`](../../docs/core_catalog/bindings/image.lm2#L33461)

  **Call shape [`glVertexAttrib4hNV`](../../docs/core_catalog/bindings/image.lm2#L33461):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4hNV(input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10625)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c87caf30978293c9).

- [`image\gpu\glVertexAttrib4hvNV`](../../docs/core_catalog/bindings/image.lm2#L40486)

  **Call shape [`glVertexAttrib4hvNV`](../../docs/core_catalog/bindings/image.lm2#L40486):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4hvNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10626)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9831957447f02d8c).

- [`image\gpu\glVertexAttrib4iv`](../../docs/core_catalog/bindings/image.lm2#L40557)

  **Call shape [`glVertexAttrib4iv`](../../docs/core_catalog/bindings/image.lm2#L40557):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4iv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1126) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a0e8e1a9430a4a91).

- [`image\gpu\glVertexAttrib4ivARB`](../../docs/core_catalog/bindings/image.lm2#L40563)

  **Call shape [`glVertexAttrib4ivARB`](../../docs/core_catalog/bindings/image.lm2#L40563):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4ivARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5146) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3e9051e366ecab6).

- [`image\gpu\glVertexAttrib4s`](../../docs/core_catalog/bindings/image.lm2#L36687)

  **Call shape [`glVertexAttrib4s`](../../docs/core_catalog/bindings/image.lm2#L36687):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4s(input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1127) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b00b79d03202dad).

- [`image\gpu\glVertexAttrib4sARB`](../../docs/core_catalog/bindings/image.lm2#L36696)

  **Call shape [`glVertexAttrib4sARB`](../../docs/core_catalog/bindings/image.lm2#L36696):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4sARB(input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5147) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9ae241a4eb47a069).

- [`image\gpu\glVertexAttrib4sNV`](../../docs/core_catalog/bindings/image.lm2#L36705)

  **Call shape [`glVertexAttrib4sNV`](../../docs/core_catalog/bindings/image.lm2#L36705):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4sNV(input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12129) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f6170417580c042f).

- [`image\gpu\glVertexAttrib4sv`](../../docs/core_catalog/bindings/image.lm2#L40737)

  **Call shape [`glVertexAttrib4sv`](../../docs/core_catalog/bindings/image.lm2#L40737):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4sv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1128) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48564a58df9de440).

- [`image\gpu\glVertexAttrib4svARB`](../../docs/core_catalog/bindings/image.lm2#L40743)

  **Call shape [`glVertexAttrib4svARB`](../../docs/core_catalog/bindings/image.lm2#L40743):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4svARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5148) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c59d2208182bfbb).

- [`image\gpu\glVertexAttrib4svNV`](../../docs/core_catalog/bindings/image.lm2#L40749)

  **Call shape [`glVertexAttrib4svNV`](../../docs/core_catalog/bindings/image.lm2#L40749):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4svNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12130) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d4d8e24e53124c1).

- [`image\gpu\glVertexAttrib4ubNV`](../../docs/core_catalog/bindings/image.lm2#L38139)

  **Call shape [`glVertexAttrib4ubNV`](../../docs/core_catalog/bindings/image.lm2#L38139):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4ubNV(input_index input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12131) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32a6b3b0a3d89e03).

- [`image\gpu\glVertexAttrib4ubv`](../../docs/core_catalog/bindings/image.lm2#L40796)

  **Call shape [`glVertexAttrib4ubv`](../../docs/core_catalog/bindings/image.lm2#L40796):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4ubv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1129) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_542f2908be4ec2d1).

- [`image\gpu\glVertexAttrib4ubvARB`](../../docs/core_catalog/bindings/image.lm2#L40802)

  **Call shape [`glVertexAttrib4ubvARB`](../../docs/core_catalog/bindings/image.lm2#L40802):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4ubvARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5149) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7065a8c40a6b9155).

- [`image\gpu\glVertexAttrib4ubvNV`](../../docs/core_catalog/bindings/image.lm2#L40808)

  **Call shape [`glVertexAttrib4ubvNV`](../../docs/core_catalog/bindings/image.lm2#L40808):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4ubvNV(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12132) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_820c5cf3ff832ffd).

- [`image\gpu\glVertexAttrib4uiv`](../../docs/core_catalog/bindings/image.lm2#L40891)

  **Call shape [`glVertexAttrib4uiv`](../../docs/core_catalog/bindings/image.lm2#L40891):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4uiv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1130) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35199165a9d57630).

- [`image\gpu\glVertexAttrib4uivARB`](../../docs/core_catalog/bindings/image.lm2#L40897)

  **Call shape [`glVertexAttrib4uivARB`](../../docs/core_catalog/bindings/image.lm2#L40897):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4uivARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5150) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3757b10395be7a8).

- [`image\gpu\glVertexAttrib4usv`](../../docs/core_catalog/bindings/image.lm2#L40980)

  **Call shape [`glVertexAttrib4usv`](../../docs/core_catalog/bindings/image.lm2#L40980):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4usv(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1131) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6eac54dc3871ac68).

- [`image\gpu\glVertexAttrib4usvARB`](../../docs/core_catalog/bindings/image.lm2#L40986)

  **Call shape [`glVertexAttrib4usvARB`](../../docs/core_catalog/bindings/image.lm2#L40986):**

  ```lm2
  image\gpu\sdl\glVertexAttrib4usvARB(input_index input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5151) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e23c5a3b5689b6f1).

- [`image\gpu\glVertexAttribP1ui`](../../docs/core_catalog/bindings/image.lm2#L28956)

  **Call shape [`glVertexAttribP1ui`](../../docs/core_catalog/bindings/image.lm2#L28956):**

  ```lm2
  image\gpu\sdl\glVertexAttribP1ui(input_index input_type input_normalized input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1888) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d02ca958afe445d).

- [`image\gpu\glVertexAttribP1uiv`](../../docs/core_catalog/bindings/image.lm2#L28996)

  **Call shape [`glVertexAttribP1uiv`](../../docs/core_catalog/bindings/image.lm2#L28996):**

  ```lm2
  image\gpu\sdl\glVertexAttribP1uiv(input_index input_type input_normalized input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1889) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1724bc856b347b75).

- [`image\gpu\glVertexAttribP2ui`](../../docs/core_catalog/bindings/image.lm2#L28964)

  **Call shape [`glVertexAttribP2ui`](../../docs/core_catalog/bindings/image.lm2#L28964):**

  ```lm2
  image\gpu\sdl\glVertexAttribP2ui(input_index input_type input_normalized input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1890) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ae849494354f0d8).

- [`image\gpu\glVertexAttribP2uiv`](../../docs/core_catalog/bindings/image.lm2#L29004)

  **Call shape [`glVertexAttribP2uiv`](../../docs/core_catalog/bindings/image.lm2#L29004):**

  ```lm2
  image\gpu\sdl\glVertexAttribP2uiv(input_index input_type input_normalized input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1891) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b2357ec1a3f5154).

- [`image\gpu\glVertexAttribP3ui`](../../docs/core_catalog/bindings/image.lm2#L28972)

  **Call shape [`glVertexAttribP3ui`](../../docs/core_catalog/bindings/image.lm2#L28972):**

  ```lm2
  image\gpu\sdl\glVertexAttribP3ui(input_index input_type input_normalized input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1892) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_46784d77f27cdeaf).

- [`image\gpu\glVertexAttribP3uiv`](../../docs/core_catalog/bindings/image.lm2#L29012)

  **Call shape [`glVertexAttribP3uiv`](../../docs/core_catalog/bindings/image.lm2#L29012):**

  ```lm2
  image\gpu\sdl\glVertexAttribP3uiv(input_index input_type input_normalized input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1893) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88d5f4f742fb5b18).

- [`image\gpu\glVertexAttribP4ui`](../../docs/core_catalog/bindings/image.lm2#L28980)

  **Call shape [`glVertexAttribP4ui`](../../docs/core_catalog/bindings/image.lm2#L28980):**

  ```lm2
  image\gpu\sdl\glVertexAttribP4ui(input_index input_type input_normalized input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1894) · [glVertexAttrib.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexAttrib.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e88daf39c00b2519).

- [`image\gpu\glVertexAttribP4uiv`](../../docs/core_catalog/bindings/image.lm2#L29020)

  **Call shape [`glVertexAttribP4uiv`](../../docs/core_catalog/bindings/image.lm2#L29020):**

  ```lm2
  image\gpu\sdl\glVertexAttribP4uiv(input_index input_type input_normalized input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1895) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_808470fea12c0c61).

- [`image\gpu\glVertexAttribParameteriAMD`](../../docs/core_catalog/bindings/image.lm2#L29684)

  **Call shape [`glVertexAttribParameteriAMD`](../../docs/core_catalog/bindings/image.lm2#L29684):**

  ```lm2
  image\gpu\sdl\glVertexAttribParameteriAMD(input_index input_pname input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5908)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f4b20b4a8c0c780).

- [`image\gpu\glVertexAttribs1dvNV`](../../docs/core_catalog/bindings/image.lm2#L37228)

  **Call shape [`glVertexAttribs1dvNV`](../../docs/core_catalog/bindings/image.lm2#L37228):**

  ```lm2
  image\gpu\sdl\glVertexAttribs1dvNV(input_index input_count input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12133)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_731507ab5aec2c06).

- [`image\gpu\glVertexAttribs1fvNV`](../../docs/core_catalog/bindings/image.lm2#L37366)

  **Call shape [`glVertexAttribs1fvNV`](../../docs/core_catalog/bindings/image.lm2#L37366):**

  ```lm2
  image\gpu\sdl\glVertexAttribs1fvNV(input_index input_count input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12134)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_189485ec894ee3f8).

- [`image\gpu\glVertexAttribs1hvNV`](../../docs/core_catalog/bindings/image.lm2#L37414)

  **Call shape [`glVertexAttribs1hvNV`](../../docs/core_catalog/bindings/image.lm2#L37414):**

  ```lm2
  image\gpu\sdl\glVertexAttribs1hvNV(input_index input_n input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10627)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8dd9e0405efe654).

- [`image\gpu\glVertexAttribs1svNV`](../../docs/core_catalog/bindings/image.lm2#L37506)

  **Call shape [`glVertexAttribs1svNV`](../../docs/core_catalog/bindings/image.lm2#L37506):**

  ```lm2
  image\gpu\sdl\glVertexAttribs1svNV(input_index input_count input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12135)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5078cdcea7f3005a).

- [`image\gpu\glVertexAttribs2dvNV`](../../docs/core_catalog/bindings/image.lm2#L37235)

  **Call shape [`glVertexAttribs2dvNV`](../../docs/core_catalog/bindings/image.lm2#L37235):**

  ```lm2
  image\gpu\sdl\glVertexAttribs2dvNV(input_index input_count input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12136)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8081f206e25f3c8b).

- [`image\gpu\glVertexAttribs2fvNV`](../../docs/core_catalog/bindings/image.lm2#L37373)

  **Call shape [`glVertexAttribs2fvNV`](../../docs/core_catalog/bindings/image.lm2#L37373):**

  ```lm2
  image\gpu\sdl\glVertexAttribs2fvNV(input_index input_count input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12137)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b672b736875f6300).

- [`image\gpu\glVertexAttribs2hvNV`](../../docs/core_catalog/bindings/image.lm2#L37421)

  **Call shape [`glVertexAttribs2hvNV`](../../docs/core_catalog/bindings/image.lm2#L37421):**

  ```lm2
  image\gpu\sdl\glVertexAttribs2hvNV(input_index input_n input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10628)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9dc66c8ee63d6900).

- [`image\gpu\glVertexAttribs2svNV`](../../docs/core_catalog/bindings/image.lm2#L37513)

  **Call shape [`glVertexAttribs2svNV`](../../docs/core_catalog/bindings/image.lm2#L37513):**

  ```lm2
  image\gpu\sdl\glVertexAttribs2svNV(input_index input_count input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12138)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c8b034e10597b94f).

- [`image\gpu\glVertexAttribs3dvNV`](../../docs/core_catalog/bindings/image.lm2#L37242)

  **Call shape [`glVertexAttribs3dvNV`](../../docs/core_catalog/bindings/image.lm2#L37242):**

  ```lm2
  image\gpu\sdl\glVertexAttribs3dvNV(input_index input_count input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12139)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6026c2c5ea734c53).

- [`image\gpu\glVertexAttribs3fvNV`](../../docs/core_catalog/bindings/image.lm2#L37380)

  **Call shape [`glVertexAttribs3fvNV`](../../docs/core_catalog/bindings/image.lm2#L37380):**

  ```lm2
  image\gpu\sdl\glVertexAttribs3fvNV(input_index input_count input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12140)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c47a4630410b8ad6).

- [`image\gpu\glVertexAttribs3hvNV`](../../docs/core_catalog/bindings/image.lm2#L37428)

  **Call shape [`glVertexAttribs3hvNV`](../../docs/core_catalog/bindings/image.lm2#L37428):**

  ```lm2
  image\gpu\sdl\glVertexAttribs3hvNV(input_index input_n input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10629)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f18aeef3810fa8a).

- [`image\gpu\glVertexAttribs3svNV`](../../docs/core_catalog/bindings/image.lm2#L37520)

  **Call shape [`glVertexAttribs3svNV`](../../docs/core_catalog/bindings/image.lm2#L37520):**

  ```lm2
  image\gpu\sdl\glVertexAttribs3svNV(input_index input_count input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12141)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_05027bbf4979cc58).

- [`image\gpu\glVertexAttribs4dvNV`](../../docs/core_catalog/bindings/image.lm2#L37249)

  **Call shape [`glVertexAttribs4dvNV`](../../docs/core_catalog/bindings/image.lm2#L37249):**

  ```lm2
  image\gpu\sdl\glVertexAttribs4dvNV(input_index input_count input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12142)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f1a26f1b67dc52e).

- [`image\gpu\glVertexAttribs4fvNV`](../../docs/core_catalog/bindings/image.lm2#L37387)

  **Call shape [`glVertexAttribs4fvNV`](../../docs/core_catalog/bindings/image.lm2#L37387):**

  ```lm2
  image\gpu\sdl\glVertexAttribs4fvNV(input_index input_count input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12143)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_640863d373e3461e).

- [`image\gpu\glVertexAttribs4hvNV`](../../docs/core_catalog/bindings/image.lm2#L37435)

  **Call shape [`glVertexAttribs4hvNV`](../../docs/core_catalog/bindings/image.lm2#L37435):**

  ```lm2
  image\gpu\sdl\glVertexAttribs4hvNV(input_index input_n input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10630)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d2a694a3695dee46).

- [`image\gpu\glVertexAttribs4svNV`](../../docs/core_catalog/bindings/image.lm2#L37527)

  **Call shape [`glVertexAttribs4svNV`](../../docs/core_catalog/bindings/image.lm2#L37527):**

  ```lm2
  image\gpu\sdl\glVertexAttribs4svNV(input_index input_count input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12144)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6f094f71691d360).

- [`image\gpu\glVertexAttribs4ubvNV`](../../docs/core_catalog/bindings/image.lm2#L37627)

  **Call shape [`glVertexAttribs4ubvNV`](../../docs/core_catalog/bindings/image.lm2#L37627):**

  ```lm2
  image\gpu\sdl\glVertexAttribs4ubvNV(input_index input_count input_v)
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

  **Call shape [`glVertexBlendARB`](../../docs/core_catalog/bindings/image.lm2#L5487):**

  ```lm2
  image\gpu\sdl\glVertexBlendARB(input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4989)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa0c19e3591e8f02).

- [`image\gpu\glVertexBlendEnvfATI`](../../docs/core_catalog/bindings/image.lm2#L16519)

  **Call shape [`glVertexBlendEnvfATI`](../../docs/core_catalog/bindings/image.lm2#L16519):**

  ```lm2
  image\gpu\sdl\glVertexBlendEnvfATI(input_pname input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6763) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_34661806adb998f4).

- [`image\gpu\glVertexBlendEnviATI`](../../docs/core_catalog/bindings/image.lm2#L16987)

  **Call shape [`glVertexBlendEnviATI`](../../docs/core_catalog/bindings/image.lm2#L16987):**

  ```lm2
  image\gpu\sdl\glVertexBlendEnviATI(input_pname input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6762) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2de1400c05fa8f5d).

- [`image\gpu\glVertexP2ui`](../../docs/core_catalog/bindings/image.lm2#L21123)

  **Call shape [`glVertexP2ui`](../../docs/core_catalog/bindings/image.lm2#L21123):**

  ```lm2
  image\gpu\sdl\glVertexP2ui(input_type input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1896) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b4eddd21a2ff97b).

- [`image\gpu\glVertexP2uiv`](../../docs/core_catalog/bindings/image.lm2#L23919)

  **Call shape [`glVertexP2uiv`](../../docs/core_catalog/bindings/image.lm2#L23919):**

  ```lm2
  image\gpu\sdl\glVertexP2uiv(input_type input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1897) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90216a4ee68ed7a9).

- [`image\gpu\glVertexP3ui`](../../docs/core_catalog/bindings/image.lm2#L21129)

  **Call shape [`glVertexP3ui`](../../docs/core_catalog/bindings/image.lm2#L21129):**

  ```lm2
  image\gpu\sdl\glVertexP3ui(input_type input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1898) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24c7b060562e3229).

- [`image\gpu\glVertexP3uiv`](../../docs/core_catalog/bindings/image.lm2#L23925)

  **Call shape [`glVertexP3uiv`](../../docs/core_catalog/bindings/image.lm2#L23925):**

  ```lm2
  image\gpu\sdl\glVertexP3uiv(input_type input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1899) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55d949561b9aed67).

- [`image\gpu\glVertexP4ui`](../../docs/core_catalog/bindings/image.lm2#L21135)

  **Call shape [`glVertexP4ui`](../../docs/core_catalog/bindings/image.lm2#L21135):**

  ```lm2
  image\gpu\sdl\glVertexP4ui(input_type input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1900) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb47ef53ef2c8aca).

- [`image\gpu\glVertexP4uiv`](../../docs/core_catalog/bindings/image.lm2#L23931)

  **Call shape [`glVertexP4uiv`](../../docs/core_catalog/bindings/image.lm2#L23931):**

  ```lm2
  image\gpu\sdl\glVertexP4uiv(input_type input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1901) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_757b6baa13366a88).

- [`image\gpu\glVertexStream1dATI`](../../docs/core_catalog/bindings/image.lm2#L11581)

  **Call shape [`glVertexStream1dATI`](../../docs/core_catalog/bindings/image.lm2#L11581):**

  ```lm2
  image\gpu\sdl\glVertexStream1dATI(input_stream input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6725) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_147379ed564b9e2a).

- [`image\gpu\glVertexStream1dvATI`](../../docs/core_catalog/bindings/image.lm2#L23041)

  **Call shape [`glVertexStream1dvATI`](../../docs/core_catalog/bindings/image.lm2#L23041):**

  ```lm2
  image\gpu\sdl\glVertexStream1dvATI(input_stream input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6726) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33a330b7fc8baa10).

- [`image\gpu\glVertexStream1fATI`](../../docs/core_catalog/bindings/image.lm2#L16571)

  **Call shape [`glVertexStream1fATI`](../../docs/core_catalog/bindings/image.lm2#L16571):**

  ```lm2
  image\gpu\sdl\glVertexStream1fATI(input_stream input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6723) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e2a14f757f633ce).

- [`image\gpu\glVertexStream1fvATI`](../../docs/core_catalog/bindings/image.lm2#L23372)

  **Call shape [`glVertexStream1fvATI`](../../docs/core_catalog/bindings/image.lm2#L23372):**

  ```lm2
  image\gpu\sdl\glVertexStream1fvATI(input_stream input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6724) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e6b633b01f47565).

- [`image\gpu\glVertexStream1iATI`](../../docs/core_catalog/bindings/image.lm2#L17072)

  **Call shape [`glVertexStream1iATI`](../../docs/core_catalog/bindings/image.lm2#L17072):**

  ```lm2
  image\gpu\sdl\glVertexStream1iATI(input_stream input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6721) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cac00abe8f15849e).

- [`image\gpu\glVertexStream1ivATI`](../../docs/core_catalog/bindings/image.lm2#L23560)

  **Call shape [`glVertexStream1ivATI`](../../docs/core_catalog/bindings/image.lm2#L23560):**

  ```lm2
  image\gpu\sdl\glVertexStream1ivATI(input_stream input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6722) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee8a051c7bddf0bc).

- [`image\gpu\glVertexStream1sATI`](../../docs/core_catalog/bindings/image.lm2#L19138)

  **Call shape [`glVertexStream1sATI`](../../docs/core_catalog/bindings/image.lm2#L19138):**

  ```lm2
  image\gpu\sdl\glVertexStream1sATI(input_stream input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6719) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_caaefbb2fe393bc0).

- [`image\gpu\glVertexStream1svATI`](../../docs/core_catalog/bindings/image.lm2#L23688)

  **Call shape [`glVertexStream1svATI`](../../docs/core_catalog/bindings/image.lm2#L23688):**

  ```lm2
  image\gpu\sdl\glVertexStream1svATI(input_stream input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6720) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d368c64f8b7494f).

- [`image\gpu\glVertexStream2dATI`](../../docs/core_catalog/bindings/image.lm2#L11612)

  **Call shape [`glVertexStream2dATI`](../../docs/core_catalog/bindings/image.lm2#L11612):**

  ```lm2
  image\gpu\sdl\glVertexStream2dATI(input_stream input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6733) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0f99e3718a1e8431).

- [`image\gpu\glVertexStream2dvATI`](../../docs/core_catalog/bindings/image.lm2#L23047)

  **Call shape [`glVertexStream2dvATI`](../../docs/core_catalog/bindings/image.lm2#L23047):**

  ```lm2
  image\gpu\sdl\glVertexStream2dvATI(input_stream input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6734) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ae559a4200e9355).

- [`image\gpu\glVertexStream2fATI`](../../docs/core_catalog/bindings/image.lm2#L16602)

  **Call shape [`glVertexStream2fATI`](../../docs/core_catalog/bindings/image.lm2#L16602):**

  ```lm2
  image\gpu\sdl\glVertexStream2fATI(input_stream input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6731) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8cb17afa71ca1615).

- [`image\gpu\glVertexStream2fvATI`](../../docs/core_catalog/bindings/image.lm2#L23378)

  **Call shape [`glVertexStream2fvATI`](../../docs/core_catalog/bindings/image.lm2#L23378):**

  ```lm2
  image\gpu\sdl\glVertexStream2fvATI(input_stream input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6732) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d9ae84d12280ab14).

- [`image\gpu\glVertexStream2iATI`](../../docs/core_catalog/bindings/image.lm2#L17641)

  **Call shape [`glVertexStream2iATI`](../../docs/core_catalog/bindings/image.lm2#L17641):**

  ```lm2
  image\gpu\sdl\glVertexStream2iATI(input_stream input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6729) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ca21d2edac77673).

- [`image\gpu\glVertexStream2ivATI`](../../docs/core_catalog/bindings/image.lm2#L23566)

  **Call shape [`glVertexStream2ivATI`](../../docs/core_catalog/bindings/image.lm2#L23566):**

  ```lm2
  image\gpu\sdl\glVertexStream2ivATI(input_stream input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6730) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd2bff65b2b0850f).

- [`image\gpu\glVertexStream2sATI`](../../docs/core_catalog/bindings/image.lm2#L19169)

  **Call shape [`glVertexStream2sATI`](../../docs/core_catalog/bindings/image.lm2#L19169):**

  ```lm2
  image\gpu\sdl\glVertexStream2sATI(input_stream input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6727) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3798cbe151621a76).

- [`image\gpu\glVertexStream2svATI`](../../docs/core_catalog/bindings/image.lm2#L23694)

  **Call shape [`glVertexStream2svATI`](../../docs/core_catalog/bindings/image.lm2#L23694):**

  ```lm2
  image\gpu\sdl\glVertexStream2svATI(input_stream input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6728) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b489a149ba1c4791).

- [`image\gpu\glVertexStream3dATI`](../../docs/core_catalog/bindings/image.lm2#L11686)

  **Call shape [`glVertexStream3dATI`](../../docs/core_catalog/bindings/image.lm2#L11686):**

  ```lm2
  image\gpu\sdl\glVertexStream3dATI(input_stream input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6741) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4a627b7e36bba0fa).

- [`image\gpu\glVertexStream3dvATI`](../../docs/core_catalog/bindings/image.lm2#L23053)

  **Call shape [`glVertexStream3dvATI`](../../docs/core_catalog/bindings/image.lm2#L23053):**

  ```lm2
  image\gpu\sdl\glVertexStream3dvATI(input_stream input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6742) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_96b3a13459312cc9).

- [`image\gpu\glVertexStream3fATI`](../../docs/core_catalog/bindings/image.lm2#L16676)

  **Call shape [`glVertexStream3fATI`](../../docs/core_catalog/bindings/image.lm2#L16676):**

  ```lm2
  image\gpu\sdl\glVertexStream3fATI(input_stream input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6739) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b36f04cdccff4cd9).

- [`image\gpu\glVertexStream3fvATI`](../../docs/core_catalog/bindings/image.lm2#L23384)

  **Call shape [`glVertexStream3fvATI`](../../docs/core_catalog/bindings/image.lm2#L23384):**

  ```lm2
  image\gpu\sdl\glVertexStream3fvATI(input_stream input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6740) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e08af9983575b798).

- [`image\gpu\glVertexStream3iATI`](../../docs/core_catalog/bindings/image.lm2#L17692)

  **Call shape [`glVertexStream3iATI`](../../docs/core_catalog/bindings/image.lm2#L17692):**

  ```lm2
  image\gpu\sdl\glVertexStream3iATI(input_stream input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6737) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df173f396283bdf4).

- [`image\gpu\glVertexStream3ivATI`](../../docs/core_catalog/bindings/image.lm2#L23572)

  **Call shape [`glVertexStream3ivATI`](../../docs/core_catalog/bindings/image.lm2#L23572):**

  ```lm2
  image\gpu\sdl\glVertexStream3ivATI(input_stream input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6738) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cedfabbe04915480).

- [`image\gpu\glVertexStream3sATI`](../../docs/core_catalog/bindings/image.lm2#L19220)

  **Call shape [`glVertexStream3sATI`](../../docs/core_catalog/bindings/image.lm2#L19220):**

  ```lm2
  image\gpu\sdl\glVertexStream3sATI(input_stream input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6735) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c6877ee6f9f6b7e7).

- [`image\gpu\glVertexStream3svATI`](../../docs/core_catalog/bindings/image.lm2#L23700)

  **Call shape [`glVertexStream3svATI`](../../docs/core_catalog/bindings/image.lm2#L23700):**

  ```lm2
  image\gpu\sdl\glVertexStream3svATI(input_stream input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6736) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_13874c8a46378746).

- [`image\gpu\glVertexStream4dATI`](../../docs/core_catalog/bindings/image.lm2#L11744)

  **Call shape [`glVertexStream4dATI`](../../docs/core_catalog/bindings/image.lm2#L11744):**

  ```lm2
  image\gpu\sdl\glVertexStream4dATI(input_stream input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6749) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e4d550562ab4cdf7).

- [`image\gpu\glVertexStream4dvATI`](../../docs/core_catalog/bindings/image.lm2#L23059)

  **Call shape [`glVertexStream4dvATI`](../../docs/core_catalog/bindings/image.lm2#L23059):**

  ```lm2
  image\gpu\sdl\glVertexStream4dvATI(input_stream input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6750) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21cfd27b4fa264d7).

- [`image\gpu\glVertexStream4fATI`](../../docs/core_catalog/bindings/image.lm2#L16734)

  **Call shape [`glVertexStream4fATI`](../../docs/core_catalog/bindings/image.lm2#L16734):**

  ```lm2
  image\gpu\sdl\glVertexStream4fATI(input_stream input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6747) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3935f039a2748d29).

- [`image\gpu\glVertexStream4fvATI`](../../docs/core_catalog/bindings/image.lm2#L23390)

  **Call shape [`glVertexStream4fvATI`](../../docs/core_catalog/bindings/image.lm2#L23390):**

  ```lm2
  image\gpu\sdl\glVertexStream4fvATI(input_stream input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6748) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43e76d193b13b55d).

- [`image\gpu\glVertexStream4iATI`](../../docs/core_catalog/bindings/image.lm2#L17750)

  **Call shape [`glVertexStream4iATI`](../../docs/core_catalog/bindings/image.lm2#L17750):**

  ```lm2
  image\gpu\sdl\glVertexStream4iATI(input_stream input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6745) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c31aae4eba97cf8).

- [`image\gpu\glVertexStream4ivATI`](../../docs/core_catalog/bindings/image.lm2#L23578)

  **Call shape [`glVertexStream4ivATI`](../../docs/core_catalog/bindings/image.lm2#L23578):**

  ```lm2
  image\gpu\sdl\glVertexStream4ivATI(input_stream input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6746) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4992637ed9259b77).

- [`image\gpu\glVertexStream4sATI`](../../docs/core_catalog/bindings/image.lm2#L19261)

  **Call shape [`glVertexStream4sATI`](../../docs/core_catalog/bindings/image.lm2#L19261):**

  ```lm2
  image\gpu\sdl\glVertexStream4sATI(input_stream input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6743) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7cc63dfd99e3f7a5).

- [`image\gpu\glVertexStream4svATI`](../../docs/core_catalog/bindings/image.lm2#L23706)

  **Call shape [`glVertexStream4svATI`](../../docs/core_catalog/bindings/image.lm2#L23706):**

  ```lm2
  image\gpu\sdl\glVertexStream4svATI(input_stream input_coords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6744) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5832738092d79560).

- [`image\gpu\glVertexWeightfEXT`](../../docs/core_catalog/bindings/image.lm2#L5066)

  **Call shape [`glVertexWeightfEXT`](../../docs/core_catalog/bindings/image.lm2#L5066):**

  ```lm2
  image\gpu\sdl\glVertexWeightfEXT(input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9349)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_62adaad5a4a17d18).

- [`image\gpu\glVertexWeightfvEXT`](../../docs/core_catalog/bindings/image.lm2#L8760)

  **Call shape [`glVertexWeightfvEXT`](../../docs/core_catalog/bindings/image.lm2#L8760):**

  ```lm2
  image\gpu\sdl\glVertexWeightfvEXT(input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9350)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2da92da8ed474c25).

- [`image\gpu\glVertexWeighthNV`](../../docs/core_catalog/bindings/image.lm2#L5356)

  **Call shape [`glVertexWeighthNV`](../../docs/core_catalog/bindings/image.lm2#L5356):**

  ```lm2
  image\gpu\sdl\glVertexWeighthNV(input_weight)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10617)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f384793963be938).

- [`image\gpu\glVertexWeighthvNV`](../../docs/core_catalog/bindings/image.lm2#L8838)

  **Call shape [`glVertexWeighthvNV`](../../docs/core_catalog/bindings/image.lm2#L8838):**

  ```lm2
  image\gpu\sdl\glVertexWeighthvNV(input_weight)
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

  **Call shape [`glWeightbvARB`](../../docs/core_catalog/bindings/image.lm2#L26408):**

  ```lm2
  image\gpu\sdl\glWeightbvARB(input_size input_weights)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4980)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a06cc3a4884f19b2).

- [`image\gpu\glWeightdvARB`](../../docs/core_catalog/bindings/image.lm2#L26488)

  **Call shape [`glWeightdvARB`](../../docs/core_catalog/bindings/image.lm2#L26488):**

  ```lm2
  image\gpu\sdl\glWeightdvARB(input_size input_weights)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4984)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6ab724c0ec9c7fa).

- [`image\gpu\glWeightfvARB`](../../docs/core_catalog/bindings/image.lm2#L26514)

  **Call shape [`glWeightfvARB`](../../docs/core_catalog/bindings/image.lm2#L26514):**

  ```lm2
  image\gpu\sdl\glWeightfvARB(input_size input_weights)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4983)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c4cfbe2a8548b77).

- [`image\gpu\glWeightivARB`](../../docs/core_catalog/bindings/image.lm2#L26526)

  **Call shape [`glWeightivARB`](../../docs/core_catalog/bindings/image.lm2#L26526):**

  ```lm2
  image\gpu\sdl\glWeightivARB(input_size input_weights)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4982)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1df52a9252740aad).

- [`image\gpu\glWeightsvARB`](../../docs/core_catalog/bindings/image.lm2#L26538)

  **Call shape [`glWeightsvARB`](../../docs/core_catalog/bindings/image.lm2#L26538):**

  ```lm2
  image\gpu\sdl\glWeightsvARB(input_size input_weights)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4981)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ced34690980e8a8).

- [`image\gpu\glWeightubvARB`](../../docs/core_catalog/bindings/image.lm2#L26561)

  **Call shape [`glWeightubvARB`](../../docs/core_catalog/bindings/image.lm2#L26561):**

  ```lm2
  image\gpu\sdl\glWeightubvARB(input_size input_weights)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4985)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ac4e2f719fcc10dd).

- [`image\gpu\glWeightuivARB`](../../docs/core_catalog/bindings/image.lm2#L26584)

  **Call shape [`glWeightuivARB`](../../docs/core_catalog/bindings/image.lm2#L26584):**

  ```lm2
  image\gpu\sdl\glWeightuivARB(input_size input_weights)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4987)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_310273224d865d99).

- [`image\gpu\glWeightusvARB`](../../docs/core_catalog/bindings/image.lm2#L26607)

  **Call shape [`glWeightusvARB`](../../docs/core_catalog/bindings/image.lm2#L26607):**

  ```lm2
  image\gpu\sdl\glWeightusvARB(input_size input_weights)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4986)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f23ac9ae27c0dd6).

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
