# Textures, images and samplers — 3

Textures, images and samplers — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L56595) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2707) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-textures"></a>
## Textures, images and samplers

A texture describes image dimensions and format; a sampler controls reading, filtering and boundary handling. Allocate storage, upload pixels, configure the required mip levels and bind the resource to its consuming stage.

<a id="family-textures-lifetime"></a>
### Creation, dimensions and storage

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `smg` | Sokol sampler previously obtained through sg_alloc_sampler; sg_init_sampler initializes it from desc. |
| `texture`, `img`, `smp`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `width`, `height`, `depth`, `layers`, `levels`, `samples`, `fixedSampleLocations`, `fixedsamplelocations` | Texture dimensions, layers and mip levels. level/lod selects a level; samples is the multisample count, and fixedSampleLocations controls sample positions. SDL depth_or_layer_count is 3D depth or array-layer count. |
| `internalformat`, `internalFormat` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `desc`, `flags` | Texture/sampler description, storage usage and allowed access. |
| `memory`, `offset` | External memory object with byte offset, or an existing native image/surface. |

- [`image\gpu\glTextureStorage1D`](../../docs/core_catalog/bindings/image.lm2#L41041)

  **Call shape [`glTextureStorage1D`](../../docs/core_catalog/bindings/image.lm2#L41041):**

  ```lm2
  image\gpu\sdl\glTextureStorage1D(input_texture input_levels input_internalformat input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3064) · [glTexStorage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a49067dc1ad50c47).

  **Further reading:** [DevDocs: glTextureStorage1D](https://devdocs.io/opengl~4/gltexstorage1d.xhtml#glTextureStorage1D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L34357)

  **Call shape [`glTextureStorage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L34357):**

  ```lm2
  image\gpu\sdl\glTextureStorage1DEXT(input_texture input_target input_levels input_internalformat input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7596) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c4ddb41512068800).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage2D`](../../docs/core_catalog/bindings/image.lm2#L41087)

  **Call shape [`glTextureStorage2D`](../../docs/core_catalog/bindings/image.lm2#L41087):**

  ```lm2
  image\gpu\sdl\glTextureStorage2D(input_texture input_levels input_internalformat input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3065) · [glTexStorage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5fa120261c568fdc).

  **Further reading:** [DevDocs: glTextureStorage2D](https://devdocs.io/opengl~4/gltexstorage2d.xhtml#glTextureStorage2D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L34377)

  **Call shape [`glTextureStorage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L34377):**

  ```lm2
  image\gpu\sdl\glTextureStorage2DEXT(input_texture input_target input_levels input_internalformat input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7597) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee300f0c4d16cb2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L41110)

  **Call shape [`glTextureStorage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L41110):**

  ```lm2
  image\gpu\sdl\glTextureStorage2DMultisample(input_texture input_samples input_internalformat input_width input_height input_fixedsamplelocations)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3067) · [glTexStorage2DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage2DMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8f0931bd0eb2f01).

  **Further reading:** [DevDocs: glTextureStorage2DMultisample](https://devdocs.io/opengl~4/gltexstorage2dmultisample.xhtml#glTextureStorage2DMultisample) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L34399)

  **Call shape [`glTextureStorage2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L34399):**

  ```lm2
  image\gpu\sdl\glTextureStorage2DMultisampleEXT(input_texture input_target input_samples input_internalformat input_width input_height input_fixedsamplelocations)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7599) · [gl.xml:25456](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25456)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b65c34763b513b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage3D`](../../docs/core_catalog/bindings/image.lm2#L41155)

  **Call shape [`glTextureStorage3D`](../../docs/core_catalog/bindings/image.lm2#L41155):**

  ```lm2
  image\gpu\sdl\glTextureStorage3D(input_texture input_levels input_internalformat input_width input_height input_depth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3066) · [glTexStorage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14cb2c6906b66861).

  **Further reading:** [DevDocs: glTextureStorage3D](https://devdocs.io/opengl~4/gltexstorage3d.xhtml#glTextureStorage3D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L34421)

  **Call shape [`glTextureStorage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L34421):**

  ```lm2
  image\gpu\sdl\glTextureStorage3DEXT(input_texture input_target input_levels input_internalformat input_width input_height input_depth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7598) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_244b78ac088e02ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L41180)

  **Call shape [`glTextureStorage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L41180):**

  ```lm2
  image\gpu\sdl\glTextureStorage3DMultisample(input_texture input_samples input_internalformat input_width input_height input_depth input_fixedsamplelocations)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3068) · [glTexStorage3DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3DMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc8e671850650568).

  **Further reading:** [DevDocs: glTextureStorage3DMultisample](https://devdocs.io/opengl~4/gltexstorage3dmultisample.xhtml#glTextureStorage3DMultisample) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L34445)

  **Call shape [`glTextureStorage3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L34445):**

  ```lm2
  image\gpu\sdl\glTextureStorage3DMultisampleEXT(input_texture input_target input_samples input_internalformat input_width input_height input_depth input_fixedsamplelocations)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7600) · [gl.xml:25495](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25495)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3e15853b3fc7097c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorageMem1DEXT`](../../docs/core_catalog/bindings/image.lm2#L41272)

  **Call shape [`glTextureStorageMem1DEXT`](../../docs/core_catalog/bindings/image.lm2#L41272):**

  ```lm2
  image\gpu\sdl\glTextureStorageMem1DEXT(input_texture input_levels input_internalFormat input_width input_memory input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8092) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce3099a4527088ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorageMem2DEXT`](../../docs/core_catalog/bindings/image.lm2#L41252)

  **Call shape [`glTextureStorageMem2DEXT`](../../docs/core_catalog/bindings/image.lm2#L41252):**

  ```lm2
  image\gpu\sdl\glTextureStorageMem2DEXT(input_texture input_levels input_internalFormat input_width input_height input_memory input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8086) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28ff63d491eb7562).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L41134)

  **Call shape [`glTextureStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L41134):**

  ```lm2
  image\gpu\sdl\glTextureStorageMem2DMultisampleEXT(input_texture input_samples input_internalFormat input_width input_height input_fixedSampleLocations input_memory input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8087) · [gl.xml:25525](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25525)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d62abb6dfa20ba7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorageMem3DEXT`](../../docs/core_catalog/bindings/image.lm2#L41230)

  **Call shape [`glTextureStorageMem3DEXT`](../../docs/core_catalog/bindings/image.lm2#L41230):**

  ```lm2
  image\gpu\sdl\glTextureStorageMem3DEXT(input_texture input_levels input_internalFormat input_width input_height input_depth input_memory input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8088) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e6382b4dd43a5736).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L41206)

  **Call shape [`glTextureStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L41206):**

  ```lm2
  image\gpu\sdl\glTextureStorageMem3DMultisampleEXT(input_texture input_samples input_internalFormat input_width input_height input_depth input_fixedSampleLocations input_memory input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8089) · [gl.xml:25547](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25547)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3abe885e6df743a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorageSparseAMD`](../../docs/core_catalog/bindings/image.lm2#L33036)

  **Call shape [`glTextureStorageSparseAMD`](../../docs/core_catalog/bindings/image.lm2#L33036):**

  ```lm2
  image\gpu\sdl\glTextureStorageSparseAMD(input_texture input_target input_internalFormat input_width input_height input_depth input_layers input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6055) · [gl.xml:25559](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25559)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_50bc7dd6092abd58).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sg_alloc_image`](../../docs/core_catalog/bindings/image.lm2#L59241)

  **Call shape [`sg_alloc_image`](../../docs/core_catalog/bindings/image.lm2#L59241):**

  ```lm2
  image\gpu\sokol\sg_alloc_image()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gfx.h:28922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28922)

  Source: [sokol_gfx.h:6392](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6392)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8c88be59670521a9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_alloc_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6392)

- [`image\gpu\sg_alloc_sampler`](../../docs/core_catalog/bindings/image.lm2#L59273)

  **Call shape [`sg_alloc_sampler`](../../docs/core_catalog/bindings/image.lm2#L59273):**

  ```lm2
  image\gpu\sokol\sg_alloc_sampler()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gfx.h:28929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28929)

  Source: [sokol_gfx.h:6393](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6393)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7a597791f21655cb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_alloc_sampler](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6393)

- [`image\gpu\sg_dealloc_image`](../../docs/core_catalog/bindings/image.lm2#L60870)

  **Call shape [`sg_dealloc_image`](../../docs/core_catalog/bindings/image.lm2#L60870):**

  ```lm2
  image\gpu\sokol\sg_dealloc_image(input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:28970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28970)

  Source: [sokol_gfx.h:6398](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6398)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e64146c6302a9b9b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_dealloc_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6398)

- [`image\gpu\sg_dealloc_sampler`](../../docs/core_catalog/bindings/image.lm2#L61242)

  **Call shape [`sg_dealloc_sampler`](../../docs/core_catalog/bindings/image.lm2#L61242):**

  ```lm2
  image\gpu\sokol\sg_dealloc_sampler(input_smp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:28983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28983)

  Source: [sokol_gfx.h:6399](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6399)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3c36098b6bbc2f48).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_dealloc_sampler](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6399)

- [`image\gpu\sg_destroy_image`](../../docs/core_catalog/bindings/image.lm2#L60875)

  **Call shape [`sg_destroy_image`](../../docs/core_catalog/bindings/image.lm2#L60875):**

  ```lm2
  image\gpu\sokol\sg_destroy_image(input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29441)

  Source: [sokol_gfx.h:6304](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6304)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_798d598ceb158854).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_destroy_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6304)

- [`image\gpu\sg_destroy_sampler`](../../docs/core_catalog/bindings/image.lm2#L61247)

  **Call shape [`sg_destroy_sampler`](../../docs/core_catalog/bindings/image.lm2#L61247):**

  ```lm2
  image\gpu\sokol\sg_destroy_sampler(input_smp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29457)

  Source: [sokol_gfx.h:6305](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6305)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e462f309b0f61cec).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_destroy_sampler](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6305)

- [`image\gpu\sg_fail_image`](../../docs/core_catalog/bindings/image.lm2#L60880)

  **Call shape [`sg_fail_image`](../../docs/core_catalog/bindings/image.lm2#L60880):**

  ```lm2
  image\gpu\sokol\sg_fail_image(input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29228)

  Source: [sokol_gfx.h:6416](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6416)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1b26ca9499806324).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_fail_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6416)

- [`image\gpu\sg_fail_sampler`](../../docs/core_catalog/bindings/image.lm2#L61252)

  **Call shape [`sg_fail_sampler`](../../docs/core_catalog/bindings/image.lm2#L61252):**

  ```lm2
  image\gpu\sokol\sg_fail_sampler(input_smp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29241)

  Source: [sokol_gfx.h:6417](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6417)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c8deac8957defbb8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_fail_sampler](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6417)

- [`image\gpu\sg_init_image`](../../docs/core_catalog/bindings/image.lm2#L58542)

  **Call shape [`sg_init_image`](../../docs/core_catalog/bindings/image.lm2#L58542):**

  ```lm2
  image\gpu\sokol\sg_init_image(input_img input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29051)

  Source: [sokol_gfx.h:6404](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6404)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_bf8bf5c38ced686b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_init_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6404)

- [`image\gpu\sg_init_sampler`](../../docs/core_catalog/bindings/image.lm2#L58594)

  **Call shape [`sg_init_sampler`](../../docs/core_catalog/bindings/image.lm2#L58594):**

  ```lm2
  image\gpu\sokol\sg_init_sampler(input_smg input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29067)

  Source: [sokol_gfx.h:6405](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6405)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_acf346912ad5c88d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_init_sampler](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6405)

- [`image\gpu\sg_make_image`](../../docs/core_catalog/bindings/image.lm2#L59795)

  **Call shape [`sg_make_image`](../../docs/core_catalog/bindings/image.lm2#L59795):**

  ```lm2
  image\gpu\sokol\sg_make_image(input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29350)

  Source: [sokol_gfx.h:6298](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6298)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_cce7d56c35ad349b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_make_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6298)

- [`image\gpu\sg_make_sampler`](../../docs/core_catalog/bindings/image.lm2#L59853)

  **Call shape [`sg_make_sampler`](../../docs/core_catalog/bindings/image.lm2#L59853):**

  ```lm2
  image\gpu\sokol\sg_make_sampler(input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29365)

  Source: [sokol_gfx.h:6299](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6299)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_cbc97fa46b0773bf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_make_sampler](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6299)

- [`image\gpu\sg_uninit_image`](../../docs/core_catalog/bindings/image.lm2#L60890)

  **Call shape [`sg_uninit_image`](../../docs/core_catalog/bindings/image.lm2#L60890):**

  ```lm2
  image\gpu\sokol\sg_uninit_image(input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29145)

  Source: [sokol_gfx.h:6410](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6410)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_55480fb33cc4b4a7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_uninit_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6410)

- [`image\gpu\sg_uninit_sampler`](../../docs/core_catalog/bindings/image.lm2#L61257)

  **Call shape [`sg_uninit_sampler`](../../docs/core_catalog/bindings/image.lm2#L61257):**

  ```lm2
  image\gpu\sokol\sg_uninit_sampler(input_smp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29159)

  Source: [sokol_gfx.h:6411](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6411)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_bf5c4c73be54a675).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_uninit_sampler](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6411)

<a id="family-textures-pixels"></a>
### Pixel transfer and reading

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `desc` | Sokol copy/write description: source/destination resources, image region and data layout. |
| `texture`, `img`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `xoffset`, `yoffset`, `zoffset`, `width`, `height`, `depth` | Region origin and dimensions in pixels or texels. src/dst refer to source and destination images; 3D regions also have depth. |
| `format`, `type` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `pixels` | Pixel storage: input to Upload/Image/SubImage and output of Get/Read. With a pixel-buffer object bound, the pointer can specify a buffer offset. |
| `level` | Mip level, layer or cubemap face; sourceBaseLevel/sourceLevelCount selects a mip-level range. |

- [`image\gpu\glTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L39035)

  **Call shape [`glTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L39035):**

  ```lm2
  image\gpu\sdl\glTextureSubImage1D(input_texture input_level input_xoffset input_width input_format input_type input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3069) · [glTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_238befc4d7da98df).

  **Further reading:** [DevDocs: glTextureSubImage1D](https://devdocs.io/opengl~4/gltexsubimage1d.xhtml#glTextureSubImage1D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L34125)

  **Call shape [`glTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L34125):**

  ```lm2
  image\gpu\sdl\glTextureSubImage1DEXT(input_texture input_target input_level input_xoffset input_width input_format input_type input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7378) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc5e2d2997732484).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L38977)

  **Call shape [`glTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L38977):**

  ```lm2
  image\gpu\sdl\glTextureSubImage2D(input_texture input_level input_xoffset input_yoffset input_width input_height input_format input_type input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3070) · [glTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2bec1fa1a94467e).

  **Further reading:** [DevDocs: glTextureSubImage2D](https://devdocs.io/opengl~4/gltexsubimage2d.xhtml#glTextureSubImage2D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L34073)

  **Call shape [`glTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L34073):**

  ```lm2
  image\gpu\sdl\glTextureSubImage2DEXT(input_texture input_target input_level input_xoffset input_yoffset input_width input_height input_format input_type input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7379) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b4531bd815a6bc28).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L38836)

  **Call shape [`glTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L38836):**

  ```lm2
  image\gpu\sdl\glTextureSubImage3D(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3071) · [glTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cf682fa7f4514273).

  **Further reading:** [DevDocs: glTextureSubImage3D](https://devdocs.io/opengl~4/gltexsubimage3d.xhtml#glTextureSubImage3D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L33914)

  **Call shape [`glTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L33914):**

  ```lm2
  image\gpu\sdl\glTextureSubImage3DEXT(input_texture input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7390) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad69710383329f3a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sg_copy_buffer_to_image`](../../docs/core_catalog/bindings/image.lm2#L59766)

  **Call shape [`sg_copy_buffer_to_image`](../../docs/core_catalog/bindings/image.lm2#L59766):**

  ```lm2
  image\gpu\sokol\sg_copy_buffer_to_image(input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:30031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30031)

  Source: [sokol_gfx.h:6335](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6335)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c78ffec26a83a3f8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_copy_buffer_to_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6335)

- [`image\gpu\sg_copy_image_to_image`](../../docs/core_catalog/bindings/image.lm2#L59775)

  **Call shape [`sg_copy_image_to_image`](../../docs/core_catalog/bindings/image.lm2#L59775):**

  ```lm2
  image\gpu\sokol\sg_copy_image_to_image(input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:30067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30067)

  Source: [sokol_gfx.h:6336](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6336)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9ae0a1c3111dc8ee).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_copy_image_to_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6336)

