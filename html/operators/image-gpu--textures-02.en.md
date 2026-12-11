# Textures, images and samplers — 2

Textures, images and samplers — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L56224) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2633) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-textures"></a>
## Textures, images and samplers

A texture describes image dimensions and format; a sampler controls reading, filtering and boundary handling. Allocate storage, upload pixels, configure the required mip levels and bind the resource to its consuming stage.

<a id="family-textures-lifetime"></a>
### Creation, dimensions and storage

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `texunit`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `width`, `height`, `depth`, `layers`, `levels`, `samples`, `colorSamples`, `coverageSamples`, `fixedSampleLocations`, `fixedsamplelocations` | Texture dimensions, layers and mip levels. level/lod selects a level; samples is the multisample count, and fixedSampleLocations controls sample positions. SDL depth_or_layer_count is 3D depth or array-layer count. |
| `internalformat`, `internalFormat` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `attrib_list`, `flags` | Texture/sampler description, storage usage and allowed access. |
| `memory`, `offset` | External memory object with byte offset, or an existing native image/surface. |
| `coord`, `texCoordSet`, `genMode`, `coeffs`, `components`, `mode`, `param`, `params`, `pname` | Coordinate generation or a selected texture property: coordinate set/components, coefficients and value. |

- [`image\gpu\glMultiTexGendEXT`](../../docs/core_catalog/bindings/image.lm2#L13453)

  **Call shape [`glMultiTexGendEXT`](../../docs/core_catalog/bindings/image.lm2#L13453):**

  ```lm2
  image\gpu\sdl\glMultiTexGendEXT(input_texunit input_coord input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7398) · [LMX adapter: image.lm2:13442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13442) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c63ab15163a24fba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexGendvEXT`](../../docs/core_catalog/bindings/image.lm2#L14350)

  **Call shape [`glMultiTexGendvEXT`](../../docs/core_catalog/bindings/image.lm2#L14350):**

  ```lm2
  image\gpu\sdl\glMultiTexGendvEXT(input_texunit input_coord input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7399) · [LMX adapter: image.lm2:14339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14339) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7244cbc317750260).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexGenfEXT`](../../docs/core_catalog/bindings/image.lm2#L13553)

  **Call shape [`glMultiTexGenfEXT`](../../docs/core_catalog/bindings/image.lm2#L13553):**

  ```lm2
  image\gpu\sdl\glMultiTexGenfEXT(input_texunit input_coord input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7400) · [LMX adapter: image.lm2:13542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13542) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b44de040feef8824).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexGenfvEXT`](../../docs/core_catalog/bindings/image.lm2#L14382)

  **Call shape [`glMultiTexGenfvEXT`](../../docs/core_catalog/bindings/image.lm2#L14382):**

  ```lm2
  image\gpu\sdl\glMultiTexGenfvEXT(input_texunit input_coord input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7401) · [LMX adapter: image.lm2:14371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14371) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3791ea1fca9d4a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexGeniEXT`](../../docs/core_catalog/bindings/image.lm2#L13592)

  **Call shape [`glMultiTexGeniEXT`](../../docs/core_catalog/bindings/image.lm2#L13592):**

  ```lm2
  image\gpu\sdl\glMultiTexGeniEXT(input_texunit input_coord input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7402) · [LMX adapter: image.lm2:13581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13581) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95f61983999ad280).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexGenivEXT`](../../docs/core_catalog/bindings/image.lm2#L14421)

  **Call shape [`glMultiTexGenivEXT`](../../docs/core_catalog/bindings/image.lm2#L14421):**

  ```lm2
  image\gpu\sdl\glMultiTexGenivEXT(input_texunit input_coord input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7403) · [LMX adapter: image.lm2:14410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14410) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_974f320a8004b1c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPathTexGenNV`](../../docs/core_catalog/bindings/image.lm2#L15618)

  **Call shape [`glPathTexGenNV`](../../docs/core_catalog/bindings/image.lm2#L15618):**

  ```lm2
  image\gpu\sdl\glPathTexGenNV(input_texCoordSet input_genMode input_components input_coeffs)
  ```

  Source: [SDL_opengl_glext.h:11104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11104) · [LMX adapter: image.lm2:15606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15606) · [gl.xml:20189](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20189)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8b37d5519c728229).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelTexGenParameterfSGIS`](../../docs/core_catalog/bindings/image.lm2#L18612)

  **Call shape [`glPixelTexGenParameterfSGIS`](../../docs/core_catalog/bindings/image.lm2#L18612):**

  ```lm2
  image\gpu\sdl\glPixelTexGenParameterfSGIS(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:12439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12439) · [LMX adapter: image.lm2:18587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18587)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2e773af9e26a3fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L26606)

  **Call shape [`glPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L26606):**

  ```lm2
  image\gpu\sdl\glPixelTexGenParameterfvSGIS(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12440) · [LMX adapter: image.lm2:26587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26587)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_45daa90bef597209).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelTexGenParameteriSGIS`](../../docs/core_catalog/bindings/image.lm2#L19157)

  **Call shape [`glPixelTexGenParameteriSGIS`](../../docs/core_catalog/bindings/image.lm2#L19157):**

  ```lm2
  image\gpu\sdl\glPixelTexGenParameteriSGIS(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:12437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12437) · [LMX adapter: image.lm2:19120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19120)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8acf0d2200a24188).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/image.lm2#L26854)

  **Call shape [`glPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/image.lm2#L26854):**

  ```lm2
  image\gpu\sdl\glPixelTexGenParameterivSGIS(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12438) · [LMX adapter: image.lm2:26835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26835)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c438901a103f84e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPixelTexGenSGIX`](../../docs/core_catalog/bindings/image.lm2#L4908)

  **Call shape [`glPixelTexGenSGIX`](../../docs/core_catalog/bindings/image.lm2#L4908):**

  ```lm2
  image\gpu\sdl\glPixelTexGenSGIX(input_mode)
  ```

  <a id="worked-capi_b14e160e54998478"></a>
  **LMX example · `glPixelTexGenSGIX`**

  Count calls to `glPixelTexGenSGIX` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glPixelTexGenSGIX(mode)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:12799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12799) · [LMX adapter: image.lm2:4872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4872) · [gl.xml:20276](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20276)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b14e160e54998478).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexGend`](../../docs/core_catalog/bindings/image.lm2#L13437)

  Texture mapping

  **Call shape [`glTexGend`](../../docs/core_catalog/bindings/image.lm2#L13437):**

  ```lm2
  image\gpu\sdl\glTexGend(input_coord input_pname input_param)
  ```

  Source: [SDL_opengl.h:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1281) · [LMX adapter: image.lm2:13425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13425) · [SDL_opengl.h:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1285) · [LMX adapter: image.lm2:13425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13425)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0388f95fc06316f3).

  **Further reading:** [DevDocs: glTexGend](https://devdocs.io/opengl~2.1/gltexgen.xml#glTexGend) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexGendv`](../../docs/core_catalog/bindings/image.lm2#L17787)

  **Call shape [`glTexGendv`](../../docs/core_catalog/bindings/image.lm2#L17787):**

  ```lm2
  image\gpu\sdl\glTexGendv(input_coord input_pname input_params)
  ```

  Source: [SDL_opengl.h:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1289) · [LMX adapter: image.lm2:17774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17774) · [glTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexGen.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_75496b4e89e4486b).

  **Further reading:** [DevDocs: glTexGendv](https://devdocs.io/opengl~2.1/gltexgen.xml#glTexGendv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexGenf`](../../docs/core_catalog/bindings/image.lm2#L14558)

  **Call shape [`glTexGenf`](../../docs/core_catalog/bindings/image.lm2#L14558):**

  ```lm2
  image\gpu\sdl\glTexGenf(input_coord input_pname input_param)
  ```

  Source: [SDL_opengl.h:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1286) · [LMX adapter: image.lm2:14547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14547) · [glTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexGen.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2b4fe086452c27ff).

  **Further reading:** [DevDocs: glTexGenf](https://devdocs.io/opengl~2.1/gltexgen.xml#glTexGenf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexGenfv`](../../docs/core_catalog/bindings/image.lm2#L17872)

  **Call shape [`glTexGenfv`](../../docs/core_catalog/bindings/image.lm2#L17872):**

  ```lm2
  image\gpu\sdl\glTexGenfv(input_coord input_pname input_params)
  ```

  Source: [SDL_opengl.h:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1290) · [LMX adapter: image.lm2:17859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17859) · [glTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexGen.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7c3c0e9bbde3aee).

  **Further reading:** [DevDocs: glTexGenfv](https://devdocs.io/opengl~2.1/gltexgen.xml#glTexGenfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexGeni`](../../docs/core_catalog/bindings/image.lm2#L14722)

  **Call shape [`glTexGeni`](../../docs/core_catalog/bindings/image.lm2#L14722):**

  ```lm2
  image\gpu\sdl\glTexGeni(input_coord input_pname input_param)
  ```

  Source: [SDL_opengl.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1287) · [LMX adapter: image.lm2:14711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14711) · [glTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexGen.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b09cdf96ae32cd1a).

  **Further reading:** [DevDocs: glTexGeni](https://devdocs.io/opengl~2.1/gltexgen.xml#glTexGeni) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexGeniv`](../../docs/core_catalog/bindings/image.lm2#L18063)

  **Call shape [`glTexGeniv`](../../docs/core_catalog/bindings/image.lm2#L18063):**

  ```lm2
  image\gpu\sdl\glTexGeniv(input_coord input_pname input_params)
  ```

  Source: [SDL_opengl.h:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1291) · [LMX adapter: image.lm2:18050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18050) · [glTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexGen.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_384b078209f79a33).

  **Further reading:** [DevDocs: glTexGeniv](https://devdocs.io/opengl~2.1/gltexgen.xml#glTexGeniv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexGenxOES`](../../docs/core_catalog/bindings/image.lm2#L14482)

  **Call shape [`glTexGenxOES`](../../docs/core_catalog/bindings/image.lm2#L14482):**

  ```lm2
  image\gpu\sdl\glTexGenxOES(input_coord input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5620) · [LMX adapter: image.lm2:14473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14473) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_68a3b2ecc3094e7b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexGenxvOES`](../../docs/core_catalog/bindings/image.lm2#L17801)

  **Call shape [`glTexGenxvOES`](../../docs/core_catalog/bindings/image.lm2#L17801):**

  ```lm2
  image\gpu\sdl\glTexGenxvOES(input_coord input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5621) · [LMX adapter: image.lm2:17792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17792) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd9382f3c2ddfd83).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L22863)

  **Call shape [`glTexImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L22863):**

  ```lm2
  image\gpu\sdl\glTexImage2DMultisampleCoverageNV(input_target input_coverageSamples input_colorSamples input_internalFormat input_width input_height input_fixedSampleLocations)
  ```

  Source: [SDL_opengl_glext.h:11541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11541) · [LMX adapter: image.lm2:22845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22845) · [gl.xml:24632](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24632)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_58b748f8d48f78a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L22888)

  **Call shape [`glTexImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L22888):**

  ```lm2
  image\gpu\sdl\glTexImage3DMultisampleCoverageNV(input_target input_coverageSamples input_colorSamples input_internalFormat input_width input_height input_depth input_fixedSampleLocations)
  ```

  Source: [SDL_opengl_glext.h:11542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11542) · [LMX adapter: image.lm2:22868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22868) · [gl.xml:24682](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24682)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bf063216633242df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexStorage1D`](../../docs/core_catalog/bindings/image.lm2#L21981)

  **Call shape [`glTexStorage1D`](../../docs/core_catalog/bindings/image.lm2#L21981):**

  ```lm2
  image\gpu\sdl\glTexStorage1D(input_target input_levels input_internalformat input_width)
  ```

  Source: [SDL_opengl_glext.h:2455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2455) · [LMX adapter: image.lm2:21969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21969) · [glTexStorage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_faddc368fc63d651).

  **Further reading:** [DevDocs: glTexStorage1D](https://devdocs.io/opengl~4/gltexstorage1d.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexStorage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L21990)

  **Call shape [`glTexStorage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L21990):**

  ```lm2
  image\gpu\sdl\glTexStorage1DEXT(input_target input_levels input_internalformat input_width)
  ```

  Source: [SDL_opengl_glext.h:8971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8971) · [LMX adapter: image.lm2:21969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21969) · [glTexStorage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9ddb855d97e31270).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexStorage2D`](../../docs/core_catalog/bindings/image.lm2#L22010)

  **Call shape [`glTexStorage2D`](../../docs/core_catalog/bindings/image.lm2#L22010):**

  ```lm2
  image\gpu\sdl\glTexStorage2D(input_target input_levels input_internalformat input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2456) · [LMX adapter: image.lm2:21995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21995) · [glTexStorage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5d32397b3c2ae333).

  **Further reading:** [DevDocs: glTexStorage2D](https://devdocs.io/opengl~4/gltexstorage2d.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexStorage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L22021)

  **Call shape [`glTexStorage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L22021):**

  ```lm2
  image\gpu\sdl\glTexStorage2DEXT(input_target input_levels input_internalformat input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:8972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8972) · [LMX adapter: image.lm2:21995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21995) · [glTexStorage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a1cf73ef094ad6bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexStorage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L22131)

  **Call shape [`glTexStorage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L22131):**

  ```lm2
  image\gpu\sdl\glTexStorage2DMultisample(input_target input_samples input_internalformat input_width input_height input_fixedsamplelocations)
  ```

  Source: [SDL_opengl_glext.h:2793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2793) · [LMX adapter: image.lm2:22099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22099) · [glTexStorage2DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage2DMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ac9712e959dae167).

  **Further reading:** [DevDocs: glTexStorage2DMultisample](https://devdocs.io/opengl~4/gltexstorage2dmultisample.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexStorage3D`](../../docs/core_catalog/bindings/image.lm2#L22178)

  **Call shape [`glTexStorage3D`](../../docs/core_catalog/bindings/image.lm2#L22178):**

  ```lm2
  image\gpu\sdl\glTexStorage3D(input_target input_levels input_internalformat input_width input_height input_depth)
  ```

  Source: [SDL_opengl_glext.h:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2457) · [LMX adapter: image.lm2:22161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22161) · [glTexStorage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_44be42a31a062dae).

  **Further reading:** [DevDocs: glTexStorage3D](https://devdocs.io/opengl~4/gltexstorage3d.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexStorage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L22190)

  **Call shape [`glTexStorage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L22190):**

  ```lm2
  image\gpu\sdl\glTexStorage3DEXT(input_target input_levels input_internalformat input_width input_height input_depth)
  ```

  Source: [SDL_opengl_glext.h:8973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8973) · [LMX adapter: image.lm2:22161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22161) · [glTexStorage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d4db3346bf801bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexStorage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L22254)

  **Call shape [`glTexStorage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L22254):**

  ```lm2
  image\gpu\sdl\glTexStorage3DMultisample(input_target input_samples input_internalformat input_width input_height input_depth input_fixedsamplelocations)
  ```

  Source: [SDL_opengl_glext.h:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2794) · [LMX adapter: image.lm2:22219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22219) · [glTexStorage3DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3DMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92d10290d32f271e).

  **Further reading:** [DevDocs: glTexStorage3DMultisample](https://devdocs.io/opengl~4/gltexstorage3dmultisample.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexStorage3DMultisampleOES`](../../docs/core_catalog/bindings/image.lm2#L22215)

  **Call shape [`glTexStorage3DMultisampleOES`](../../docs/core_catalog/bindings/image.lm2#L22215):**

  ```lm2
  image\gpu\sdl\glTexStorage3DMultisampleOES(input_target input_samples input_internalformat input_width input_height input_depth input_fixedsamplelocations)
  ```

  Source: [SDL_opengles2_gl2ext.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-718) · [LMX adapter: image.lm2:22195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22195) · [glTexStorage3DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3DMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_283cef5115614ba6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexStorageAttribs2DEXT`](../../docs/core_catalog/bindings/image.lm2#L22369)

  **Call shape [`glTexStorageAttribs2DEXT`](../../docs/core_catalog/bindings/image.lm2#L22369):**

  ```lm2
  image\gpu\sdl\glTexStorageAttribs2DEXT(input_target input_levels input_internalformat input_width input_height input_attrib_list)
  ```

  Source: [SDL_opengles2_gl2ext.h:2320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2320) · [LMX adapter: image.lm2:22354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22354) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f55b95eee4e2f53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexStorageAttribs3DEXT`](../../docs/core_catalog/bindings/image.lm2#L22327)

  **Call shape [`glTexStorageAttribs3DEXT`](../../docs/core_catalog/bindings/image.lm2#L22327):**

  ```lm2
  image\gpu\sdl\glTexStorageAttribs3DEXT(input_target input_levels input_internalformat input_width input_height input_depth input_attrib_list)
  ```

  Source: [SDL_opengles2_gl2ext.h:2321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2321) · [LMX adapter: image.lm2:22310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22310) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_faf573d434c0eadf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexStorageMem1DEXT`](../../docs/core_catalog/bindings/image.lm2#L22389)

  **Call shape [`glTexStorageMem1DEXT`](../../docs/core_catalog/bindings/image.lm2#L22389):**

  ```lm2
  image\gpu\sdl\glTexStorageMem1DEXT(input_target input_levels input_internalFormat input_width input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:8091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8091) · [LMX adapter: image.lm2:22374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22374) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_722c89f00d71be5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexStorageMem2DEXT`](../../docs/core_catalog/bindings/image.lm2#L22349)

  **Call shape [`glTexStorageMem2DEXT`](../../docs/core_catalog/bindings/image.lm2#L22349):**

  ```lm2
  image\gpu\sdl\glTexStorageMem2DEXT(input_target input_levels input_internalFormat input_width input_height input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:8081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8081) · [LMX adapter: image.lm2:22332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22332) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f588ffdd0d2652d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L22156)

  **Call shape [`glTexStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L22156):**

  ```lm2
  image\gpu\sdl\glTexStorageMem2DMultisampleEXT(input_target input_samples input_internalFormat input_width input_height input_fixedSampleLocations input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:8082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8082) · [LMX adapter: image.lm2:22136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22136) · [gl.xml:24979](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24979)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dce880dc213416cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexStorageMem3DEXT`](../../docs/core_catalog/bindings/image.lm2#L22305)

  **Call shape [`glTexStorageMem3DEXT`](../../docs/core_catalog/bindings/image.lm2#L22305):**

  ```lm2
  image\gpu\sdl\glTexStorageMem3DEXT(input_target input_levels input_internalFormat input_width input_height input_depth input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:8083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8083) · [LMX adapter: image.lm2:22286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22286) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3d25f08de6f8e0a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L22281)

  **Call shape [`glTexStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L22281):**

  ```lm2
  image\gpu\sdl\glTexStorageMem3DMultisampleEXT(input_target input_samples input_internalFormat input_width input_height input_depth input_fixedSampleLocations input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:8084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8084) · [LMX adapter: image.lm2:22259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22259) · [gl.xml:25001](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25001)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b0309ce1bc13edda).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexStorageSparseAMD`](../../docs/core_catalog/bindings/image.lm2#L16070)

  **Call shape [`glTexStorageSparseAMD`](../../docs/core_catalog/bindings/image.lm2#L16070):**

  ```lm2
  image\gpu\sdl\glTexStorageSparseAMD(input_target input_internalFormat input_width input_height input_depth input_layers input_flags)
  ```

  Source: [SDL_opengl_glext.h:6054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6054) · [LMX adapter: image.lm2:16053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16053) · [gl.xml:25013](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25013)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9fc095b63fedaa27).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L34130)

  **Call shape [`glTextureImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L34130):**

  ```lm2
  image\gpu\sdl\glTextureImage2DMultisampleCoverageNV(input_texture input_target input_coverageSamples input_colorSamples input_internalFormat input_width input_height input_fixedSampleLocations)
  ```

  Source: [SDL_opengl_glext.h:11545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11545) · [LMX adapter: image.lm2:34110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34110) · [gl.xml:25225](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25225)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3f837d57b56573e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L34157)

  **Call shape [`glTextureImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L34157):**

  ```lm2
  image\gpu\sdl\glTextureImage3DMultisampleCoverageNV(input_texture input_target input_coverageSamples input_colorSamples input_internalFormat input_width input_height input_depth input_fixedSampleLocations)
  ```

  Source: [SDL_opengl_glext.h:11546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11546) · [LMX adapter: image.lm2:34135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34135) · [gl.xml:25260](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25260)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cd59666dec56b3e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-pixels"></a>
### Pixel transfer and reading

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `texunit`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `xoffset`, `yoffset`, `zoffset`, `dstX`, `dstY`, `dstZ`, `srcX`, `srcY`, `srcZ`, `width`, `height`, `depth`, `srcWidth`, `srcHeight`, `srcDepth` | Region origin and dimensions in pixels or texels. src/dst refer to source and destination images; 3D regions also have depth. |
| `format`, `internalformat`, `internalFormat`, `type` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `pixels` | Pixel storage: input to Upload/Image/SubImage and output of Get/Read. With a pixel-buffer object bound, the pointer can specify a buffer offset. |
| `size4d`, `border`, `woffset` | Readback capacity in bytes, compressed-image size, fourth-dimension extent/offset and the operation’s border. |
| `level`, `dstLevel`, `srcLevel` | Mip level, layer or cubemap face; sourceBaseLevel/sourceLevelCount selects a mip-level range. |
| `srcName`, `dstName`, `srcTarget`, `dstTarget`, `srcGpu`, `dstGpuMask` | Copy pass and source/destination images or region descriptions; multi-GPU copies select source GPU and destination mask separately. |
| `samples`, `fixedSampleLocations`, `fixedsamplelocations` | Multisample count/positions, or scaling filter for a copy. |

- [`image\gpu\glMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15441)

  **Call shape [`glMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15441):**

  ```lm2
  image\gpu\sdl\glMultiTexImage1DEXT(input_texunit input_target input_level input_internalformat input_width input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7413) · [LMX adapter: image.lm2:15420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15420) · [gl.xml:19049](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19049)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_821a9b7945eb8af9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15520)

  **Call shape [`glMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15520):**

  ```lm2
  image\gpu\sdl\glMultiTexImage2DEXT(input_texunit input_target input_level input_internalformat input_width input_height input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7414) · [LMX adapter: image.lm2:15497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15497) · [gl.xml:19061](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19061)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f479e23b3bb804e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L15550)

  **Call shape [`glMultiTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L15550):**

  ```lm2
  image\gpu\sdl\glMultiTexImage3DEXT(input_texunit input_target input_level input_internalformat input_width input_height input_depth input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7426) · [LMX adapter: image.lm2:15525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15525) · [gl.xml:19074](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19074)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a4800a2165706868).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15391)

  **Call shape [`glMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15391):**

  ```lm2
  image\gpu\sdl\glMultiTexSubImage1DEXT(input_texunit input_target input_level input_xoffset input_width input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7415) · [LMX adapter: image.lm2:15372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15372) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_101baf37d80c6e6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15256)

  **Call shape [`glMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15256):**

  ```lm2
  image\gpu\sdl\glMultiTexSubImage2DEXT(input_texunit input_target input_level input_xoffset input_yoffset input_width input_height input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7416) · [LMX adapter: image.lm2:15233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15233) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3328a1a97c40095d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L15228)

  **Call shape [`glMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L15228):**

  ```lm2
  image\gpu\sdl\glMultiTexSubImage3DEXT(input_texunit input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7427) · [LMX adapter: image.lm2:15201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15201) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9a88c698ca4696f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastCopyImageSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L31553)

  **Call shape [`glMulticastCopyImageSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L31553):**

  ```lm2
  image\gpu\sdl\glMulticastCopyImageSubDataNV(input_srcGpu input_dstGpuMask input_srcName input_srcTarget input_srcLevel input_srcX input_srcY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_srcWidth input_srcHeight input_srcDepth)
  ```

  Source: [SDL_opengl_glext.h:10450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10450) · [LMX adapter: image.lm2:31516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31516) · [gl.xml:19213](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19213)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e32448a2e77ed87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L20957)

  **Call shape [`glTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L20957):**

  ```lm2
  image\gpu\sdl\glTexImage1D(input_target input_level input_internalFormat input_width input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1327) · [LMX adapter: image.lm2:20927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20927) · [glTexImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b66b4a440db24d14).

  **Further reading:** [DevDocs: glTexImage1D](https://devdocs.io/opengl~4/glteximage1d.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L21000)

  **Call shape [`glTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L21000):**

  ```lm2
  image\gpu\sdl\glTexImage2D(input_target input_level input_internalFormat input_width input_height input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1333) · [LMX adapter: image.lm2:20962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20962) · [glTexImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b8ace0ef2dad245c).

  **Further reading:** [DevDocs: glTexImage2D](https://devdocs.io/opengl~4/glteximage2d.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexImage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L22118)

  **Call shape [`glTexImage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L22118):**

  ```lm2
  image\gpu\sdl\glTexImage2DMultisample(input_target input_samples input_internalformat input_width input_height input_fixedsamplelocations)
  ```

  <a id="worked-capi_860f1a48a61d1965"></a>
  **LMX example · `glTexImage2DMultisample`**

  Count calls to `glTexImage2DMultisample` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glTexImage2DMultisample(target samples internalformat width height fixedsamplelocations)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:1784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1784) · [LMX adapter: image.lm2:22099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22099) · [glTexImage2DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexImage2DMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_860f1a48a61d1965).

  **Further reading:** [DevDocs: glTexImage2DMultisample](https://devdocs.io/opengl~4/glteximage2dmultisample.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexImage3D`](../../docs/core_catalog/bindings/image.lm2#L21043)

  **Call shape [`glTexImage3D`](../../docs/core_catalog/bindings/image.lm2#L21043):**

  ```lm2
  image\gpu\sdl\glTexImage3D(input_target input_level input_internalFormat input_width input_height input_depth input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl.h:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2237) · [LMX adapter: image.lm2:21005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21005) · [glTexImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e82f5e769e7b1b19).

  **Further reading:** [DevDocs: glTexImage3D](https://devdocs.io/opengl~4/glteximage3d.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L19706)

  **Call shape [`glTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L19706):**

  ```lm2
  image\gpu\sdl\glTexImage3DEXT(input_target input_level input_internalformat input_width input_height input_depth input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:8646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8646) · [LMX adapter: image.lm2:19683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19683) · [gl.xml:24657](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24657)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_163eb90a7f8d3ec1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexImage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L22240)

  **Call shape [`glTexImage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L22240):**

  ```lm2
  image\gpu\sdl\glTexImage3DMultisample(input_target input_samples input_internalformat input_width input_height input_depth input_fixedsamplelocations)
  ```

  Source: [SDL_opengl_glext.h:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1785) · [LMX adapter: image.lm2:22219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22219) · [glTexImage3DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexImage3DMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_537480a7ab5693cf).

  **Further reading:** [DevDocs: glTexImage3DMultisample](https://devdocs.io/opengl~4/glteximage3dmultisample.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L19679)

  **Call shape [`glTexImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L19679):**

  ```lm2
  image\gpu\sdl\glTexImage3DOES(input_target input_level input_internalformat input_width input_height input_depth input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengles2_gl2ext.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-588) · [LMX adapter: image.lm2:19656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19656) · [gl.xml:24693](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24693)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90797a9e3a276404).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L19825)

  **Call shape [`glTexImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L19825):**

  ```lm2
  image\gpu\sdl\glTexImage4DSGIS(input_target input_level input_internalformat input_width input_height input_depth input_size4d input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:12501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12501) · [LMX adapter: image.lm2:19800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19800) · [gl.xml:24706](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24706)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_528b8910a4af19ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L20872)

  **Call shape [`glTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L20872):**

  ```lm2
  image\gpu\sdl\glTexSubImage1D(input_target input_level input_xoffset input_width input_format input_type input_pixels)
  ```

  Source: [SDL_opengl.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1363) · [LMX adapter: image.lm2:20847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20847) · [glTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f3a4e2c3bc85787).

  **Further reading:** [DevDocs: glTexSubImage1D](https://devdocs.io/opengl~4/gltexsubimage1d.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L20842)

  **Call shape [`glTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L20842):**

  ```lm2
  image\gpu\sdl\glTexSubImage1DEXT(input_target input_level input_xoffset input_width input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8580) · [LMX adapter: image.lm2:20817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20817) · [glTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f24f286d22ced8f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L20750)

  **Call shape [`glTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L20750):**

  ```lm2
  image\gpu\sdl\glTexSubImage2D(input_target input_level input_xoffset input_yoffset input_width input_height input_format input_type input_pixels)
  ```

  Source: [SDL_opengl.h:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1369) · [LMX adapter: image.lm2:20719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20719) · [glTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87a39f44bfb6af48).

  **Further reading:** [DevDocs: glTexSubImage2D](https://devdocs.io/opengl~4/gltexsubimage2d.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L20714)

  **Call shape [`glTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L20714):**

  ```lm2
  image\gpu\sdl\glTexSubImage2DEXT(input_target input_level input_xoffset input_yoffset input_width input_height input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8581) · [LMX adapter: image.lm2:20683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20683) · [glTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7dcfbe07daa8aa13).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L20553)

  **Call shape [`glTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L20553):**

  ```lm2
  image\gpu\sdl\glTexSubImage3D(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Source: [SDL_opengl.h:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2244) · [LMX adapter: image.lm2:20520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20520) · [glTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35bcdb43c5d83762).

  **Further reading:** [DevDocs: glTexSubImage3D](https://devdocs.io/opengl~4/gltexsubimage3d.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L20515)

  **Call shape [`glTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L20515):**

  ```lm2
  image\gpu\sdl\glTexSubImage3DEXT(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:8647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8647) · [LMX adapter: image.lm2:20482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20482) · [glTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7175d1a5ddeefc38).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L20478)

  **Call shape [`glTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L20478):**

  ```lm2
  image\gpu\sdl\glTexSubImage3DOES(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Source: [SDL_opengles2_gl2ext.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-589) · [LMX adapter: image.lm2:20453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20453) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c0758fab9381b46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexSubImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L20354)

  **Call shape [`glTexSubImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L20354):**

  ```lm2
  image\gpu\sdl\glTexSubImage4DSGIS(input_target input_level input_xoffset input_yoffset input_zoffset input_woffset input_width input_height input_depth input_size4d input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:12502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12502) · [LMX adapter: image.lm2:20325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20325) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_262ff5b4ff5e27b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33761)

  **Call shape [`glTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33761):**

  ```lm2
  image\gpu\sdl\glTextureImage1DEXT(input_texture input_target input_level input_internalformat input_width input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7376) · [LMX adapter: image.lm2:33740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33740) · [gl.xml:25200](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25200)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_219547696d1fa5ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33789)

  **Call shape [`glTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33789):**

  ```lm2
  image\gpu\sdl\glTextureImage2DEXT(input_texture input_target input_level input_internalformat input_width input_height input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7377) · [LMX adapter: image.lm2:33766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33766) · [gl.xml:25212](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25212)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_146fa2d5ef3af2dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureImage2DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L34056)

  **Call shape [`glTextureImage2DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L34056):**

  ```lm2
  image\gpu\sdl\glTextureImage2DMultisampleNV(input_texture input_target input_samples input_internalFormat input_width input_height input_fixedSampleLocations)
  ```

  Source: [SDL_opengl_glext.h:11543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11543) · [LMX adapter: image.lm2:34038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34038) · [gl.xml:25236](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25236)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04f225492a53dd96).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L33819)

  **Call shape [`glTextureImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L33819):**

  ```lm2
  image\gpu\sdl\glTextureImage3DEXT(input_texture input_target input_level input_internalformat input_width input_height input_depth input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7389) · [LMX adapter: image.lm2:33794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33794) · [gl.xml:25246](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25246)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48fe3480af5b563a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureImage3DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L34081)

  **Call shape [`glTextureImage3DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L34081):**

  ```lm2
  image\gpu\sdl\glTextureImage3DMultisampleNV(input_texture input_target input_samples input_internalFormat input_width input_height input_depth input_fixedSampleLocations)
  ```

  Source: [SDL_opengl_glext.h:11544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11544) · [LMX adapter: image.lm2:34061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34061) · [gl.xml:25272](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25272)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_674ec5134ff9d72c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-sampling"></a>
### Samplers, filtering and parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `texunit`, `sampler`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `pname`, `param`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `n` | Texture/sampler pairs, pass, first slot and binding/object count. |
| `filter`, `weights` | Selected filter and its weight array. |
| `layer`, `focalPoint`, `focalX`, `focalY`, `gainX`, `gainY`, `foveaArea` | Foveated-rendering layer/focal point: position, per-axis gain and high-detail area. |

- [`image\gpu\glMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L14444)

  **Call shape [`glMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L14444):**

  ```lm2
  image\gpu\sdl\glMultiTexParameterIivEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7495) · [LMX adapter: image.lm2:14425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14425) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_428abd86e2e9506c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L14468)

  **Call shape [`glMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L14468):**

  ```lm2
  image\gpu\sdl\glMultiTexParameterIuivEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7496) · [LMX adapter: image.lm2:14457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14457) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6e870b021af95e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L13576)

  **Call shape [`glMultiTexParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L13576):**

  ```lm2
  image\gpu\sdl\glMultiTexParameterfEXT(input_texunit input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7411) · [LMX adapter: image.lm2:13557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13557) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df2c02384ba6e28a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L14405)

  **Call shape [`glMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L14405):**

  ```lm2
  image\gpu\sdl\glMultiTexParameterfvEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7412) · [LMX adapter: image.lm2:14386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14386) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e0ccf1f64a9d9d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L13615)

  **Call shape [`glMultiTexParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L13615):**

  ```lm2
  image\gpu\sdl\glMultiTexParameteriEXT(input_texunit input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7409) · [LMX adapter: image.lm2:13596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13596) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_698f8bc2e7226bec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L14452)

  **Call shape [`glMultiTexParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L14452):**

  ```lm2
  image\gpu\sdl\glMultiTexParameterivEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7410) · [LMX adapter: image.lm2:14425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14425) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27872552cf3e07b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSamplerParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L36394)

  **Call shape [`glSamplerParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L36394):**

  ```lm2
  image\gpu\sdl\glSamplerParameterIiv(input_sampler input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:1878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1878) · [LMX adapter: image.lm2:36381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36381) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f50c965869993630).

  **Further reading:** [DevDocs: glSamplerParameterIiv](https://devdocs.io/opengl~4/glsamplerparameter.xhtml#glSamplerParameterIiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSamplerParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L36422)

  **Call shape [`glSamplerParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L36422):**

  ```lm2
  image\gpu\sdl\glSamplerParameterIivEXT(input_sampler input_pname input_param)
  ```

  Source: [SDL_opengles2_gl2ext.h:2117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2117) · [LMX adapter: image.lm2:36409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36409) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_acd3a534d6d8fb71).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSamplerParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L36433)

  **Call shape [`glSamplerParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L36433):**

  ```lm2
  image\gpu\sdl\glSamplerParameterIivOES(input_sampler input_pname input_param)
  ```

  Source: [SDL_opengles2_gl2ext.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-614) · [LMX adapter: image.lm2:36409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36409) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8488bb975b583f7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSamplerParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L36500)

  **Call shape [`glSamplerParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L36500):**

  ```lm2
  image\gpu\sdl\glSamplerParameterIuiv(input_sampler input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:1879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1879) · [LMX adapter: image.lm2:36487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36487) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f93b76da84b59e4).

  **Further reading:** [DevDocs: glSamplerParameterIuiv](https://devdocs.io/opengl~4/glsamplerparameter.xhtml#glSamplerParameterIuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L36517)

  **Call shape [`glSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L36517):**

  ```lm2
  image\gpu\sdl\glSamplerParameterIuivEXT(input_sampler input_pname input_param)
  ```

  Source: [SDL_opengles2_gl2ext.h:2118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2118) · [LMX adapter: image.lm2:36504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36504) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f8d1ca3d80e6de0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSamplerParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L36528)

  **Call shape [`glSamplerParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L36528):**

  ```lm2
  image\gpu\sdl\glSamplerParameterIuivOES(input_sampler input_pname input_param)
  ```

  Source: [SDL_opengles2_gl2ext.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-615) · [LMX adapter: image.lm2:36504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36504) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8bed35bf6fdcb77b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSamplerParameterf`](../../docs/core_catalog/bindings/image.lm2#L32991)

  **Call shape [`glSamplerParameterf`](../../docs/core_catalog/bindings/image.lm2#L32991):**

  ```lm2
  image\gpu\sdl\glSamplerParameterf(input_sampler input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1876) · [LMX adapter: image.lm2:32979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32979) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_010a505b0fc986c2).

  **Further reading:** [DevDocs: glSamplerParameterf](https://devdocs.io/opengl~4/glsamplerparameter.xhtml#glSamplerParameterf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSamplerParameterfv`](../../docs/core_catalog/bindings/image.lm2#L36319)

  **Call shape [`glSamplerParameterfv`](../../docs/core_catalog/bindings/image.lm2#L36319):**

  ```lm2
  image\gpu\sdl\glSamplerParameterfv(input_sampler input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1877) · [LMX adapter: image.lm2:36306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36306) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_224b1491a2392165).

  **Further reading:** [DevDocs: glSamplerParameterfv](https://devdocs.io/opengl~4/glsamplerparameter.xhtml#glSamplerParameterfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSamplerParameteri`](../../docs/core_catalog/bindings/image.lm2#L33111)

  **Call shape [`glSamplerParameteri`](../../docs/core_catalog/bindings/image.lm2#L33111):**

  ```lm2
  image\gpu\sdl\glSamplerParameteri(input_sampler input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:1874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1874) · [LMX adapter: image.lm2:33099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33099) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee8dc88e184560a6).

  **Further reading:** [DevDocs: glSamplerParameteri](https://devdocs.io/opengl~4/glsamplerparameter.xhtml#glSamplerParameteri) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSamplerParameteriv`](../../docs/core_catalog/bindings/image.lm2#L36405)

  **Call shape [`glSamplerParameteriv`](../../docs/core_catalog/bindings/image.lm2#L36405):**

  ```lm2
  image\gpu\sdl\glSamplerParameteriv(input_sampler input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:1875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1875) · [LMX adapter: image.lm2:36381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36381) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76939814d7e4f41f).

  **Further reading:** [DevDocs: glSamplerParameteriv](https://devdocs.io/opengl~4/glsamplerparameter.xhtml#glSamplerParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexBumpParameterfvATI`](../../docs/core_catalog/bindings/image.lm2#L26583)

  **Call shape [`glTexBumpParameterfvATI`](../../docs/core_catalog/bindings/image.lm2#L26583):**

  ```lm2
  image\gpu\sdl\glTexBumpParameterfvATI(input_pname input_param)
  ```

  <a id="worked-capi_a2402a4595ca6819"></a>
  **LMX example · `glTexBumpParameterfvATI`**

  Count calls to `glTexBumpParameterfvATI` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glTexBumpParameterfvATI(pname param)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:6377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6377) · [LMX adapter: image.lm2:26576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26576)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2402a4595ca6819).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexBumpParameterivATI`](../../docs/core_catalog/bindings/image.lm2#L26831)

  **Call shape [`glTexBumpParameterivATI`](../../docs/core_catalog/bindings/image.lm2#L26831):**

  ```lm2
  image\gpu\sdl\glTexBumpParameterivATI(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:6376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6376) · [LMX adapter: image.lm2:26824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26824)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cd238948843d98da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexFilterFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L16174)

  **Call shape [`glTexFilterFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L16174):**

  ```lm2
  image\gpu\sdl\glTexFilterFuncSGIS(input_target input_filter input_n input_weights)
  ```

  Source: [SDL_opengl_glext.h:12533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12533) · [LMX adapter: image.lm2:16163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16163) · [gl.xml:24510](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24510)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca4bf79e21b0dade).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L18186)

  **Call shape [`glTexParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L18186):**

  ```lm2
  image\gpu\sdl\glTexParameterIiv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1551) · [LMX adapter: image.lm2:18126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18126) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e571667132529e28).

  **Further reading:** [DevDocs: glTexParameterIiv](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTexParameterIiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L18201)

  **Call shape [`glTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L18201):**

  ```lm2
  image\gpu\sdl\glTexParameterIivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8823) · [LMX adapter: image.lm2:18126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18126) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e974704f0f89d12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L18274)

  **Call shape [`glTexParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L18274):**

  ```lm2
  image\gpu\sdl\glTexParameterIivOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-610) · [LMX adapter: image.lm2:18257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18257) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c6d03d1c24f0fa15).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L18296)

  **Call shape [`glTexParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L18296):**

  ```lm2
  image\gpu\sdl\glTexParameterIuiv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1552) · [LMX adapter: image.lm2:18279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18279) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e9be3e5730f9369e).

  **Further reading:** [DevDocs: glTexParameterIuiv](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTexParameterIuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L18311)

  **Call shape [`glTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L18311):**

  ```lm2
  image\gpu\sdl\glTexParameterIuivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8824) · [LMX adapter: image.lm2:18279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18279) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f18d66b3c573c41f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L18332)

  **Call shape [`glTexParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L18332):**

  ```lm2
  image\gpu\sdl\glTexParameterIuivOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-611) · [LMX adapter: image.lm2:18315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18315) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88c2db4060d58e9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexParameterf`](../../docs/core_catalog/bindings/image.lm2#L14668)

  **Call shape [`glTexParameterf`](../../docs/core_catalog/bindings/image.lm2#L14668):**

  ```lm2
  image\gpu\sdl\glTexParameterf(input_target input_pname input_param)
  ```

  Source: [SDL_opengl.h:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1308) · [LMX adapter: image.lm2:14640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14640) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4656582175b4050c).

  **Further reading:** [DevDocs: glTexParameterf](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTexParameterf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexParameterfv`](../../docs/core_catalog/bindings/image.lm2#L18045)

  **Call shape [`glTexParameterfv`](../../docs/core_catalog/bindings/image.lm2#L18045):**

  ```lm2
  image\gpu\sdl\glTexParameterfv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1311) · [LMX adapter: image.lm2:17997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17997) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c381eca0bf8a4ab).

  **Further reading:** [DevDocs: glTexParameterfv](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTexParameterfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexParameteri`](../../docs/core_catalog/bindings/image.lm2#L14853)

  **Call shape [`glTexParameteri`](../../docs/core_catalog/bindings/image.lm2#L14853):**

  ```lm2
  image\gpu\sdl\glTexParameteri(input_target input_pname input_param)
  ```

  Source: [SDL_opengl.h:1309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1309) · [LMX adapter: image.lm2:14825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14825) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb33075e589ec1ba).

  **Further reading:** [DevDocs: glTexParameteri](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTexParameteri) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexParameteriv`](../../docs/core_catalog/bindings/image.lm2#L18253)

  **Call shape [`glTexParameteriv`](../../docs/core_catalog/bindings/image.lm2#L18253):**

  ```lm2
  image\gpu\sdl\glTexParameteriv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1313) · [LMX adapter: image.lm2:18205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18205) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d57d50bf9fc6fe37).

  **Further reading:** [DevDocs: glTexParameteriv](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTexParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexParameterxOES`](../../docs/core_catalog/bindings/image.lm2#L14542)

  **Call shape [`glTexParameterxOES`](../../docs/core_catalog/bindings/image.lm2#L14542):**

  ```lm2
  image\gpu\sdl\glTexParameterxOES(input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5557) · [LMX adapter: image.lm2:14519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14519) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8eef13ff652dabaf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L17854)

  **Call shape [`glTexParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L17854):**

  ```lm2
  image\gpu\sdl\glTexParameterxvOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5558) · [LMX adapter: image.lm2:17831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17831) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98ae4bb993ae5cb1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L43613)

  **Call shape [`glTextureFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L43613):**

  ```lm2
  image\gpu\sdl\glTextureFoveationParametersQCOM(input_texture input_layer input_focalPoint input_focalX input_focalY input_gainX input_gainY input_foveaArea)
  ```

  Source: [SDL_opengles2_gl2ext.h:3962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3962) · [LMX adapter: image.lm2:43594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43594) · [gl.xml:25189](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25189)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2737e31b4926b2dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L36482)

  **Call shape [`glTextureParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L36482):**

  ```lm2
  image\gpu\sdl\glTextureParameterIiv(input_texture input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3081) · [LMX adapter: image.lm2:36468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36468) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa17da109305ac59).

  **Further reading:** [DevDocs: glTextureParameterIiv](https://devdocs.io/opengl~4/gltexparameter.xhtml#glTextureParameterIiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-coordinates"></a>
### Texture coordinates

**Arguments**

Packed `*P*ui` forms pass one `uint`; `*P*uiv` passes its address. `type` selects packing.

| Parameters | Meaning and use |
| --- | --- |
| `s`, `t`, `r`, `q`, `v`, `w`, `x`, `y`, `z`, `coords`, `p` | Texture-coordinate components or their array. Vector variants read the number of components stated in the method name. |
| `target`, `texture`, `texunit` | Texture unit or object whose coordinates are set/read. |
| `pointer`, `ptr`, `stride`, `ptrstride`, `size`, `type` | Coordinate array or buffer with offset; size is component count, type is component type, and stride is record spacing in bytes. vaobj selects a vertex array. |
| `coord`, `count`, `n`, `tc`, `rc`, `swizzle`, `dst` | Selected coordinate, record count, component swizzle and result storage. |
| `nx`, `ny`, `nz`, `g`, `b`, `a`, `c` | Additional normal or color in combined vertex-submission methods. |

- [`image\gpu\glMultiTexCoord2dvARB`](../../docs/core_catalog/bindings/image.lm2#L26385)

  **Call shape [`glMultiTexCoord2dvARB`](../../docs/core_catalog/bindings/image.lm2#L26385):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2dvARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2968) · [LMX adapter: image.lm2:26348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26348) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_602e204526cfef2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L18768)

  **Call shape [`glMultiTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L18768):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2f(input_target input_s input_t)
  ```

  Source: [SDL_opengl.h:2747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2747) · [LMX adapter: image.lm2:18755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18755) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_15b0f3a2528d5ace).

  **Further reading:** [DevDocs: glMultiTexCoord2f](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord2f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2fARB`](../../docs/core_catalog/bindings/image.lm2#L18779)

  **Call shape [`glMultiTexCoord2fARB`](../../docs/core_catalog/bindings/image.lm2#L18779):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2fARB(input_target input_s input_t)
  ```

  Source: [SDL_opengl.h:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2969) · [LMX adapter: image.lm2:18755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18755) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_97e925c5d96f4642).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L26744)

  **Call shape [`glMultiTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L26744):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2fv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2749) · [LMX adapter: image.lm2:26716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26716) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b56df0598530f1ae).

  **Further reading:** [DevDocs: glMultiTexCoord2fv](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord2fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2fvARB`](../../docs/core_catalog/bindings/image.lm2#L26753)

  **Call shape [`glMultiTexCoord2fvARB`](../../docs/core_catalog/bindings/image.lm2#L26753):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2fvARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2970) · [LMX adapter: image.lm2:26716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26716) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c538731e8912e56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L19070)

  **Call shape [`glMultiTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L19070):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2hNV(input_target input_s input_t)
  ```

  Source: [SDL_opengl_glext.h:10607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10607) · [LMX adapter: image.lm2:19061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19061) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_edfc517b59453729).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L26807)

  **Call shape [`glMultiTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L26807):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2hvNV(input_target input_v)
  ```

  Source: [SDL_opengl_glext.h:10608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10608) · [LMX adapter: image.lm2:26794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26794) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7f72c13fa39cecc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L19996)

  **Call shape [`glMultiTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L19996):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2i(input_target input_s input_t)
  ```

  Source: [SDL_opengl.h:2751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2751) · [LMX adapter: image.lm2:19983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19983) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_38f5d9e9b20de3be).

  **Further reading:** [DevDocs: glMultiTexCoord2i](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord2i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2iARB`](../../docs/core_catalog/bindings/image.lm2#L20007)

  **Call shape [`glMultiTexCoord2iARB`](../../docs/core_catalog/bindings/image.lm2#L20007):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2iARB(input_target input_s input_t)
  ```

  Source: [SDL_opengl.h:2971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2971) · [LMX adapter: image.lm2:19983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19983) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5567d2ce376cf1b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L26963)

  **Call shape [`glMultiTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L26963):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2iv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2753) · [LMX adapter: image.lm2:26935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26935) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_831de5efb65a5ef3).

  **Further reading:** [DevDocs: glMultiTexCoord2iv](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord2iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2ivARB`](../../docs/core_catalog/bindings/image.lm2#L26972)

  **Call shape [`glMultiTexCoord2ivARB`](../../docs/core_catalog/bindings/image.lm2#L26972):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2ivARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2972) · [LMX adapter: image.lm2:26935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26935) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08070b47a88a8cf4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L21755)

  **Call shape [`glMultiTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L21755):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2s(input_target input_s input_t)
  ```

  Source: [SDL_opengl.h:2755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2755) · [LMX adapter: image.lm2:21742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21742) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9cea54d25182bdd4).

  **Further reading:** [DevDocs: glMultiTexCoord2s](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord2s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2sARB`](../../docs/core_catalog/bindings/image.lm2#L21766)

  **Call shape [`glMultiTexCoord2sARB`](../../docs/core_catalog/bindings/image.lm2#L21766):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2sARB(input_target input_s input_t)
  ```

  Source: [SDL_opengl.h:2973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2973) · [LMX adapter: image.lm2:21742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21742) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42949b437e8c036c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L27119)

  **Call shape [`glMultiTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L27119):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2sv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2757) · [LMX adapter: image.lm2:27091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27091) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f4788358aa91df6e).

  **Further reading:** [DevDocs: glMultiTexCoord2sv](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord2sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2svARB`](../../docs/core_catalog/bindings/image.lm2#L27128)

  **Call shape [`glMultiTexCoord2svARB`](../../docs/core_catalog/bindings/image.lm2#L27128):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2svARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2974) · [LMX adapter: image.lm2:27091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27091) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fcfd9aaa72427bca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L18487)

  **Call shape [`glMultiTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L18487):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2xOES(input_texture input_s input_t)
  ```

  Source: [SDL_opengl_glext.h:5592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5592) · [LMX adapter: image.lm2:18478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18478) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa37bab347dad5ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L26478)

  **Call shape [`glMultiTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L26478):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2xvOES(input_texture input_coords)
  ```

  Source: [SDL_opengl_glext.h:5593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5593) · [LMX adapter: image.lm2:26465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26465) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3a3d8fbce09e8ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L12920)

  **Call shape [`glMultiTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L12920):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3bOES(input_texture input_s input_t input_r)
  ```

  Source: [SDL_opengl_glext.h:5382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5382) · [LMX adapter: image.lm2:12909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12909) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f356c97871fba3a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L26248)

  **Call shape [`glMultiTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L26248):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3bvOES(input_texture input_coords)
  ```

  Source: [SDL_opengl_glext.h:5383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5383) · [LMX adapter: image.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26229) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e81b6f3e9d324912).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L13126)

  **Call shape [`glMultiTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L13126):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3d(input_target input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:2759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2759) · [LMX adapter: image.lm2:13110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13110) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3044121bf182ff31).

  **Further reading:** [DevDocs: glMultiTexCoord3d](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord3d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3dARB`](../../docs/core_catalog/bindings/image.lm2#L13139)

  **Call shape [`glMultiTexCoord3dARB`](../../docs/core_catalog/bindings/image.lm2#L13139):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3dARB(input_target input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:2975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2975) · [LMX adapter: image.lm2:13110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13110) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b9f9e85bc6fe4b17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L26394)

  **Call shape [`glMultiTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L26394):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3dv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2761) · [LMX adapter: image.lm2:26348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26348) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6618875c69eb8e89).

  **Further reading:** [DevDocs: glMultiTexCoord3dv](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord3dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3dvARB`](../../docs/core_catalog/bindings/image.lm2#L26403)

  **Call shape [`glMultiTexCoord3dvARB`](../../docs/core_catalog/bindings/image.lm2#L26403):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3dvARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2976) · [LMX adapter: image.lm2:26348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26348) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eca29dac40af0e58).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L18853)

  **Call shape [`glMultiTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L18853):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3f(input_target input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:2763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2763) · [LMX adapter: image.lm2:18837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18837) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_74f1af255008e5b5).

  **Further reading:** [DevDocs: glMultiTexCoord3f](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord3f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3fARB`](../../docs/core_catalog/bindings/image.lm2#L18866)

  **Call shape [`glMultiTexCoord3fARB`](../../docs/core_catalog/bindings/image.lm2#L18866):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3fARB(input_target input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:2977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2977) · [LMX adapter: image.lm2:18837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18837) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c35b4ad32bc2795).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L26762)

  **Call shape [`glMultiTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L26762):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3fv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2765) · [LMX adapter: image.lm2:26716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26716) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d2eb2061be52c7d9).

  **Further reading:** [DevDocs: glMultiTexCoord3fv](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord3fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3fvARB`](../../docs/core_catalog/bindings/image.lm2#L26771)

  **Call shape [`glMultiTexCoord3fvARB`](../../docs/core_catalog/bindings/image.lm2#L26771):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3fvARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2978) · [LMX adapter: image.lm2:26716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26716) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_12cf2cd3adbb66eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L19086)

  **Call shape [`glMultiTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L19086):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3hNV(input_target input_s input_t input_r)
  ```

  Source: [SDL_opengl_glext.h:10609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10609) · [LMX adapter: image.lm2:19075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19075) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_89df083b4bacf2b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L26813)

  **Call shape [`glMultiTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L26813):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3hvNV(input_target input_v)
  ```

  Source: [SDL_opengl_glext.h:10610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10610) · [LMX adapter: image.lm2:26794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26794) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73bbdd8c501a41c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L20058)

  **Call shape [`glMultiTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L20058):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3i(input_target input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:2767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2767) · [LMX adapter: image.lm2:20042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20042) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77341d54a7574c3b).

  **Further reading:** [DevDocs: glMultiTexCoord3i](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord3i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3iARB`](../../docs/core_catalog/bindings/image.lm2#L20071)

  **Call shape [`glMultiTexCoord3iARB`](../../docs/core_catalog/bindings/image.lm2#L20071):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3iARB(input_target input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2979) · [LMX adapter: image.lm2:20042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20042) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_262dc2dcaa95d7fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L26981)

  **Call shape [`glMultiTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L26981):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3iv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2769) · [LMX adapter: image.lm2:26935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26935) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a4300f51375b7a8).

  **Further reading:** [DevDocs: glMultiTexCoord3iv](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord3iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3ivARB`](../../docs/core_catalog/bindings/image.lm2#L26990)

  **Call shape [`glMultiTexCoord3ivARB`](../../docs/core_catalog/bindings/image.lm2#L26990):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3ivARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2980) · [LMX adapter: image.lm2:26935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26935) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_00198742827d86c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L21817)

  **Call shape [`glMultiTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L21817):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3s(input_target input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2771) · [LMX adapter: image.lm2:21801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21801) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b9e6fed052a3c680).

  **Further reading:** [DevDocs: glMultiTexCoord3s](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord3s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3sARB`](../../docs/core_catalog/bindings/image.lm2#L21830)

  **Call shape [`glMultiTexCoord3sARB`](../../docs/core_catalog/bindings/image.lm2#L21830):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3sARB(input_target input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:2981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2981) · [LMX adapter: image.lm2:21801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21801) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_471d87ff97646478).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L27137)

  **Call shape [`glMultiTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L27137):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3sv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2773) · [LMX adapter: image.lm2:27091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27091) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ace57743d33a5ed).

  **Further reading:** [DevDocs: glMultiTexCoord3sv](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord3sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3svARB`](../../docs/core_catalog/bindings/image.lm2#L27146)

  **Call shape [`glMultiTexCoord3svARB`](../../docs/core_catalog/bindings/image.lm2#L27146):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3svARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2982) · [LMX adapter: image.lm2:27091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27091) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad8801e669cfa09d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L18503)

  **Call shape [`glMultiTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L18503):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3xOES(input_texture input_s input_t input_r)
  ```

  Source: [SDL_opengl_glext.h:5594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5594) · [LMX adapter: image.lm2:18492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18492) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_559f6fadd22c8517).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L26484)

  **Call shape [`glMultiTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L26484):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord3xvOES(input_texture input_coords)
  ```

  Source: [SDL_opengl_glext.h:5595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5595) · [LMX adapter: image.lm2:26465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26465) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea7c637b290641af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L12938)

  **Call shape [`glMultiTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L12938):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4bOES(input_texture input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl_glext.h:5384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5384) · [LMX adapter: image.lm2:12925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12925) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a22bc5482464732).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L26254)

  **Call shape [`glMultiTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L26254):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4bvOES(input_texture input_coords)
  ```

  Source: [SDL_opengl_glext.h:5385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5385) · [LMX adapter: image.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26229) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_373430fad436f370).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L13197)

  **Call shape [`glMultiTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L13197):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4d(input_target input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2775) · [LMX adapter: image.lm2:13178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13178) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc508c71983355bc).

  **Further reading:** [DevDocs: glMultiTexCoord4d](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord4d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4dARB`](../../docs/core_catalog/bindings/image.lm2#L13212)

  **Call shape [`glMultiTexCoord4dARB`](../../docs/core_catalog/bindings/image.lm2#L13212):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4dARB(input_target input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:2983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2983) · [LMX adapter: image.lm2:13178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13178) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_10b28031612927b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L26412)

  **Call shape [`glMultiTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L26412):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4dv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2777) · [LMX adapter: image.lm2:26348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26348) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a31a938fac707fe).

  **Further reading:** [DevDocs: glMultiTexCoord4dv](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord4dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4dvARB`](../../docs/core_catalog/bindings/image.lm2#L26421)

  **Call shape [`glMultiTexCoord4dvARB`](../../docs/core_catalog/bindings/image.lm2#L26421):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4dvARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2984) · [LMX adapter: image.lm2:26348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26348) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ced73e4e2c174f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L18924)

  **Call shape [`glMultiTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L18924):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4f(input_target input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2779) · [LMX adapter: image.lm2:18905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18905) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d4c12460ddee078).

  **Further reading:** [DevDocs: glMultiTexCoord4f](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord4f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4fARB`](../../docs/core_catalog/bindings/image.lm2#L18939)

  **Call shape [`glMultiTexCoord4fARB`](../../docs/core_catalog/bindings/image.lm2#L18939):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4fARB(input_target input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:2985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2985) · [LMX adapter: image.lm2:18905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18905) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_abf945e2f70d2ebd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L26780)

  **Call shape [`glMultiTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L26780):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4fv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2781) · [LMX adapter: image.lm2:26716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26716) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d4d4e4378da4766f).

  **Further reading:** [DevDocs: glMultiTexCoord4fv](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord4fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4fvARB`](../../docs/core_catalog/bindings/image.lm2#L26789)

  **Call shape [`glMultiTexCoord4fvARB`](../../docs/core_catalog/bindings/image.lm2#L26789):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4fvARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2986) · [LMX adapter: image.lm2:26716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26716) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a84764e180262506).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L19104)

  **Call shape [`glMultiTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L19104):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4hNV(input_target input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl_glext.h:10611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10611) · [LMX adapter: image.lm2:19091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19091) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f692d6bdf7f12345).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L26819)

  **Call shape [`glMultiTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L26819):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4hvNV(input_target input_v)
  ```

  Source: [SDL_opengl_glext.h:10612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10612) · [LMX adapter: image.lm2:26794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26794) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ac97e6cceb74282).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L20130)

  **Call shape [`glMultiTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L20130):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4i(input_target input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2783) · [LMX adapter: image.lm2:20111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20111) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4cbdb25044fdac1a).

  **Further reading:** [DevDocs: glMultiTexCoord4i](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord4i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4iARB`](../../docs/core_catalog/bindings/image.lm2#L20145)

  **Call shape [`glMultiTexCoord4iARB`](../../docs/core_catalog/bindings/image.lm2#L20145):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4iARB(input_target input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:2987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2987) · [LMX adapter: image.lm2:20111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20111) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a586adb5aaa0d550).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L26999)

  **Call shape [`glMultiTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L26999):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4iv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2785) · [LMX adapter: image.lm2:26935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26935) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e07fe2f0862f4ca3).

  **Further reading:** [DevDocs: glMultiTexCoord4iv](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord4iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4ivARB`](../../docs/core_catalog/bindings/image.lm2#L27008)

  **Call shape [`glMultiTexCoord4ivARB`](../../docs/core_catalog/bindings/image.lm2#L27008):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4ivARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2988) · [LMX adapter: image.lm2:26935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26935) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e124cc857bdca33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L21871)

  **Call shape [`glMultiTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L21871):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4s(input_target input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:2787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2787) · [LMX adapter: image.lm2:21852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21852) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0559c8c398a0074d).

  **Further reading:** [DevDocs: glMultiTexCoord4s](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord4s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4sARB`](../../docs/core_catalog/bindings/image.lm2#L21886)

  **Call shape [`glMultiTexCoord4sARB`](../../docs/core_catalog/bindings/image.lm2#L21886):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4sARB(input_target input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:2989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2989) · [LMX adapter: image.lm2:21852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21852) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7af7159e5e0d9f5e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L27155)

  **Call shape [`glMultiTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L27155):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4sv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2789) · [LMX adapter: image.lm2:27091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27091) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_96de3de7762e0fd0).

  **Further reading:** [DevDocs: glMultiTexCoord4sv](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord4sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4svARB`](../../docs/core_catalog/bindings/image.lm2#L27164)

  **Call shape [`glMultiTexCoord4svARB`](../../docs/core_catalog/bindings/image.lm2#L27164):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4svARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2990) · [LMX adapter: image.lm2:27091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27091) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0cf347bb627135eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L18521)

  **Call shape [`glMultiTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L18521):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4xOES(input_texture input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl_glext.h:5547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5547) · [LMX adapter: image.lm2:18508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18508) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f15f769f1e65cba8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L26490)

  **Call shape [`glMultiTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L26490):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord4xvOES(input_texture input_coords)
  ```

  Source: [SDL_opengl_glext.h:5596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5596) · [LMX adapter: image.lm2:26465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26465) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4dbcb8e99321d368).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L16250)

  **Call shape [`glMultiTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L16250):**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP1ui(input_texture input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1910) · [LMX adapter: image.lm2:16241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16241) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a916483e5c16a199).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L18345)

  **Call shape [`glMultiTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L18345):**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP1uiv(input_texture input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1911) · [LMX adapter: image.lm2:18336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18336) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28d02b13c977a735).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L16257)

  **Call shape [`glMultiTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L16257):**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP2ui(input_texture input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1912) · [LMX adapter: image.lm2:16241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16241) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d0abc7567817697).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L18352)

  **Call shape [`glMultiTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L18352):**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP2uiv(input_texture input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1913) · [LMX adapter: image.lm2:18336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18336) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2b8e02fc7d5d13b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L16264)

  **Call shape [`glMultiTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L16264):**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP3ui(input_texture input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1914) · [LMX adapter: image.lm2:16241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16241) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c5e5a65a0dad1c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L18359)

  **Call shape [`glMultiTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L18359):**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP3uiv(input_texture input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1915) · [LMX adapter: image.lm2:18336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18336) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d512c4dbc0c7454e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L16271)

  **Call shape [`glMultiTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L16271):**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP4ui(input_texture input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1916) · [LMX adapter: image.lm2:16241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16241) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd37e86fa980d25a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L18366)

  **Call shape [`glMultiTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L18366):**

  ```lm2
  image\gpu\sdl\glMultiTexCoordP4uiv(input_texture input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1917) · [LMX adapter: image.lm2:18336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18336) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f0ceee008d86885).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L19863)

  **Call shape [`glMultiTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L19863):**

  ```lm2
  image\gpu\sdl\glMultiTexCoordPointerEXT(input_texunit input_size input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:7393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7393) · [LMX adapter: image.lm2:19850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19850) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_359bf4a8685ac682).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPassTexCoordATI`](../../docs/core_catalog/bindings/image.lm2#L42338)

  **Call shape [`glPassTexCoordATI`](../../docs/core_catalog/bindings/image.lm2#L42338):**

  ```lm2
  image\gpu\sdl\glPassTexCoordATI(input_dst input_coord input_swizzle)
  ```

  Source: [SDL_opengl_glext.h:6509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6509) · [LMX adapter: image.lm2:42329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42329) · [gl.xml:19997](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19997)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92c846bb0f05352e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L36970)

  **Call shape [`glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L36970):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fSUN(input_rc input_s input_t input_r input_g input_b input_a input_nx input_ny input_nz input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13193) · [LMX adapter: image.lm2:36941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36941) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_efa166866a358435).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L48002)

  **Call shape [`glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L48002):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fvSUN(input_rc input_tc input_c input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:13194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13194) · [LMX adapter: image.lm2:47989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47989) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ae2ba9fd72685f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L37026)

  **Call shape [`glReplacementCodeuiTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L37026):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiTexCoord2fNormal3fVertex3fSUN(input_rc input_s input_t input_nx input_ny input_nz input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13191) · [LMX adapter: image.lm2:37005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37005) · [gl.xml:22720](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22720)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5625ae68c9bee8eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L48033)

  **Call shape [`glReplacementCodeuiTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L48033):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiTexCoord2fNormal3fVertex3fvSUN(input_rc input_tc input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:13192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13192) · [LMX adapter: image.lm2:48022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48022) · [gl.xml:22732](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22732)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4449bb7e5e6a6c84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L36893)

  **Call shape [`glReplacementCodeuiTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L36893):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiTexCoord2fVertex3fSUN(input_rc input_s input_t input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13189) · [LMX adapter: image.lm2:36878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36878) · [gl.xml:22739](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22739)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_369fbd051cf0d51a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReplacementCodeuiTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47984)

  **Call shape [`glReplacementCodeuiTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47984):**

  ```lm2
  image\gpu\sdl\glReplacementCodeuiTexCoord2fVertex3fvSUN(input_rc input_tc input_v)
  ```

  Source: [SDL_opengl_glext.h:13190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13190) · [LMX adapter: image.lm2:47975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47975) · [gl.xml:22748](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22748)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7529e9849cbe5213).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord1bOES`](../../docs/core_catalog/bindings/image.lm2#L3906)

  **Call shape [`glTexCoord1bOES`](../../docs/core_catalog/bindings/image.lm2#L3906):**

  ```lm2
  image\gpu\sdl\glTexCoord1bOES(input_s)
  ```

  Source: [SDL_opengl_glext.h:5386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5386) · [LMX adapter: image.lm2:3901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3901)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_caae2c2c7f3c807b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord1bvOES`](../../docs/core_catalog/bindings/image.lm2#L48971)

  **Call shape [`glTexCoord1bvOES`](../../docs/core_catalog/bindings/image.lm2#L48971):**

  ```lm2
  image\gpu\sdl\glTexCoord1bvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5387) · [LMX adapter: image.lm2:48966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48966)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78aa5807c236c3b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord1d`](../../docs/core_catalog/bindings/image.lm2#L4309)

  **Call shape [`glTexCoord1d`](../../docs/core_catalog/bindings/image.lm2#L4309):**

  ```lm2
  image\gpu\sdl\glTexCoord1d(input_s)
  ```

  <a id="worked-capi_c9dd30f84f3802fc"></a>
  **LMX example · `glTexCoord1d`**

  Count calls to `glTexCoord1d` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glTexCoord1d(s)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1075) · [LMX adapter: image.lm2:4303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4303) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9dd30f84f3802fc).

  **Further reading:** [DevDocs: glTexCoord1d](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord1d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L49264)

  **Call shape [`glTexCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L49264):**

  ```lm2
  image\gpu\sdl\glTexCoord1dv(input_v)
  ```

  Source: [SDL_opengl.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1095) · [LMX adapter: image.lm2:49222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49222) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5977602c174cfa7).

  **Further reading:** [DevDocs: glTexCoord1dv](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord1dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord1f`](../../docs/core_catalog/bindings/image.lm2#L6450)

  **Call shape [`glTexCoord1f`](../../docs/core_catalog/bindings/image.lm2#L6450):**

  ```lm2
  image\gpu\sdl\glTexCoord1f(input_s)
  ```

  Source: [SDL_opengl.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1076) · [LMX adapter: image.lm2:6444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6444) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3bc97d5a6f52dbc).

  **Further reading:** [DevDocs: glTexCoord1f](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord1f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L49731)

  **Call shape [`glTexCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L49731):**

  ```lm2
  image\gpu\sdl\glTexCoord1fv(input_v)
  ```

  Source: [SDL_opengl.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1096) · [LMX adapter: image.lm2:49689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49689) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11f94a5c9a678f9f).

  **Further reading:** [DevDocs: glTexCoord1fv](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord1fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord1hNV`](../../docs/core_catalog/bindings/image.lm2#L6909)

  **Call shape [`glTexCoord1hNV`](../../docs/core_catalog/bindings/image.lm2#L6909):**

  ```lm2
  image\gpu\sdl\glTexCoord1hNV(input_s)
  ```

  Source: [SDL_opengl_glext.h:10597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10597) · [LMX adapter: image.lm2:6904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6904)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1ccd3dc5f5b3af0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord1hvNV`](../../docs/core_catalog/bindings/image.lm2#L49815)

  **Call shape [`glTexCoord1hvNV`](../../docs/core_catalog/bindings/image.lm2#L49815):**

  ```lm2
  image\gpu\sdl\glTexCoord1hvNV(input_v)
  ```

  Source: [SDL_opengl_glext.h:10598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10598) · [LMX adapter: image.lm2:49790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49790)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d748c1e9c528e70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord1i`](../../docs/core_catalog/bindings/image.lm2#L7380)

  **Call shape [`glTexCoord1i`](../../docs/core_catalog/bindings/image.lm2#L7380):**

  ```lm2
  image\gpu\sdl\glTexCoord1i(input_s)
  ```

  Source: [SDL_opengl.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1077) · [LMX adapter: image.lm2:7369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7369) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78277937fbac35af).

  **Further reading:** [DevDocs: glTexCoord1i](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord1i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord1iv`](../../docs/core_catalog/bindings/image.lm2#L49987)

  **Call shape [`glTexCoord1iv`](../../docs/core_catalog/bindings/image.lm2#L49987):**

  ```lm2
  image\gpu\sdl\glTexCoord1iv(input_v)
  ```

  Source: [SDL_opengl.h:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1097) · [LMX adapter: image.lm2:49945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49945) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe8b46897b59cc8a).

  **Further reading:** [DevDocs: glTexCoord1iv](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord1iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord1s`](../../docs/core_catalog/bindings/image.lm2#L7744)

  **Call shape [`glTexCoord1s`](../../docs/core_catalog/bindings/image.lm2#L7744):**

  ```lm2
  image\gpu\sdl\glTexCoord1s(input_s)
  ```

  Source: [SDL_opengl.h:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1078) · [LMX adapter: image.lm2:7738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7738) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11378276e088a36e).

  **Further reading:** [DevDocs: glTexCoord1s](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord1s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord1sv`](../../docs/core_catalog/bindings/image.lm2#L50156)

  **Call shape [`glTexCoord1sv`](../../docs/core_catalog/bindings/image.lm2#L50156):**

  ```lm2
  image\gpu\sdl\glTexCoord1sv(input_v)
  ```

  Source: [SDL_opengl.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1098) · [LMX adapter: image.lm2:50114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50114) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed32032b28c43260).

  **Further reading:** [DevDocs: glTexCoord1sv](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord1sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L5731)

  **Call shape [`glTexCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L5731):**

  ```lm2
  image\gpu\sdl\glTexCoord1xOES(input_s)
  ```

  Source: [SDL_opengl_glext.h:5612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5612) · [LMX adapter: image.lm2:5726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5726)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8911dcb3e74780c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L49367)

  **Call shape [`glTexCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L49367):**

  ```lm2
  image\gpu\sdl\glTexCoord1xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5613) · [LMX adapter: image.lm2:49328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49328)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a00c0e9746176263).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2bOES`](../../docs/core_catalog/bindings/image.lm2#L3917)

  **Call shape [`glTexCoord2bOES`](../../docs/core_catalog/bindings/image.lm2#L3917):**

  ```lm2
  image\gpu\sdl\glTexCoord2bOES(input_s input_t)
  ```

  Source: [SDL_opengl_glext.h:5388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5388) · [LMX adapter: image.lm2:3910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3910)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3201cbda89d22ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2bvOES`](../../docs/core_catalog/bindings/image.lm2#L48976)

  **Call shape [`glTexCoord2bvOES`](../../docs/core_catalog/bindings/image.lm2#L48976):**

  ```lm2
  image\gpu\sdl\glTexCoord2bvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5389) · [LMX adapter: image.lm2:48966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48966)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a54490fbfe0d69a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2d`](../../docs/core_catalog/bindings/image.lm2#L4322)

  **Call shape [`glTexCoord2d`](../../docs/core_catalog/bindings/image.lm2#L4322):**

  ```lm2
  image\gpu\sdl\glTexCoord2d(input_s input_t)
  ```

  Source: [SDL_opengl.h:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1080) · [LMX adapter: image.lm2:4313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4313) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_025fea4a3a712c17).

  **Further reading:** [DevDocs: glTexCoord2d](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord2d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L49270)

  **Call shape [`glTexCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L49270):**

  ```lm2
  image\gpu\sdl\glTexCoord2dv(input_v)
  ```

  Source: [SDL_opengl.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1100) · [LMX adapter: image.lm2:49222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49222) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_94519a0e8989178e).

  **Further reading:** [DevDocs: glTexCoord2dv](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord2dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L6472)

  **Call shape [`glTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L6472):**

  ```lm2
  image\gpu\sdl\glTexCoord2f(input_s input_t)
  ```

  Source: [SDL_opengl.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1081) · [LMX adapter: image.lm2:6463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6463) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_da391eb081125e0f).

  **Further reading:** [DevDocs: glTexCoord2f](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord2f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2fColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6534)

  **Call shape [`glTexCoord2fColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6534):**

  ```lm2
  image\gpu\sdl\glTexCoord2fColor3fVertex3fSUN(input_s input_t input_r input_g input_b input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13171) · [LMX adapter: image.lm2:6515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6515) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab3f8ae00e46c58b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2fColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L49563)

  **Call shape [`glTexCoord2fColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L49563):**

  ```lm2
  image\gpu\sdl\glTexCoord2fColor3fVertex3fvSUN(input_tc input_c input_v)
  ```

  Source: [SDL_opengl_glext.h:13172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13172) · [LMX adapter: image.lm2:49554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49554) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c701efaf888227bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6440)

  **Call shape [`glTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6440):**

  ```lm2
  image\gpu\sdl\glTexCoord2fColor4fNormal3fVertex3fSUN(input_s input_t input_r input_g input_b input_a input_nx input_ny input_nz input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13175) · [LMX adapter: image.lm2:6413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6413) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2243baa02ca6c144).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L49542)

  **Call shape [`glTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L49542):**

  ```lm2
  image\gpu\sdl\glTexCoord2fColor4fNormal3fVertex3fvSUN(input_tc input_c input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:13176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13176) · [LMX adapter: image.lm2:49531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49531) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b96a20db71c9c5b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2fColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L27442)

  **Call shape [`glTexCoord2fColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L27442):**

  ```lm2
  image\gpu\sdl\glTexCoord2fColor4ubVertex3fSUN(input_s input_t input_r input_g input_b input_a input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13169) · [LMX adapter: image.lm2:27421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27421) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5281a5909fac2c37).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2fColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47895)

  **Call shape [`glTexCoord2fColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47895):**

  ```lm2
  image\gpu\sdl\glTexCoord2fColor4ubVertex3fvSUN(input_tc input_c input_v)
  ```

  Source: [SDL_opengl_glext.h:13170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13170) · [LMX adapter: image.lm2:47886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47886) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9852c0f6ea50c34e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6372)

  **Call shape [`glTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6372):**

  ```lm2
  image\gpu\sdl\glTexCoord2fNormal3fVertex3fSUN(input_s input_t input_nx input_ny input_nz input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13173) · [LMX adapter: image.lm2:6353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6353)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6dceb86a38dd6bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L49576)

  **Call shape [`glTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L49576):**

  ```lm2
  image\gpu\sdl\glTexCoord2fNormal3fVertex3fvSUN(input_tc input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:13174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13174) · [LMX adapter: image.lm2:49567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49567) · [gl.xml:24089](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24089)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33cf9b553ae41312).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6570)

  **Call shape [`glTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L6570):**

  ```lm2
  image\gpu\sdl\glTexCoord2fVertex3fSUN(input_s input_t input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13165) · [LMX adapter: image.lm2:6557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6557)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_227c8d6df9ea3b6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L49587)

  **Call shape [`glTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L49587):**

  ```lm2
  image\gpu\sdl\glTexCoord2fVertex3fvSUN(input_tc input_v)
  ```

  Source: [SDL_opengl_glext.h:13166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13166) · [LMX adapter: image.lm2:49580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49580) · [gl.xml:24103](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24103)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed94fe13f1f9fae3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L49737)

  **Call shape [`glTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L49737):**

  ```lm2
  image\gpu\sdl\glTexCoord2fv(input_v)
  ```

  Source: [SDL_opengl.h:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1101) · [LMX adapter: image.lm2:49689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49689) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca345d9e74690176).

  **Further reading:** [DevDocs: glTexCoord2fv](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord2fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L6920)

  **Call shape [`glTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L6920):**

  ```lm2
  image\gpu\sdl\glTexCoord2hNV(input_s input_t)
  ```

  Source: [SDL_opengl_glext.h:10599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10599) · [LMX adapter: image.lm2:6913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6913)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23bcacc6d5897d19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L49820)

  **Call shape [`glTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L49820):**

  ```lm2
  image\gpu\sdl\glTexCoord2hvNV(input_v)
  ```

  Source: [SDL_opengl_glext.h:10600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10600) · [LMX adapter: image.lm2:49790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49790)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_89831dd9caceddba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L7393)

  **Call shape [`glTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L7393):**

  ```lm2
  image\gpu\sdl\glTexCoord2i(input_s input_t)
  ```

  Source: [SDL_opengl.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1082) · [LMX adapter: image.lm2:7384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7384) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_22cc9ece256010d5).

  **Further reading:** [DevDocs: glTexCoord2i](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord2i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L49993)

  **Call shape [`glTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L49993):**

  ```lm2
  image\gpu\sdl\glTexCoord2iv(input_v)
  ```

  Source: [SDL_opengl.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1102) · [LMX adapter: image.lm2:49945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49945) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb024cf6a9f42673).

  **Further reading:** [DevDocs: glTexCoord2iv](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord2iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L7757)

  **Call shape [`glTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L7757):**

  ```lm2
  image\gpu\sdl\glTexCoord2s(input_s input_t)
  ```

  Source: [SDL_opengl.h:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1083) · [LMX adapter: image.lm2:7748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7748) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_883605b6d77afd86).

  **Further reading:** [DevDocs: glTexCoord2s](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord2s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L50162)

  **Call shape [`glTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L50162):**

  ```lm2
  image\gpu\sdl\glTexCoord2sv(input_v)
  ```

  Source: [SDL_opengl.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1103) · [LMX adapter: image.lm2:50114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50114) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d89eb2b067d0875f).

  **Further reading:** [DevDocs: glTexCoord2sv](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord2sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L5751)

  **Call shape [`glTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L5751):**

  ```lm2
  image\gpu\sdl\glTexCoord2xOES(input_s input_t)
  ```

  Source: [SDL_opengl_glext.h:5614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5614) · [LMX adapter: image.lm2:5744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5744)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_101bf85dbffc0255).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L49372)

  **Call shape [`glTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L49372):**

  ```lm2
  image\gpu\sdl\glTexCoord2xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5615) · [LMX adapter: image.lm2:49328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49328)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ec4cb99488c41401).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L3930)

  **Call shape [`glTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L3930):**

  ```lm2
  image\gpu\sdl\glTexCoord3bOES(input_s input_t input_r)
  ```

  Source: [SDL_opengl_glext.h:5390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5390) · [LMX adapter: image.lm2:3921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3921)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_354466c2d4283774).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L48981)

  **Call shape [`glTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L48981):**

  ```lm2
  image\gpu\sdl\glTexCoord3bvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5391) · [LMX adapter: image.lm2:48966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48966)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee9fd2638ec075e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L4338)

  **Call shape [`glTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L4338):**

  ```lm2
  image\gpu\sdl\glTexCoord3d(input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1085) · [LMX adapter: image.lm2:4326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4326) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c5ed0081a214e4e).

  **Further reading:** [DevDocs: glTexCoord3d](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord3d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L49276)

  **Call shape [`glTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L49276):**

  ```lm2
  image\gpu\sdl\glTexCoord3dv(input_v)
  ```

  Source: [SDL_opengl.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1105) · [LMX adapter: image.lm2:49222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49222) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32f553076ab66b95).

  **Further reading:** [DevDocs: glTexCoord3dv](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord3dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L6511)

  **Call shape [`glTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L6511):**

  ```lm2
  image\gpu\sdl\glTexCoord3f(input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1086) · [LMX adapter: image.lm2:6499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6499) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3ae6fb3221cb07f).

  **Further reading:** [DevDocs: glTexCoord3f](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord3f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L49743)

  **Call shape [`glTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L49743):**

  ```lm2
  image\gpu\sdl\glTexCoord3fv(input_v)
  ```

  Source: [SDL_opengl.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1106) · [LMX adapter: image.lm2:49689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49689) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6848dd4985aeeaa).

  **Further reading:** [DevDocs: glTexCoord3fv](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord3fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L6933)

  **Call shape [`glTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L6933):**

  ```lm2
  image\gpu\sdl\glTexCoord3hNV(input_s input_t input_r)
  ```

  Source: [SDL_opengl_glext.h:10601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10601) · [LMX adapter: image.lm2:6924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6924)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_29b1d945d285e5dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L49825)

  **Call shape [`glTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L49825):**

  ```lm2
  image\gpu\sdl\glTexCoord3hvNV(input_v)
  ```

  Source: [SDL_opengl_glext.h:10602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10602) · [LMX adapter: image.lm2:49790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49790)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7ac431143aa1f0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L7409)

  **Call shape [`glTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L7409):**

  ```lm2
  image\gpu\sdl\glTexCoord3i(input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1087) · [LMX adapter: image.lm2:7397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7397) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c4efa9f694dff25).

  **Further reading:** [DevDocs: glTexCoord3i](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord3i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L49999)

  **Call shape [`glTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L49999):**

  ```lm2
  image\gpu\sdl\glTexCoord3iv(input_v)
  ```

  Source: [SDL_opengl.h:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1107) · [LMX adapter: image.lm2:49945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49945) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f16a4d7a8be60638).

  **Further reading:** [DevDocs: glTexCoord3iv](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord3iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L7773)

  **Call shape [`glTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L7773):**

  ```lm2
  image\gpu\sdl\glTexCoord3s(input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1088) · [LMX adapter: image.lm2:7761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7761) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19348523590a1645).

  **Further reading:** [DevDocs: glTexCoord3s](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord3s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L50168)

  **Call shape [`glTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L50168):**

  ```lm2
  image\gpu\sdl\glTexCoord3sv(input_v)
  ```

  Source: [SDL_opengl.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1108) · [LMX adapter: image.lm2:50114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50114) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_081abacb34de6814).

  **Further reading:** [DevDocs: glTexCoord3sv](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord3sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L5764)

  **Call shape [`glTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L5764):**

  ```lm2
  image\gpu\sdl\glTexCoord3xOES(input_s input_t input_r)
  ```

  Source: [SDL_opengl_glext.h:5616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5616) · [LMX adapter: image.lm2:5755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5755)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad72431690868880).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L49377)

  **Call shape [`glTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L49377):**

  ```lm2
  image\gpu\sdl\glTexCoord3xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5617) · [LMX adapter: image.lm2:49328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49328)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_182254344440b7b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L3945)

  **Call shape [`glTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L3945):**

  ```lm2
  image\gpu\sdl\glTexCoord4bOES(input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl_glext.h:5392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5392) · [LMX adapter: image.lm2:3934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3934)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f0f1febe07c8d575).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L48986)

  **Call shape [`glTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L48986):**

  ```lm2
  image\gpu\sdl\glTexCoord4bvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5393) · [LMX adapter: image.lm2:48966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48966)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cdedb01c3279fcae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L4357)

  **Call shape [`glTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L4357):**

  ```lm2
  image\gpu\sdl\glTexCoord4d(input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1090) · [LMX adapter: image.lm2:4342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4342) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_788e4d9d71d5650d).

  **Further reading:** [DevDocs: glTexCoord4d](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord4d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L49282)

  **Call shape [`glTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L49282):**

  ```lm2
  image\gpu\sdl\glTexCoord4dv(input_v)
  ```

  Source: [SDL_opengl.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1110) · [LMX adapter: image.lm2:49222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49222) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7bfb6411866442f9).

  **Further reading:** [DevDocs: glTexCoord4dv](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord4dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L6553)

  **Call shape [`glTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L6553):**

  ```lm2
  image\gpu\sdl\glTexCoord4f(input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1091) · [LMX adapter: image.lm2:6538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6538) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f5df7e811300eda7).

  **Further reading:** [DevDocs: glTexCoord4f](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord4f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord4fColor4fNormal3fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L6409)

  **Call shape [`glTexCoord4fColor4fNormal3fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L6409):**

  ```lm2
  image\gpu\sdl\glTexCoord4fColor4fNormal3fVertex4fSUN(input_s input_t input_p input_q input_r input_g input_b input_a input_nx input_ny input_nz input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:13177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13177) · [LMX adapter: image.lm2:6376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6376) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7938fe1e00f1913f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord4fColor4fNormal3fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L49550)

  **Call shape [`glTexCoord4fColor4fNormal3fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L49550):**

  ```lm2
  image\gpu\sdl\glTexCoord4fColor4fNormal3fVertex4fvSUN(input_tc input_c input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:13178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13178) · [LMX adapter: image.lm2:49531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49531) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c84b349ac7bcf92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord4fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L6495)

  **Call shape [`glTexCoord4fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L6495):**

  ```lm2
  image\gpu\sdl\glTexCoord4fVertex4fSUN(input_s input_t input_p input_q input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:13167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13167) · [LMX adapter: image.lm2:6476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6476) · [gl.xml:24292](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24292)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_066e07a6379561ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord4fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L49593)

  **Call shape [`glTexCoord4fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L49593):**

  ```lm2
  image\gpu\sdl\glTexCoord4fVertex4fvSUN(input_tc input_v)
  ```

  Source: [SDL_opengl_glext.h:13168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13168) · [LMX adapter: image.lm2:49580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49580) · [gl.xml:24303](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24303)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1172e46b79b62729).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L49749)

  **Call shape [`glTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L49749):**

  ```lm2
  image\gpu\sdl\glTexCoord4fv(input_v)
  ```

  Source: [SDL_opengl.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1111) · [LMX adapter: image.lm2:49689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49689) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f293756f84c058c).

  **Further reading:** [DevDocs: glTexCoord4fv](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord4fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L6948)

  **Call shape [`glTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L6948):**

  ```lm2
  image\gpu\sdl\glTexCoord4hNV(input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl_glext.h:10603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10603) · [LMX adapter: image.lm2:6937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6937)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71491e66aa5d0a58).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L49830)

  **Call shape [`glTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L49830):**

  ```lm2
  image\gpu\sdl\glTexCoord4hvNV(input_v)
  ```

  Source: [SDL_opengl_glext.h:10604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10604) · [LMX adapter: image.lm2:49790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49790)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_764e3cb1bd87677f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L7428)

  **Call shape [`glTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L7428):**

  ```lm2
  image\gpu\sdl\glTexCoord4i(input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1092) · [LMX adapter: image.lm2:7413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7413) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b781ada12008e91).

  **Further reading:** [DevDocs: glTexCoord4i](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord4i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L50005)

  **Call shape [`glTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L50005):**

  ```lm2
  image\gpu\sdl\glTexCoord4iv(input_v)
  ```

  Source: [SDL_opengl.h:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1112) · [LMX adapter: image.lm2:49945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49945) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32effadda6f6bf87).

  **Further reading:** [DevDocs: glTexCoord4iv](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord4iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L7792)

  **Call shape [`glTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L7792):**

  ```lm2
  image\gpu\sdl\glTexCoord4s(input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1093) · [LMX adapter: image.lm2:7777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7777) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e73931b6d5cbb44).

  **Further reading:** [DevDocs: glTexCoord4s](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord4s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L50174)

  **Call shape [`glTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L50174):**

  ```lm2
  image\gpu\sdl\glTexCoord4sv(input_v)
  ```

  Source: [SDL_opengl.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1113) · [LMX adapter: image.lm2:50114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50114) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9dc7c1392f79f69f).

  **Further reading:** [DevDocs: glTexCoord4sv](https://devdocs.io/opengl~2.1/gltexcoord.xml#glTexCoord4sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L5779)

  **Call shape [`glTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L5779):**

  ```lm2
  image\gpu\sdl\glTexCoord4xOES(input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl_glext.h:5618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5618) · [LMX adapter: image.lm2:5768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5768)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3046765843728de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L49382)

  **Call shape [`glTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L49382):**

  ```lm2
  image\gpu\sdl\glTexCoord4xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5619) · [LMX adapter: image.lm2:49328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49328)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b42defe9d3af586).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoordFormatNV`](../../docs/core_catalog/bindings/image.lm2#L27792)

  **Call shape [`glTexCoordFormatNV`](../../docs/core_catalog/bindings/image.lm2#L27792):**

  ```lm2
  image\gpu\sdl\glTexCoordFormatNV(input_size input_type input_stride)
  ```

  Source: [SDL_opengl_glext.h:11922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11922) · [LMX adapter: image.lm2:27769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27769) · [gl.xml:24363](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24363)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f8fddf68fb03fd0e).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L23830)

  **Call shape [`glTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L23830):**

  ```lm2
  image\gpu\sdl\glTexCoordP1ui(input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1902) · [LMX adapter: image.lm2:23817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23817) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c1e059ecefc75dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L27295)

  **Call shape [`glTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L27295):**

  ```lm2
  image\gpu\sdl\glTexCoordP1uiv(input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1903) · [LMX adapter: image.lm2:27282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27282) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a5e45a445b615665).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L23836)

  **Call shape [`glTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L23836):**

  ```lm2
  image\gpu\sdl\glTexCoordP2ui(input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1904) · [LMX adapter: image.lm2:23817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23817) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca097969e67209c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L27301)

  **Call shape [`glTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L27301):**

  ```lm2
  image\gpu\sdl\glTexCoordP2uiv(input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1905) · [LMX adapter: image.lm2:27282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27282) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71d90f370dc98990).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L23842)

  **Call shape [`glTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L23842):**

  ```lm2
  image\gpu\sdl\glTexCoordP3ui(input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1906) · [LMX adapter: image.lm2:23817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23817) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_557c28dfc1242d80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L27307)

  **Call shape [`glTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L27307):**

  ```lm2
  image\gpu\sdl\glTexCoordP3uiv(input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1907) · [LMX adapter: image.lm2:27282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27282) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c1d4ba0ef69ece7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L23848)

  **Call shape [`glTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L23848):**

  ```lm2
  image\gpu\sdl\glTexCoordP4ui(input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1908) · [LMX adapter: image.lm2:23817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23817) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_52d875dafe8dd0d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L27313)

  **Call shape [`glTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L27313):**

  ```lm2
  image\gpu\sdl\glTexCoordP4uiv(input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1909) · [LMX adapter: image.lm2:27282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27282) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_462a6dd39a7e732c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L27923)

  **Call shape [`glTexCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L27923):**

  ```lm2
  image\gpu\sdl\glTexCoordPointer(input_size input_type input_stride input_ptr)
  ```

  Source: [SDL_opengl.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1175) · [LMX adapter: image.lm2:27896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27896) · [glTexCoordPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoordPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54f3ac2561559cf1).

  **Further reading:** [DevDocs: glTexCoordPointer](https://devdocs.io/opengl~2.1/gltexcoordpointer.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L27826)

  **Call shape [`glTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L27826):**

  ```lm2
  image\gpu\sdl\glTexCoordPointerEXT(input_size input_type input_stride input_count input_pointer)
  ```

  Source: [SDL_opengl_glext.h:9083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9083) · [LMX adapter: image.lm2:27804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27804) · [gl.xml:24416](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24416)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_294568361e48371b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L27755)

  **Call shape [`glTexCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L27755):**

  ```lm2
  image\gpu\sdl\glTexCoordPointerListIBM(input_size input_type input_stride input_pointer input_ptrstride)
  ```

  Source: [SDL_opengl_glext.h:9526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9526) · [LMX adapter: image.lm2:27724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27724) · [gl.xml:24424](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24424)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2047797bb87904d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexCoordPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L27956)

  **Call shape [`glTexCoordPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L27956):**

  ```lm2
  image\gpu\sdl\glTexCoordPointervINTEL(input_size input_type input_pointer)
  ```

  Source: [SDL_opengl_glext.h:9609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9609) · [LMX adapter: image.lm2:27940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27940) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9927166e6c172651).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-settings"></a>
### Color, sampling and environment settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `textures`, `texunit`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `pname`, `param`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `alpha`, `red`, `green`, `blue` | Texture color-modulation factors. |
| `mode`, `face` | Blend/scale mode or selected face/texture-environment mode. |
| `n`, `priorities`, `points` | Texture count and priorities, color/control-point table or texture debug name. |

- [`image\gpu\glMultiTexEnvfEXT`](../../docs/core_catalog/bindings/image.lm2#L13568)

  **Call shape [`glMultiTexEnvfEXT`](../../docs/core_catalog/bindings/image.lm2#L13568):**

  ```lm2
  image\gpu\sdl\glMultiTexEnvfEXT(input_texunit input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7394) · [LMX adapter: image.lm2:13557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13557) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_693cbc107edb33c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/image.lm2#L14397)

  **Call shape [`glMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/image.lm2#L14397):**

  ```lm2
  image\gpu\sdl\glMultiTexEnvfvEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7395) · [LMX adapter: image.lm2:14386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14386) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f581126dfe74ae3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexEnviEXT`](../../docs/core_catalog/bindings/image.lm2#L13607)

  **Call shape [`glMultiTexEnviEXT`](../../docs/core_catalog/bindings/image.lm2#L13607):**

  ```lm2
  image\gpu\sdl\glMultiTexEnviEXT(input_texunit input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7396) · [LMX adapter: image.lm2:13596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13596) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f871c26c99ae455).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexEnvivEXT`](../../docs/core_catalog/bindings/image.lm2#L14436)

  **Call shape [`glMultiTexEnvivEXT`](../../docs/core_catalog/bindings/image.lm2#L14436):**

  ```lm2
  image\gpu\sdl\glMultiTexEnvivEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7397) · [LMX adapter: image.lm2:14425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14425) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6225074f9acdcb18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPrioritizeTextures`](../../docs/core_catalog/bindings/image.lm2#L31073)

  **Call shape [`glPrioritizeTextures`](../../docs/core_catalog/bindings/image.lm2#L31073):**

  ```lm2
  image\gpu\sdl\glPrioritizeTextures(input_n input_textures input_priorities)
  ```

  Source: [SDL_opengl.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1352) · [LMX adapter: image.lm2:31063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31063) · [glPrioritizeTextures.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPrioritizeTextures.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_419a705cf2fa5b2c).

  **Further reading:** [DevDocs: glPrioritizeTextures](https://devdocs.io/opengl~2.1/glprioritizetextures.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPrioritizeTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L31059)

  **Call shape [`glPrioritizeTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L31059):**

  ```lm2
  image\gpu\sdl\glPrioritizeTexturesEXT(input_n input_textures input_priorities)
  ```

  Source: [SDL_opengl_glext.h:8865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8865) · [LMX adapter: image.lm2:31049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31049) · [glPrioritizeTextures.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPrioritizeTextures.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3737182e00aa17b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPrioritizeTexturesxOES`](../../docs/core_catalog/bindings/image.lm2#L31087)

  **Call shape [`glPrioritizeTexturesxOES`](../../docs/core_catalog/bindings/image.lm2#L31087):**

  ```lm2
  image\gpu\sdl\glPrioritizeTexturesxOES(input_n input_textures input_priorities)
  ```

  Source: [SDL_opengl_glext.h:5603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5603) · [LMX adapter: image.lm2:31078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31078) · [gl.xml:20654](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20654)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_defd266a66d437c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L23169)

  **Call shape [`glSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L23169):**

  ```lm2
  image\gpu\sdl\glSharpenTexFuncSGIS(input_target input_n input_points)
  ```

  Source: [SDL_opengl_glext.h:12481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12481) · [LMX adapter: image.lm2:23153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23153) · [gl.xml:23523](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23523)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3faef8b2329dec4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexEnvf`](../../docs/core_catalog/bindings/image.lm2#L14654)

  **Call shape [`glTexEnvf`](../../docs/core_catalog/bindings/image.lm2#L14654):**

  ```lm2
  image\gpu\sdl\glTexEnvf(input_target input_pname input_param)
  ```

  Source: [SDL_opengl.h:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1298) · [LMX adapter: image.lm2:14640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14640) · [glTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexEnv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_63a85b311b951b11).

  **Further reading:** [DevDocs: glTexEnvf](https://devdocs.io/opengl~2.1/gltexenv.xml#glTexEnvf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexEnvfv`](../../docs/core_catalog/bindings/image.lm2#L18030)

  **Call shape [`glTexEnvfv`](../../docs/core_catalog/bindings/image.lm2#L18030):**

  ```lm2
  image\gpu\sdl\glTexEnvfv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1301) · [LMX adapter: image.lm2:17997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17997) · [glTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexEnv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f1fd513832531a59).

  **Further reading:** [DevDocs: glTexEnvfv](https://devdocs.io/opengl~2.1/gltexenv.xml#glTexEnvfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexEnvi`](../../docs/core_catalog/bindings/image.lm2#L14839)

  **Call shape [`glTexEnvi`](../../docs/core_catalog/bindings/image.lm2#L14839):**

  ```lm2
  image\gpu\sdl\glTexEnvi(input_target input_pname input_param)
  ```

  Source: [SDL_opengl.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1299) · [LMX adapter: image.lm2:14825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14825) · [glTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexEnv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d9b21bad33feb61).

  **Further reading:** [DevDocs: glTexEnvi](https://devdocs.io/opengl~2.1/gltexenv.xml#glTexEnvi) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexEnviv`](../../docs/core_catalog/bindings/image.lm2#L18238)

  **Call shape [`glTexEnviv`](../../docs/core_catalog/bindings/image.lm2#L18238):**

  ```lm2
  image\gpu\sdl\glTexEnviv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1302) · [LMX adapter: image.lm2:18205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18205) · [glTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexEnv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9dfbb02deaddcbe8).

  **Further reading:** [DevDocs: glTexEnviv](https://devdocs.io/opengl~2.1/gltexenv.xml#glTexEnviv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexEnvxOES`](../../docs/core_catalog/bindings/image.lm2#L14535)

  **Call shape [`glTexEnvxOES`](../../docs/core_catalog/bindings/image.lm2#L14535):**

  ```lm2
  image\gpu\sdl\glTexEnvxOES(input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5555) · [LMX adapter: image.lm2:14519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14519) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f4c10751d1472199).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexEnvxvOES`](../../docs/core_catalog/bindings/image.lm2#L17847)

  **Call shape [`glTexEnvxvOES`](../../docs/core_catalog/bindings/image.lm2#L17847):**

  ```lm2
  image\gpu\sdl\glTexEnvxvOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5556) · [LMX adapter: image.lm2:17831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17831) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4fd8b432dd08312e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureColorMaskSGIS`](../../docs/core_catalog/bindings/image.lm2#L3771)

  **Call shape [`glTextureColorMaskSGIS`](../../docs/core_catalog/bindings/image.lm2#L3771):**

  ```lm2
  image\gpu\sdl\glTextureColorMaskSGIS(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl_glext.h:12516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12516) · [LMX adapter: image.lm2:3760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3760)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9afd767ce62d8e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureLightEXT`](../../docs/core_catalog/bindings/image.lm2#L5093)

  **Call shape [`glTextureLightEXT`](../../docs/core_catalog/bindings/image.lm2#L5093):**

  ```lm2
  image\gpu\sdl\glTextureLightEXT(input_pname)
  ```

  <a id="worked-capi_12b1b289fce08536"></a>
  **LMX example · `glTextureLightEXT`**

  Count calls to `glTextureLightEXT` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glTextureLightEXT(pname)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:8036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8036) · [LMX adapter: image.lm2:5088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5088)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_12b1b289fce08536).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L4687)

  **Call shape [`glTextureMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L4687):**

  ```lm2
  image\gpu\sdl\glTextureMaterialEXT(input_face input_mode)
  ```

  Source: [SDL_opengl_glext.h:8037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8037) · [LMX adapter: image.lm2:4668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4668) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d94da8ff031de45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureNormalEXT`](../../docs/core_catalog/bindings/image.lm2#L4928)

  **Call shape [`glTextureNormalEXT`](../../docs/core_catalog/bindings/image.lm2#L4928):**

  ```lm2
  image\gpu\sdl\glTextureNormalEXT(input_mode)
  ```

  Source: [SDL_opengl_glext.h:8875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8875) · [LMX adapter: image.lm2:4872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4872) · [gl.xml:25292](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25292)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e6783ae0d122eb03).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-view"></a>
### Views and memory placement

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `internalformat` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `buffer`, `memory`, `offset`, `size` | Buffer/memory object, byte offset/range length; pointer is an external-memory address. |
| `level`, `layer`, `xoffset`, `yoffset`, `zoffset`, `width`, `height`, `depth`, `commit` | Sparse-texture region and whether its pages are committed or released. |

- [`image\gpu\glTexAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L24624)

  **Call shape [`glTexAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L24624):**

  ```lm2
  image\gpu\sdl\glTexAttachMemoryNV(input_target input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:10673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10673) · [LMX adapter: image.lm2:24608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24608) · [gl.xml:23859](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23859)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e00e40b61d67390).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexBuffer`](../../docs/core_catalog/bindings/image.lm2#L16207)

  **Call shape [`glTexBuffer`](../../docs/core_catalog/bindings/image.lm2#L16207):**

  ```lm2
  image\gpu\sdl\glTexBuffer(input_target input_internalformat input_buffer)
  ```

  <a id="worked-capi_ae6da99d240e383e"></a>
  **LMX example · `glTexBuffer`**

  Count calls to `glTexBuffer` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glTexBuffer(target internalformat buffer)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:1667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1667) · [LMX adapter: image.lm2:16197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16197) · [glTexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae6da99d240e383e).

  **Further reading:** [DevDocs: glTexBuffer](https://devdocs.io/opengl~4/gltexbuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexBufferARB`](../../docs/core_catalog/bindings/image.lm2#L16215)

  **Call shape [`glTexBufferARB`](../../docs/core_catalog/bindings/image.lm2#L16215):**

  ```lm2
  image\gpu\sdl\glTexBufferARB(input_target input_internalformat input_buffer)
  ```

  Source: [SDL_opengl_glext.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4641) · [LMX adapter: image.lm2:16197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16197) · [glTexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_99be46fab6a9f73f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L16223)

  **Call shape [`glTexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L16223):**

  ```lm2
  image\gpu\sdl\glTexBufferEXT(input_target input_internalformat input_buffer)
  ```

  Source: [SDL_opengl_glext.h:8676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8676) · [LMX adapter: image.lm2:16197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16197) · [glTexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bbcf3fcd52458039).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexBufferOES`](../../docs/core_catalog/bindings/image.lm2#L16237)

  **Call shape [`glTexBufferOES`](../../docs/core_catalog/bindings/image.lm2#L16237):**

  ```lm2
  image\gpu\sdl\glTexBufferOES(input_target input_internalformat input_buffer)
  ```

  Source: [SDL_opengles2_gl2ext.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-640) · [LMX adapter: image.lm2:16227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16227) · [glTexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2464cf8570a31a38).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexBufferRange`](../../docs/core_catalog/bindings/image.lm2#L16565)

  **Call shape [`glTexBufferRange`](../../docs/core_catalog/bindings/image.lm2#L16565):**

  ```lm2
  image\gpu\sdl\glTexBufferRange(input_target input_internalformat input_buffer input_offset input_size)
  ```

  Source: [SDL_opengl_glext.h:2792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2792) · [LMX adapter: image.lm2:16551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16551) · [glTexBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBufferRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_83d8327f0b6f2f38).

  **Further reading:** [DevDocs: glTexBufferRange](https://devdocs.io/opengl~4/gltexbufferrange.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L16583)

  **Call shape [`glTexBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L16583):**

  ```lm2
  image\gpu\sdl\glTexBufferRangeEXT(input_target input_internalformat input_buffer input_offset input_size)
  ```

  Source: [SDL_opengles2_gl2ext.h:2144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2144) · [LMX adapter: image.lm2:16569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16569) · [glTexBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBufferRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3230678b8f666c59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexBufferRangeOES`](../../docs/core_catalog/bindings/image.lm2#L16593)

  **Call shape [`glTexBufferRangeOES`](../../docs/core_catalog/bindings/image.lm2#L16593):**

  ```lm2
  image\gpu\sdl\glTexBufferRangeOES(input_target input_internalformat input_buffer input_offset input_size)
  ```

  Source: [SDL_opengles2_gl2ext.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-641) · [LMX adapter: image.lm2:16569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16569) · [glTexBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBufferRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e67d38843023f644).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L20423)

  **Call shape [`glTexPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L20423):**

  ```lm2
  image\gpu\sdl\glTexPageCommitmentARB(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_commit)
  ```

  Source: [SDL_opengl_glext.h:4595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4595) · [LMX adapter: image.lm2:20402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20402) · [gl.xml:24721](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24721)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6890ea4727e780fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexPageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L20448)

  **Call shape [`glTexPageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L20448):**

  ```lm2
  image\gpu\sdl\glTexPageCommitmentEXT(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_commit)
  ```

  Source: [SDL_opengles2_gl2ext.h:2037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2037) · [LMX adapter: image.lm2:20427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20427) · [gl.xml:24733](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24733)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49f8d142de4b5cde).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L20320)

  **Call shape [`glTexPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L20320):**

  ```lm2
  image\gpu\sdl\glTexPageCommitmentMemNV(input_target input_layer input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_memory input_offset input_commit)
  ```

  Source: [SDL_opengl_glext.h:10688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10688) · [LMX adapter: image.lm2:20293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20293) · [gl.xml:24746](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24746)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e9a56e84e3d284d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L43535)

  **Call shape [`glTextureAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L43535):**

  ```lm2
  image\gpu\sdl\glTextureAttachMemoryNV(input_texture input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:10675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10675) · [LMX adapter: image.lm2:43526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43526) · [gl.xml:25138](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25138)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a08cae8686404cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureBuffer`](../../docs/core_catalog/bindings/image.lm2#L34284)

  **Call shape [`glTextureBuffer`](../../docs/core_catalog/bindings/image.lm2#L34284):**

  ```lm2
  image\gpu\sdl\glTextureBuffer(input_texture input_internalformat input_buffer)
  ```

  Source: [SDL_opengl_glext.h:3062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3062) · [LMX adapter: image.lm2:34275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34275) · [glTexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a352a1e41192642).

  **Further reading:** [DevDocs: glTextureBuffer](https://devdocs.io/opengl~4/gltexbuffer.xhtml#glTextureBuffer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32680)

  **Call shape [`glTextureBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32680):**

  ```lm2
  image\gpu\sdl\glTextureBufferEXT(input_texture input_target input_internalformat input_buffer)
  ```

  Source: [SDL_opengl_glext.h:7489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7489) · [LMX adapter: image.lm2:32669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32669) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb605ad52aaeabd2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureBufferRange`](../../docs/core_catalog/bindings/image.lm2#L34546)

  **Call shape [`glTextureBufferRange`](../../docs/core_catalog/bindings/image.lm2#L34546):**

  ```lm2
  image\gpu\sdl\glTextureBufferRange(input_texture input_internalformat input_buffer input_offset input_size)
  ```

  Source: [SDL_opengl_glext.h:3063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3063) · [LMX adapter: image.lm2:34533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34533) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1456d801956b84ac).

  **Further reading:** [DevDocs: glTextureBufferRange](https://devdocs.io/opengl~4/gltexbufferrange.xhtml#glTextureBufferRange) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L32747)

  **Call shape [`glTextureBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L32747):**

  ```lm2
  image\gpu\sdl\glTextureBufferRangeEXT(input_texture input_target input_internalformat input_buffer input_offset input_size)
  ```

  Source: [SDL_opengl_glext.h:7595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7595) · [LMX adapter: image.lm2:32732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32732) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_489bab85539d7e00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexturePageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L38333)

  **Call shape [`glTexturePageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L38333):**

  ```lm2
  image\gpu\sdl\glTexturePageCommitmentEXT(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_commit)
  ```

  Source: [SDL_opengl_glext.h:7608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7608) · [LMX adapter: image.lm2:38312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38312) · [gl.xml:25296](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25296)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19ed3d408d666f76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexturePageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L38262)

  **Call shape [`glTexturePageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L38262):**

  ```lm2
  image\gpu\sdl\glTexturePageCommitmentMemNV(input_texture input_layer input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_memory input_offset input_commit)
  ```

  Source: [SDL_opengl_glext.h:10690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10690) · [LMX adapter: image.lm2:38235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38235) · [gl.xml:25308](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25308)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_722b73f83dc1b240).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-motion"></a>
### Motion estimation and extrapolation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ref`, `target` | Equal-sized input images: GL_R8 or an EGLImage with a luminance plane. Dimensions are multiples of the motion-search block size. |
| `output` | GL_RGBA16F output texture with one texel per search block. R/G receives X/Y displacement in pixels. |
| `mask` | GL_R8UI texture matching output dimensions. Zero skips the corresponding block; a nonzero texel enables it. |

- [`image\gpu\glTexEstimateMotionQCOM`](../../docs/core_catalog/bindings/image.lm2#L9251)

  **Call shape [`glTexEstimateMotionQCOM`](../../docs/core_catalog/bindings/image.lm2#L9251):**

  ```lm2
  image\gpu\sdl\glTexEstimateMotionQCOM(input_ref input_target input_output)
  ```

  <a id="worked-capi_49592a9b0a733a34"></a>
  **LMX example · `glTexEstimateMotionQCOM`**

  Count calls to `glTexEstimateMotionQCOM` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glTexEstimateMotionQCOM(ref target output)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengles2_gl2ext.h:3910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3910) · [LMX adapter: image.lm2:9242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9242) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49592a9b0a733a34).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexEstimateMotionRegionsQCOM`](../../docs/core_catalog/bindings/image.lm2#L9238)

  **Call shape [`glTexEstimateMotionRegionsQCOM`](../../docs/core_catalog/bindings/image.lm2#L9238):**

  ```lm2
  image\gpu\sdl\glTexEstimateMotionRegionsQCOM(input_ref input_target input_output input_mask)
  ```

  Source: [SDL_opengles2_gl2ext.h:3911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3911) · [LMX adapter: image.lm2:9227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9227) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6974420eb79a3525).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-coordinates-extra"></a>
### Texture coordinates and matrix

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `u`, `v` | Two texture coordinates of the current vertex. The texture-matrix selection method takes no arguments. |

- [`image\gpu\sgl_t2f`](../../docs/core_catalog/bindings/image.lm2#L56575)

  these functions only set the internal 'current texcoord / color / point size' (valid inside or outside begin/end)

  **Call shape [`sgl_t2f`](../../docs/core_catalog/bindings/image.lm2#L56575):**

  ```lm2
  image\gpu\sokol\sgl_t2f(input_u input_v)
  ```

  <a id="worked-capi_73998d482e47d47d"></a>
  **LMX example · `sgl_t2f`**

  Count calls to `sgl_t2f` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sokol\sgl_t2f(u v)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [sokol_gl.h:4117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4117) · [LMX adapter: image.lm2:56567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56567)

  Source: [sokol_gl.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-897) · [LMX adapter: image.lm2:56567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56567) · [sokol_gl.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-898) · [LMX adapter: image.lm2:56567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56567)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_73998d482e47d47d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gl.h:898 (sokol: sgl_t2f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-898) · [LMX adapter: image.lm2:56567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56567)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
