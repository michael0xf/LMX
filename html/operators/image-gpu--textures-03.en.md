# Textures, images and samplers — 3

Textures, images and samplers — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54036) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2585) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\glTextureStorage1D`](../../docs/core_catalog/bindings/image.lm2#L38749)

  **Call shape [`glTextureStorage1D`](../../docs/core_catalog/bindings/image.lm2#L38749):**

  ```lm2
  image\gpu\sdl\glTextureStorage1D(input_texture input_levels input_internalformat input_width)
  ```

  Source: [SDL_opengl_glext.h:3064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3064) · [LMX adapter: image.lm2:38737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38737) · [glTexStorage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a49067dc1ad50c47).

  **Further reading:** [DevDocs: glTextureStorage1D](https://devdocs.io/opengl~4/gltexstorage1d.xhtml#glTextureStorage1D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L32320)

  **Call shape [`glTextureStorage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L32320):**

  ```lm2
  image\gpu\sdl\glTextureStorage1DEXT(input_texture input_target input_levels input_internalformat input_width)
  ```

  Source: [SDL_opengl_glext.h:7596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7596) · [LMX adapter: image.lm2:32307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32307) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c4ddb41512068800).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage2D`](../../docs/core_catalog/bindings/image.lm2#L38793)

  **Call shape [`glTextureStorage2D`](../../docs/core_catalog/bindings/image.lm2#L38793):**

  ```lm2
  image\gpu\sdl\glTextureStorage2D(input_texture input_levels input_internalformat input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:3065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3065) · [LMX adapter: image.lm2:38780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38780) · [glTexStorage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5fa120261c568fdc).

  **Further reading:** [DevDocs: glTextureStorage2D](https://devdocs.io/opengl~4/gltexstorage2d.xhtml#glTextureStorage2D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L32339)

  **Call shape [`glTextureStorage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L32339):**

  ```lm2
  image\gpu\sdl\glTextureStorage2DEXT(input_texture input_target input_levels input_internalformat input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:7597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7597) · [LMX adapter: image.lm2:32325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32325) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee300f0c4d16cb2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L38815)

  **Call shape [`glTextureStorage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L38815):**

  ```lm2
  image\gpu\sdl\glTextureStorage2DMultisample(input_texture input_samples input_internalformat input_width input_height input_fixedsamplelocations)
  ```

  Source: [SDL_opengl_glext.h:3067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3067) · [LMX adapter: image.lm2:38798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38798) · [glTexStorage2DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage2DMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8f0931bd0eb2f01).

  **Further reading:** [DevDocs: glTextureStorage2DMultisample](https://devdocs.io/opengl~4/gltexstorage2dmultisample.xhtml#glTextureStorage2DMultisample) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L32361)

  **Call shape [`glTextureStorage2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L32361):**

  ```lm2
  image\gpu\sdl\glTextureStorage2DMultisampleEXT(input_texture input_target input_samples input_internalformat input_width input_height input_fixedsamplelocations)
  ```

  Source: [SDL_opengl_glext.h:7599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7599) · [LMX adapter: image.lm2:32344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32344) · [gl.xml:25456](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25456)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b65c34763b513b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage3D`](../../docs/core_catalog/bindings/image.lm2#L38858)

  **Call shape [`glTextureStorage3D`](../../docs/core_catalog/bindings/image.lm2#L38858):**

  ```lm2
  image\gpu\sdl\glTextureStorage3D(input_texture input_levels input_internalformat input_width input_height input_depth)
  ```

  Source: [SDL_opengl_glext.h:3066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3066) · [LMX adapter: image.lm2:38844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38844) · [glTexStorage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14cb2c6906b66861).

  **Further reading:** [DevDocs: glTextureStorage3D](https://devdocs.io/opengl~4/gltexstorage3d.xhtml#glTextureStorage3D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L32381)

  **Call shape [`glTextureStorage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L32381):**

  ```lm2
  image\gpu\sdl\glTextureStorage3DEXT(input_texture input_target input_levels input_internalformat input_width input_height input_depth)
  ```

  Source: [SDL_opengl_glext.h:7598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7598) · [LMX adapter: image.lm2:32366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32366) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_244b78ac088e02ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L38881)

  **Call shape [`glTextureStorage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L38881):**

  ```lm2
  image\gpu\sdl\glTextureStorage3DMultisample(input_texture input_samples input_internalformat input_width input_height input_depth input_fixedsamplelocations)
  ```

  Source: [SDL_opengl_glext.h:3068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3068) · [LMX adapter: image.lm2:38863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38863) · [glTexStorage3DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3DMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc8e671850650568).

  **Further reading:** [DevDocs: glTextureStorage3DMultisample](https://devdocs.io/opengl~4/gltexstorage3dmultisample.xhtml#glTextureStorage3DMultisample) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorage3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L32404)

  **Call shape [`glTextureStorage3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L32404):**

  ```lm2
  image\gpu\sdl\glTextureStorage3DMultisampleEXT(input_texture input_target input_samples input_internalformat input_width input_height input_depth input_fixedsamplelocations)
  ```

  Source: [SDL_opengl_glext.h:7600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7600) · [LMX adapter: image.lm2:32386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32386) · [gl.xml:25495](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25495)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3e15853b3fc7097c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorageMem1DEXT`](../../docs/core_catalog/bindings/image.lm2#L38969)

  **Call shape [`glTextureStorageMem1DEXT`](../../docs/core_catalog/bindings/image.lm2#L38969):**

  ```lm2
  image\gpu\sdl\glTextureStorageMem1DEXT(input_texture input_levels input_internalFormat input_width input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:8092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8092) · [LMX adapter: image.lm2:38954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38954) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce3099a4527088ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorageMem2DEXT`](../../docs/core_catalog/bindings/image.lm2#L38949)

  **Call shape [`glTextureStorageMem2DEXT`](../../docs/core_catalog/bindings/image.lm2#L38949):**

  ```lm2
  image\gpu\sdl\glTextureStorageMem2DEXT(input_texture input_levels input_internalFormat input_width input_height input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:8086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8086) · [LMX adapter: image.lm2:38933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38933) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28ff63d491eb7562).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L38839)

  **Call shape [`glTextureStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L38839):**

  ```lm2
  image\gpu\sdl\glTextureStorageMem2DMultisampleEXT(input_texture input_samples input_internalFormat input_width input_height input_fixedSampleLocations input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8087) · [LMX adapter: image.lm2:38820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38820) · [gl.xml:25525](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25525)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d62abb6dfa20ba7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorageMem3DEXT`](../../docs/core_catalog/bindings/image.lm2#L38928)

  **Call shape [`glTextureStorageMem3DEXT`](../../docs/core_catalog/bindings/image.lm2#L38928):**

  ```lm2
  image\gpu\sdl\glTextureStorageMem3DEXT(input_texture input_levels input_internalFormat input_width input_height input_depth input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:8088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8088) · [LMX adapter: image.lm2:38911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38911) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e6382b4dd43a5736).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L38906)

  **Call shape [`glTextureStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L38906):**

  ```lm2
  image\gpu\sdl\glTextureStorageMem3DMultisampleEXT(input_texture input_samples input_internalFormat input_width input_height input_depth input_fixedSampleLocations input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:8089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8089) · [LMX adapter: image.lm2:38886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38886) · [gl.xml:25547](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25547)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3abe885e6df743a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureStorageSparseAMD`](../../docs/core_catalog/bindings/image.lm2#L31093)

  **Call shape [`glTextureStorageSparseAMD`](../../docs/core_catalog/bindings/image.lm2#L31093):**

  ```lm2
  image\gpu\sdl\glTextureStorageSparseAMD(input_texture input_target input_internalFormat input_width input_height input_depth input_layers input_flags)
  ```

  Source: [SDL_opengl_glext.h:6055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6055) · [LMX adapter: image.lm2:31078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31078) · [gl.xml:25559](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25559)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_50bc7dd6092abd58).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sg_alloc_image`](../../docs/core_catalog/bindings/image.lm2#L56076)

  **Call shape [`sg_alloc_image`](../../docs/core_catalog/bindings/image.lm2#L56076):**

  ```lm2
  image\gpu\sokol\sg_alloc_image()
  ```

  **Implementation in header:** [sokol_gfx.h:28922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28922) · [LMX adapter: image.lm2:56071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56071)

  Source: [sokol_gfx.h:6392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6392) · [LMX adapter: image.lm2:56071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56071)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_8c88be59670521a9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6392 (sokol: sg_alloc_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6392) · [LMX adapter: image.lm2:56071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56071)

- [`image\gpu\sg_alloc_sampler`](../../docs/core_catalog/bindings/image.lm2#L56108)

  **Call shape [`sg_alloc_sampler`](../../docs/core_catalog/bindings/image.lm2#L56108):**

  ```lm2
  image\gpu\sokol\sg_alloc_sampler()
  ```

  **Implementation in header:** [sokol_gfx.h:28929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28929) · [LMX adapter: image.lm2:56103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56103)

  Source: [sokol_gfx.h:6393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6393) · [LMX adapter: image.lm2:56103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56103)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_7a597791f21655cb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6393 (sokol: sg_alloc_sampler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6393) · [LMX adapter: image.lm2:56103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56103)

- [`image\gpu\sg_dealloc_image`](../../docs/core_catalog/bindings/image.lm2#L57315)

  **Call shape [`sg_dealloc_image`](../../docs/core_catalog/bindings/image.lm2#L57315):**

  ```lm2
  image\gpu\sokol\sg_dealloc_image(input_img)
  ```

  **Implementation in header:** [sokol_gfx.h:28970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28970) · [LMX adapter: image.lm2:57311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57311)

  Source: [sokol_gfx.h:6398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6398) · [LMX adapter: image.lm2:57311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57311)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e64146c6302a9b9b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6398 (sokol: sg_dealloc_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6398) · [LMX adapter: image.lm2:57311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57311)

- [`image\gpu\sg_dealloc_sampler`](../../docs/core_catalog/bindings/image.lm2#L57507)

  **Call shape [`sg_dealloc_sampler`](../../docs/core_catalog/bindings/image.lm2#L57507):**

  ```lm2
  image\gpu\sokol\sg_dealloc_sampler(input_smp)
  ```

  **Implementation in header:** [sokol_gfx.h:28983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28983) · [LMX adapter: image.lm2:57503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57503)

  Source: [sokol_gfx.h:6399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6399) · [LMX adapter: image.lm2:57503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57503)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3c36098b6bbc2f48).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6399 (sokol: sg_dealloc_sampler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6399) · [LMX adapter: image.lm2:57503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57503)

- [`image\gpu\sg_destroy_image`](../../docs/core_catalog/bindings/image.lm2#L57320)

  **Call shape [`sg_destroy_image`](../../docs/core_catalog/bindings/image.lm2#L57320):**

  ```lm2
  image\gpu\sokol\sg_destroy_image(input_img)
  ```

  **Implementation in header:** [sokol_gfx.h:29441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29441) · [LMX adapter: image.lm2:57311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57311)

  Source: [sokol_gfx.h:6304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6304) · [LMX adapter: image.lm2:57311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57311)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_798d598ceb158854).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6304 (sokol: sg_destroy_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6304) · [LMX adapter: image.lm2:57311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57311)

- [`image\gpu\sg_destroy_sampler`](../../docs/core_catalog/bindings/image.lm2#L57512)

  **Call shape [`sg_destroy_sampler`](../../docs/core_catalog/bindings/image.lm2#L57512):**

  ```lm2
  image\gpu\sokol\sg_destroy_sampler(input_smp)
  ```

  **Implementation in header:** [sokol_gfx.h:29457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29457) · [LMX adapter: image.lm2:57503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57503)

  Source: [sokol_gfx.h:6305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6305) · [LMX adapter: image.lm2:57503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57503)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e462f309b0f61cec).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6305 (sokol: sg_destroy_sampler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6305) · [LMX adapter: image.lm2:57503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57503)

- [`image\gpu\sg_fail_image`](../../docs/core_catalog/bindings/image.lm2#L57325)

  **Call shape [`sg_fail_image`](../../docs/core_catalog/bindings/image.lm2#L57325):**

  ```lm2
  image\gpu\sokol\sg_fail_image(input_img)
  ```

  **Implementation in header:** [sokol_gfx.h:29228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29228) · [LMX adapter: image.lm2:57311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57311)

  Source: [sokol_gfx.h:6416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6416) · [LMX adapter: image.lm2:57311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57311)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1b26ca9499806324).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6416 (sokol: sg_fail_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6416) · [LMX adapter: image.lm2:57311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57311)

- [`image\gpu\sg_fail_sampler`](../../docs/core_catalog/bindings/image.lm2#L57517)

  **Call shape [`sg_fail_sampler`](../../docs/core_catalog/bindings/image.lm2#L57517):**

  ```lm2
  image\gpu\sokol\sg_fail_sampler(input_smp)
  ```

  **Implementation in header:** [sokol_gfx.h:29241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29241) · [LMX adapter: image.lm2:57503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57503)

  Source: [sokol_gfx.h:6417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6417) · [LMX adapter: image.lm2:57503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57503)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c8deac8957defbb8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6417 (sokol: sg_fail_sampler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6417) · [LMX adapter: image.lm2:57503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57503)

- [`image\gpu\sg_init_image`](../../docs/core_catalog/bindings/image.lm2#L55382)

  **Call shape [`sg_init_image`](../../docs/core_catalog/bindings/image.lm2#L55382):**

  ```lm2
  image\gpu\sokol\sg_init_image(input_img input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:29051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29051) · [LMX adapter: image.lm2:55376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55376)

  Source: [sokol_gfx.h:6404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6404) · [LMX adapter: image.lm2:55376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55376)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_bf8bf5c38ced686b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6404 (sokol: sg_init_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6404) · [LMX adapter: image.lm2:55376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55376)

- [`image\gpu\sg_init_sampler`](../../docs/core_catalog/bindings/image.lm2#L55431)

  **Call shape [`sg_init_sampler`](../../docs/core_catalog/bindings/image.lm2#L55431):**

  ```lm2
  image\gpu\sokol\sg_init_sampler(input_smg input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:29067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29067) · [LMX adapter: image.lm2:55425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55425)

  Source: [sokol_gfx.h:6405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6405) · [LMX adapter: image.lm2:55425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55425)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_acf346912ad5c88d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6405 (sokol: sg_init_sampler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6405) · [LMX adapter: image.lm2:55425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55425)

- [`image\gpu\sg_make_image`](../../docs/core_catalog/bindings/image.lm2#L56636)

  **Call shape [`sg_make_image`](../../docs/core_catalog/bindings/image.lm2#L56636):**

  ```lm2
  image\gpu\sokol\sg_make_image(input_desc)
  ```

  <a id="worked-capi_cce7d56c35ad349b"></a>
  **LMX example · `sg_make_image`**

  Collect the inputs of `sg_make_image` in one method description.

  ```lm2
  ReadSgMakeImage:
      const: desc :@image\gpu\sokol\sg_image_desc
      return: image\gpu\sokol\sg_image
      run:
          return: image\gpu\sokol\sg_make_image(desc)
  ```

  Calling `run` yields a `sg_image` value that another method of the same input type can receive.

  **Implementation in header:** [sokol_gfx.h:29350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29350) · [LMX adapter: image.lm2:56631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56631)

  Source: [sokol_gfx.h:6298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6298) · [LMX adapter: image.lm2:56631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56631)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_cce7d56c35ad349b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6298 (sokol: sg_make_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6298) · [LMX adapter: image.lm2:56631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56631)

- [`image\gpu\sg_make_sampler`](../../docs/core_catalog/bindings/image.lm2#L56694)

  **Call shape [`sg_make_sampler`](../../docs/core_catalog/bindings/image.lm2#L56694):**

  ```lm2
  image\gpu\sokol\sg_make_sampler(input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:29365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29365) · [LMX adapter: image.lm2:56689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56689)

  Source: [sokol_gfx.h:6299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6299) · [LMX adapter: image.lm2:56689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56689)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_cbc97fa46b0773bf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6299 (sokol: sg_make_sampler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6299) · [LMX adapter: image.lm2:56689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56689)

- [`image\gpu\sg_uninit_image`](../../docs/core_catalog/bindings/image.lm2#L57335)

  **Call shape [`sg_uninit_image`](../../docs/core_catalog/bindings/image.lm2#L57335):**

  ```lm2
  image\gpu\sokol\sg_uninit_image(input_img)
  ```

  **Implementation in header:** [sokol_gfx.h:29145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29145) · [LMX adapter: image.lm2:57311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57311)

  Source: [sokol_gfx.h:6410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6410) · [LMX adapter: image.lm2:57311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57311)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_55480fb33cc4b4a7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6410 (sokol: sg_uninit_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6410) · [LMX adapter: image.lm2:57311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57311)

- [`image\gpu\sg_uninit_sampler`](../../docs/core_catalog/bindings/image.lm2#L57522)

  **Call shape [`sg_uninit_sampler`](../../docs/core_catalog/bindings/image.lm2#L57522):**

  ```lm2
  image\gpu\sokol\sg_uninit_sampler(input_smp)
  ```

  **Implementation in header:** [sokol_gfx.h:29159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29159) · [LMX adapter: image.lm2:57503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57503)

  Source: [sokol_gfx.h:6411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6411) · [LMX adapter: image.lm2:57503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57503)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_bf5c4c73be54a675).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6411 (sokol: sg_uninit_sampler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6411) · [LMX adapter: image.lm2:57503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57503)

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

- [`image\gpu\glTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L36772)

  **Call shape [`glTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L36772):**

  ```lm2
  image\gpu\sdl\glTextureSubImage1D(input_texture input_level input_xoffset input_width input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:3069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3069) · [LMX adapter: image.lm2:36749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36749) · [glTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_238befc4d7da98df).

  **Further reading:** [DevDocs: glTextureSubImage1D](https://devdocs.io/opengl~4/gltexsubimage1d.xhtml#glTextureSubImage1D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L32099)

  **Call shape [`glTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L32099):**

  ```lm2
  image\gpu\sdl\glTextureSubImage1DEXT(input_texture input_target input_level input_xoffset input_width input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7378) · [LMX adapter: image.lm2:32082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32082) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc5e2d2997732484).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L36719)

  **Call shape [`glTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L36719):**

  ```lm2
  image\gpu\sdl\glTextureSubImage2D(input_texture input_level input_xoffset input_yoffset input_width input_height input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:3070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3070) · [LMX adapter: image.lm2:36694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36694) · [glTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2bec1fa1a94467e).

  **Further reading:** [DevDocs: glTextureSubImage2D](https://devdocs.io/opengl~4/gltexsubimage2d.xhtml#glTextureSubImage2D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L32052)

  **Call shape [`glTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L32052):**

  ```lm2
  image\gpu\sdl\glTextureSubImage2DEXT(input_texture input_target input_level input_xoffset input_yoffset input_width input_height input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7379) · [LMX adapter: image.lm2:32033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32033) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b4531bd815a6bc28).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L36599)

  **Call shape [`glTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L36599):**

  ```lm2
  image\gpu\sdl\glTextureSubImage3D(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:3071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3071) · [LMX adapter: image.lm2:36572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36572) · [glTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cf682fa7f4514273).

  **Further reading:** [DevDocs: glTextureSubImage3D](https://devdocs.io/opengl~4/gltexsubimage3d.xhtml#glTextureSubImage3D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L31921)

  **Call shape [`glTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L31921):**

  ```lm2
  image\gpu\sdl\glTextureSubImage3DEXT(input_texture input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7390) · [LMX adapter: image.lm2:31900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31900) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad69710383329f3a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sg_copy_buffer_to_image`](../../docs/core_catalog/bindings/image.lm2#L56605)

  **Call shape [`sg_copy_buffer_to_image`](../../docs/core_catalog/bindings/image.lm2#L56605):**

  ```lm2
  image\gpu\sokol\sg_copy_buffer_to_image(input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:30031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30031) · [LMX adapter: image.lm2:56600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56600)

  Source: [sokol_gfx.h:6335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6335) · [LMX adapter: image.lm2:56600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56600)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c78ffec26a83a3f8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6335 (sokol: sg_copy_buffer_to_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6335) · [LMX adapter: image.lm2:56600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56600)

- [`image\gpu\sg_copy_image_to_image`](../../docs/core_catalog/bindings/image.lm2#L56615)

  **Call shape [`sg_copy_image_to_image`](../../docs/core_catalog/bindings/image.lm2#L56615):**

  ```lm2
  image\gpu\sokol\sg_copy_image_to_image(input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:30067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30067) · [LMX adapter: image.lm2:56610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56610)

  Source: [sokol_gfx.h:6336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6336) · [LMX adapter: image.lm2:56610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56610)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9ae0a1c3111dc8ee).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6336 (sokol: sg_copy_image_to_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6336) · [LMX adapter: image.lm2:56610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56610)

- [`image\gpu\sg_seal_image`](../../docs/core_catalog/bindings/image.lm2#L57330)

  **Call shape [`sg_seal_image`](../../docs/core_catalog/bindings/image.lm2#L57330):**

  ```lm2
  image\gpu\sokol\sg_seal_image(input_img)
  ```

  <a id="worked-capi_1f2fd7aa907fe1c5"></a>
  **LMX example · `sg_seal_image`**

  Count calls to `sg_seal_image` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sokol\sg_seal_image(img)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [sokol_gfx.h:29987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29987) · [LMX adapter: image.lm2:57311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57311)

  Source: [sokol_gfx.h:6333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6333) · [LMX adapter: image.lm2:57311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57311)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1f2fd7aa907fe1c5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6333 (sokol: sg_seal_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6333) · [LMX adapter: image.lm2:57311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57311)

- [`image\gpu\sg_write_image_transient`](../../docs/core_catalog/bindings/image.lm2#L56777)

  **Call shape [`sg_write_image_transient`](../../docs/core_catalog/bindings/image.lm2#L56777):**

  ```lm2
  image\gpu\sokol\sg_write_image_transient(input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:29903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29903) · [LMX adapter: image.lm2:56773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56773)

  Source: [sokol_gfx.h:6329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6329) · [LMX adapter: image.lm2:56773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56773)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_3697aeb466c2e525).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6329 (sokol: sg_write_image_transient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6329) · [LMX adapter: image.lm2:56773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56773)

- [`image\gpu\sg_write_image_unsealed`](../../docs/core_catalog/bindings/image.lm2#L56782)

  **Call shape [`sg_write_image_unsealed`](../../docs/core_catalog/bindings/image.lm2#L56782):**

  ```lm2
  image\gpu\sokol\sg_write_image_unsealed(input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:29952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29952) · [LMX adapter: image.lm2:56773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56773)

  Source: [sokol_gfx.h:6331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6331) · [LMX adapter: image.lm2:56773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56773)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5682a9234617a733).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6331 (sokol: sg_write_image_unsealed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6331) · [LMX adapter: image.lm2:56773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56773)

<a id="family-textures-sampling"></a>
### Samplers, filtering and parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `pname`, `param`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |

- [`image\gpu\glTextureParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L31378)

  **Call shape [`glTextureParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L31378):**

  ```lm2
  image\gpu\sdl\glTextureParameterIivEXT(input_texture input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7491) · [LMX adapter: image.lm2:31368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31368) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73f632c85379eb00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L34884)

  **Call shape [`glTextureParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L34884):**

  ```lm2
  image\gpu\sdl\glTextureParameterIuiv(input_texture input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3082) · [LMX adapter: image.lm2:34870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34870) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ddb8099dd7330a88).

  **Further reading:** [DevDocs: glTextureParameterIuiv](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTextureParameterIuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L31401)

  **Call shape [`glTextureParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L31401):**

  ```lm2
  image\gpu\sdl\glTextureParameterIuivEXT(input_texture input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7492) · [LMX adapter: image.lm2:31391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31391) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a5e192bc1902db8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterf`](../../docs/core_catalog/bindings/image.lm2#L31461)

  **Call shape [`glTextureParameterf`](../../docs/core_catalog/bindings/image.lm2#L31461):**

  ```lm2
  image\gpu\sdl\glTextureParameterf(input_texture input_pname input_param)
  ```

  <a id="worked-capi_98060faf93e8e81c"></a>
  **LMX example · `glTextureParameterf`**

  Count calls to `glTextureParameterf` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glTextureParameterf(texture pname param)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:3078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3078) · [LMX adapter: image.lm2:31448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31448) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98060faf93e8e81c).

  **Further reading:** [DevDocs: glTextureParameterf](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTextureParameterf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L31058)

  **Call shape [`glTextureParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L31058):**

  ```lm2
  image\gpu\sdl\glTextureParameterfEXT(input_texture input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7372) · [LMX adapter: image.lm2:31048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31048) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_254d160454d5ae87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterfv`](../../docs/core_catalog/bindings/image.lm2#L34675)

  **Call shape [`glTextureParameterfv`](../../docs/core_catalog/bindings/image.lm2#L34675):**

  ```lm2
  image\gpu\sdl\glTextureParameterfv(input_texture input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:3079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3079) · [LMX adapter: image.lm2:34661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34661) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8a046e2eb8223061).

  **Further reading:** [DevDocs: glTextureParameterfv](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTextureParameterfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L31363)

  **Call shape [`glTextureParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L31363):**

  ```lm2
  image\gpu\sdl\glTextureParameterfvEXT(input_texture input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7373) · [LMX adapter: image.lm2:31353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31353) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a83c529014e2891a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameteri`](../../docs/core_catalog/bindings/image.lm2#L31594)

  **Call shape [`glTextureParameteri`](../../docs/core_catalog/bindings/image.lm2#L31594):**

  ```lm2
  image\gpu\sdl\glTextureParameteri(input_texture input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:3080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3080) · [LMX adapter: image.lm2:31581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31581) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c18d3d6875742974).

  **Further reading:** [DevDocs: glTextureParameteri](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTextureParameteri) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L31073)

  **Call shape [`glTextureParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L31073):**

  ```lm2
  image\gpu\sdl\glTextureParameteriEXT(input_texture input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7374) · [LMX adapter: image.lm2:31063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31063) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f0ef095d9325bab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameteriv`](../../docs/core_catalog/bindings/image.lm2#L34802)

  **Call shape [`glTextureParameteriv`](../../docs/core_catalog/bindings/image.lm2#L34802):**

  ```lm2
  image\gpu\sdl\glTextureParameteriv(input_texture input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:3083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3083) · [LMX adapter: image.lm2:34788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34788) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2db7bd4fd8ec7049).

  **Further reading:** [DevDocs: glTextureParameteriv](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTextureParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L31386)

  **Call shape [`glTextureParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L31386):**

  ```lm2
  image\gpu\sdl\glTextureParameterivEXT(input_texture input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7375) · [LMX adapter: image.lm2:31368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31368) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b2bf296c859957ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-binding"></a>
### Texture bindings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `smp` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `tex_view` | Texture view bound to the current Sokol slot. |

- [`image\gpu\sgl_disable_texture`](../../docs/core_catalog/bindings/image.lm2#L56345)

  **Call shape [`sgl_disable_texture`](../../docs/core_catalog/bindings/image.lm2#L56345):**

  ```lm2
  image\gpu\sokol\sgl_disable_texture()
  ```

  **Implementation in header:** [sokol_gl.h:3957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3957) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56186)

  Source: [sokol_gl.h:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-868) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56186)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_79db40655edb8ff9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:868 (sokol: sgl_disable_texture)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-868) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56186)

- [`image\gpu\sgl_enable_texture`](../../docs/core_catalog/bindings/image.lm2#L56356)

  **Call shape [`sgl_enable_texture`](../../docs/core_catalog/bindings/image.lm2#L56356):**

  ```lm2
  image\gpu\sokol\sgl_enable_texture()
  ```

  **Implementation in header:** [sokol_gl.h:3947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3947) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56186)

  Source: [sokol_gl.h:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-867) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56186)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4c60d2dc2d5237eb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:867 (sokol: sgl_enable_texture)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-867) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56186)

- [`image\gpu\sgl_texture`](../../docs/core_catalog/bindings/image.lm2#L55464)

  **Call shape [`sgl_texture`](../../docs/core_catalog/bindings/image.lm2#L55464):**

  ```lm2
  image\gpu\sokol\sgl_texture(input_tex_view input_smp)
  ```

  <a id="worked-capi_63736a25f4896659"></a>
  **LMX example · `sgl_texture`**

  Count calls to `sgl_texture` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sokol\sgl_texture(tex_view smp)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [sokol_gl.h:3967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3967) · [LMX adapter: image.lm2:55458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55458)

  Source: [sokol_gl.h:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-869) · [LMX adapter: image.lm2:55458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55458)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_63736a25f4896659).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:869 (sokol: sgl_texture)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-869) · [LMX adapter: image.lm2:55458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55458)

<a id="family-textures-coordinates"></a>
### Texture coordinates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texunit` | Texture unit or object whose coordinates are set/read. |
| `buffer`, `offset`, `stride`, `size`, `type`, `vaobj` | Coordinate array or buffer with offset; size is component count, type is component type, and stride is record spacing in bytes. vaobj selects a vertex array. |

- [`image\gpu\glVertexArrayMultiTexCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L40463)

  **Call shape [`glVertexArrayMultiTexCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L40463):**

  ```lm2
  image\gpu\sdl\glVertexArrayMultiTexCoordOffsetEXT(input_vaobj input_buffer input_texunit input_size input_type input_stride input_offset)
  ```

  Source: [SDL_opengl_glext.h:7558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7558) · [LMX adapter: image.lm2:40447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40447) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb5a66b9ca7cf6d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glVertexArrayTexCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41035)

  **Call shape [`glVertexArrayTexCoordOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L41035):**

  ```lm2
  image\gpu\sdl\glVertexArrayTexCoordOffsetEXT(input_vaobj input_buffer input_size input_type input_stride input_offset)
  ```

  <a id="worked-capi_7a55b8dc5755e54f"></a>
  **LMX example · `glVertexArrayTexCoordOffsetEXT`**

  Call `glVertexArrayTexCoordOffsetEXT` only after a settings change.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glVertexArrayTexCoordOffsetEXT(vaobj buffer size givenType stride offset)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  Source: [SDL_opengl_glext.h:7557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7557) · [LMX adapter: image.lm2:41001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41001) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a55b8dc5755e54f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-access"></a>
### Pixel access and updates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `level` | Texture, mip level and modified region; surface receives a surface for pixel writes. |

- [`image\gpu\glUnmapTexture2DINTEL`](../../docs/core_catalog/bindings/image.lm2#L35417)

  **Call shape [`glUnmapTexture2DINTEL`](../../docs/core_catalog/bindings/image.lm2#L35417):**

  ```lm2
  image\gpu\sdl\glUnmapTexture2DINTEL(input_texture input_level)
  ```

  <a id="worked-capi_87136b564bbba322"></a>
  **LMX example · `glUnmapTexture2DINTEL`**

  Count calls to `glUnmapTexture2DINTEL` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glUnmapTexture2DINTEL(texture level)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:9589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9589) · [LMX adapter: image.lm2:35404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35404) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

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

- [`image\gpu\glTextureRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L21686)

  **Call shape [`glTextureRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L21686):**

  ```lm2
  image\gpu\sdl\glTextureRangeAPPLE(input_target input_length input_pointer)
  ```

  <a id="worked-capi_b58885d84629ca16"></a>
  **LMX example · `glTextureRangeAPPLE`**

  Count calls to `glTextureRangeAPPLE` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glTextureRangeAPPLE(target length pointer)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:6244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6244) · [LMX adapter: image.lm2:21670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21670) · [gl.xml:25403](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25403)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b58885d84629ca16).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureView`](../../docs/core_catalog/bindings/image.lm2#L32712)

  **Call shape [`glTextureView`](../../docs/core_catalog/bindings/image.lm2#L32712):**

  ```lm2
  image\gpu\sdl\glTextureView(input_texture input_target input_origtexture input_internalformat input_minlevel input_numlevels input_minlayer input_numlayers)
  ```

  Source: [SDL_opengl_glext.h:2795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2795) · [LMX adapter: image.lm2:32696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32696) · [glTextureView.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTextureView.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ec77b60f321b6cf1).

  **Further reading:** [DevDocs: glTextureView](https://devdocs.io/opengl~4/gltextureview.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureViewEXT`](../../docs/core_catalog/bindings/image.lm2#L32732)

  **Call shape [`glTextureViewEXT`](../../docs/core_catalog/bindings/image.lm2#L32732):**

  ```lm2
  image\gpu\sdl\glTextureViewEXT(input_texture input_target input_origtexture input_internalformat input_minlevel input_numlevels input_minlayer input_numlayers)
  ```

  Source: [SDL_opengles2_gl2ext.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2338) · [LMX adapter: image.lm2:32716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32716) · [glTextureView.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTextureView.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7adbfe4a5358e152).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureViewOES`](../../docs/core_catalog/bindings/image.lm2#L32744)

  **Call shape [`glTextureViewOES`](../../docs/core_catalog/bindings/image.lm2#L32744):**

  ```lm2
  image\gpu\sdl\glTextureViewOES(input_texture input_target input_origtexture input_internalformat input_minlevel input_numlevels input_minlayer input_numlayers)
  ```

  Source: [SDL_opengles2_gl2ext.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-731) · [LMX adapter: image.lm2:32716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32716) · [glTextureView.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTextureView.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_40b7fa0519843a76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-coordinates-extra"></a>
### Texture coordinates and matrix

**Arguments**

No arguments: the method selects the texture-matrix stack for subsequent matrix operations.

- [`image\gpu\sgl_matrix_mode_texture`](../../docs/core_catalog/bindings/image.lm2#L56388)

  **Call shape [`sgl_matrix_mode_texture`](../../docs/core_catalog/bindings/image.lm2#L56388):**

  ```lm2
  image\gpu\sokol\sgl_matrix_mode_texture()
  ```

  <a id="worked-capi_fe1209c2f68adfdf"></a>
  **LMX example · `sgl_matrix_mode_texture`**

  Call `sgl_matrix_mode_texture` only after a settings change.

  ```lm2
  if: settingsChanged
      image\gpu\sokol\sgl_matrix_mode_texture()
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **Implementation in header:** [sokol_gl.h:4344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4344) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56186)

  Source: [sokol_gl.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-881) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56186)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fe1209c2f68adfdf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:881 (sokol: sgl_matrix_mode_texture)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-881) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56186)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