- [`image\gpu\sg_seal_image`](../../docs/core_catalog/bindings/image.lm2#L60885)

  **Call shape [`sg_seal_image`](../../docs/core_catalog/bindings/image.lm2#L60885):**

  ```lm2
  image\gpu\sokol\sg_seal_image(input_img)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29987)

  Source: [sokol_gfx.h:6333](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6333)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1f2fd7aa907fe1c5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_seal_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6333)

- [`image\gpu\sg_write_image_transient`](../../docs/core_catalog/bindings/image.lm2#L59934)

  **Call shape [`sg_write_image_transient`](../../docs/core_catalog/bindings/image.lm2#L59934):**

  ```lm2
  image\gpu\sokol\sg_write_image_transient(input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29903)

  Source: [sokol_gfx.h:6329](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6329)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3697aeb466c2e525).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_write_image_transient](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6329)

- [`image\gpu\sg_write_image_unsealed`](../../docs/core_catalog/bindings/image.lm2#L59939)

  **Call shape [`sg_write_image_unsealed`](../../docs/core_catalog/bindings/image.lm2#L59939):**

  ```lm2
  image\gpu\sokol\sg_write_image_unsealed(input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29952)

  Source: [sokol_gfx.h:6331](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6331)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5682a9234617a733).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_write_image_unsealed](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6331)

<a id="family-textures-sampling"></a>
### Samplers, filtering and parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `pname`, `param`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |

- [`image\gpu\glTextureParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L33338)

  **Call shape [`glTextureParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L33338):**

  ```lm2
  image\gpu\sdl\glTextureParameterIivEXT(input_texture input_target input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7491) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73f632c85379eb00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L36954)

  **Call shape [`glTextureParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L36954):**

  ```lm2
  image\gpu\sdl\glTextureParameterIuiv(input_texture input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3082) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ddb8099dd7330a88).

  **Further reading:** [DevDocs: glTextureParameterIuiv](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTextureParameterIuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L33362)

  **Call shape [`glTextureParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L33362):**

  ```lm2
  image\gpu\sdl\glTextureParameterIuivEXT(input_texture input_target input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7492) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a5e192bc1902db8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterf`](../../docs/core_catalog/bindings/image.lm2#L33422)

  **Call shape [`glTextureParameterf`](../../docs/core_catalog/bindings/image.lm2#L33422):**

  ```lm2
  image\gpu\sdl\glTextureParameterf(input_texture input_pname input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3078) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98060faf93e8e81c).

  **Further reading:** [DevDocs: glTextureParameterf](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTextureParameterf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L32996)

  **Call shape [`glTextureParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L32996):**

  ```lm2
  image\gpu\sdl\glTextureParameterfEXT(input_texture input_target input_pname input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7372) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_254d160454d5ae87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterfv`](../../docs/core_catalog/bindings/image.lm2#L36745)

  **Call shape [`glTextureParameterfv`](../../docs/core_catalog/bindings/image.lm2#L36745):**

  ```lm2
  image\gpu\sdl\glTextureParameterfv(input_texture input_pname input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3079) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8a046e2eb8223061).

  **Further reading:** [DevDocs: glTextureParameterfv](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTextureParameterfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L33322)

  **Call shape [`glTextureParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L33322):**

  ```lm2
  image\gpu\sdl\glTextureParameterfvEXT(input_texture input_target input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7373) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a83c529014e2891a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameteri`](../../docs/core_catalog/bindings/image.lm2#L33555)

  **Call shape [`glTextureParameteri`](../../docs/core_catalog/bindings/image.lm2#L33555):**

  ```lm2
  image\gpu\sdl\glTextureParameteri(input_texture input_pname input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3080) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c18d3d6875742974).

  **Further reading:** [DevDocs: glTextureParameteri](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTextureParameteri) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L33012)

  **Call shape [`glTextureParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L33012):**

  ```lm2
  image\gpu\sdl\glTextureParameteriEXT(input_texture input_target input_pname input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7374) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f0ef095d9325bab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameteriv`](../../docs/core_catalog/bindings/image.lm2#L36872)

  **Call shape [`glTextureParameteriv`](../../docs/core_catalog/bindings/image.lm2#L36872):**

  ```lm2
  image\gpu\sdl\glTextureParameteriv(input_texture input_pname input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3083) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2db7bd4fd8ec7049).

  **Further reading:** [DevDocs: glTextureParameteriv](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTextureParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L33346)

  **Call shape [`glTextureParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L33346):**

  ```lm2
  image\gpu\sdl\glTextureParameterivEXT(input_texture input_target input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7375) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b2bf296c859957ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-binding"></a>
### Texture bindings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `smp` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `tex_view` | Texture view bound to the current Sokol slot. |

- [`image\gpu\sgl_disable_texture`](../../docs/core_catalog/bindings/image.lm2#L59510)

  **Call shape [`sgl_disable_texture`](../../docs/core_catalog/bindings/image.lm2#L59510):**

  ```lm2
  image\gpu\sokol\sgl_disable_texture()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gl.h:3957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3957)

  Source: [sokol_gl.h:868](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L868)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_79db40655edb8ff9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_disable_texture](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L868)

- [`image\gpu\sgl_enable_texture`](../../docs/core_catalog/bindings/image.lm2#L59521)

  **Call shape [`sgl_enable_texture`](../../docs/core_catalog/bindings/image.lm2#L59521):**

  ```lm2
  image\gpu\sokol\sgl_enable_texture()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gl.h:3947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3947)

  Source: [sokol_gl.h:867](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L867)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4c60d2dc2d5237eb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_enable_texture](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L867)

- [`image\gpu\sgl_texture`](../../docs/core_catalog/bindings/image.lm2#L58627)

  **Call shape [`sgl_texture`](../../docs/core_catalog/bindings/image.lm2#L58627):**

  ```lm2
  image\gpu\sokol\sgl_texture(input_tex_view input_smp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gl.h:3967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3967)

  Source: [sokol_gl.h:869](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L869)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_63736a25f4896659).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_texture](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L869)

<a id="family-textures-coordinates"></a>
### Texture coordinates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texunit` | Texture unit or object whose coordinates are set/read. |
| `buffer`, `offset`, `stride`, `size`, `type`, `vaobj` | Coordinate array or buffer with offset; size is component count, type is component type, and stride is record spacing in bytes. vaobj selects a vertex array. |

- [`image\gpu\glVertexArrayMultiTexCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L42826)

  **Call shape [`glVertexArrayMultiTexCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L42826):**

  ```lm2
  image\gpu\sdl\glVertexArrayMultiTexCoordOffsetEXT(input_vaobj input_buffer input_texunit input_size input_type input_stride input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7558) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb5a66b9ca7cf6d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayTexCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L43444)

  **Call shape [`glVertexArrayTexCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L43444):**

  ```lm2
  image\gpu\sdl\glVertexArrayTexCoordOffsetEXT(input_vaobj input_buffer input_size input_type input_stride input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7557) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a55b8dc5755e54f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-access"></a>
### Pixel access and updates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `level` | Texture, mip level and modified region; surface receives a surface for pixel writes. |

- [`image\gpu\glUnmapTexture2DINTEL`](../../docs/core_catalog/bindings/image.lm2#L37551)

  **Call shape [`glUnmapTexture2DINTEL`](../../docs/core_catalog/bindings/image.lm2#L37551):**

  ```lm2
  image\gpu\sdl\glUnmapTexture2DINTEL(input_texture input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9589) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87136b564bbba322).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-view"></a>
### Views and memory placement

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `internalformat` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `length`, `pointer` | Buffer/memory object, byte offset/range length; pointer is an external-memory address. |
| `origtexture`, `minlevel`, `numlevels`, `minlayer`, `numlayers` | Original texture and mip/layer ranges exposed by a new view. |

- [`image\gpu\glTextureRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L23356)

  **Call shape [`glTextureRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L23356):**

  ```lm2
  image\gpu\sdl\glTextureRangeAPPLE(input_target input_length input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6244) · [gl.xml:25403](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25403)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b58885d84629ca16).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureView`](../../docs/core_catalog/bindings/image.lm2#L34767)

  **Call shape [`glTextureView`](../../docs/core_catalog/bindings/image.lm2#L34767):**

  ```lm2
  image\gpu\sdl\glTextureView(input_texture input_target input_origtexture input_internalformat input_minlevel input_numlevels input_minlayer input_numlayers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2795) · [glTextureView.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTextureView.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ec77b60f321b6cf1).

  **Further reading:** [DevDocs: glTextureView](https://devdocs.io/opengl~4/gltextureview.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureViewEXT`](../../docs/core_catalog/bindings/image.lm2#L34790)

  **Call shape [`glTextureViewEXT`](../../docs/core_catalog/bindings/image.lm2#L34790):**

  ```lm2
  image\gpu\sdl\glTextureViewEXT(input_texture input_target input_origtexture input_internalformat input_minlevel input_numlevels input_minlayer input_numlayers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:2338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2338) · [glTextureView.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTextureView.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7adbfe4a5358e152).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureViewOES`](../../docs/core_catalog/bindings/image.lm2#L34802)

  **Call shape [`glTextureViewOES`](../../docs/core_catalog/bindings/image.lm2#L34802):**

  ```lm2
  image\gpu\sdl\glTextureViewOES(input_texture input_target input_origtexture input_internalformat input_minlevel input_numlevels input_minlayer input_numlayers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L731) · [glTextureView.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTextureView.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40b7fa0519843a76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-coordinates-extra"></a>
### Texture coordinates and matrix

**Arguments**

No arguments: the method selects the texture-matrix stack for subsequent matrix operations.

- [`image\gpu\sgl_matrix_mode_texture`](../../docs/core_catalog/bindings/image.lm2#L59553)

  **Call shape [`sgl_matrix_mode_texture`](../../docs/core_catalog/bindings/image.lm2#L59553):**

  ```lm2
  image\gpu\sokol\sgl_matrix_mode_texture()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gl.h:4344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4344)

  Source: [sokol_gl.h:881](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L881)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fe1209c2f68adfdf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sgl_matrix_mode_texture](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_gl.h#L881)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
