# Textures, images and samplers — 2

Textures, images and samplers — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image.gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54035) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2584) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image.gpu\glMultiTexGendEXT`](../../docs/core_catalog/bindings/image.lm2#L12851)

  **Call shape [`glMultiTexGendEXT`](../../docs/core_catalog/bindings/image.lm2#L12851):**

  ```lm2
  image.gpu\sdl\glMultiTexGendEXT(input_texunit input_coord input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7398) · [LMX adapter: image.lm2:12842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12842) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c63ab15163a24fba).

  <a id="reading-method-capi_c63ab15163a24fba"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexGendvEXT`](../../docs/core_catalog/bindings/image.lm2#L13650)

  **Call shape [`glMultiTexGendvEXT`](../../docs/core_catalog/bindings/image.lm2#L13650):**

  ```lm2
  image.gpu\sdl\glMultiTexGendvEXT(input_texunit input_coord input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7399) · [LMX adapter: image.lm2:13641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13641) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7244cbc317750260).

  <a id="reading-method-capi_7244cbc317750260"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexGenfEXT`](../../docs/core_catalog/bindings/image.lm2#L12932)

  **Call shape [`glMultiTexGenfEXT`](../../docs/core_catalog/bindings/image.lm2#L12932):**

  ```lm2
  image.gpu\sdl\glMultiTexGenfEXT(input_texunit input_coord input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7400) · [LMX adapter: image.lm2:12923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12923) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b44de040feef8824).

  <a id="reading-method-capi_b44de040feef8824"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexGenfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13678)

  **Call shape [`glMultiTexGenfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13678):**

  ```lm2
  image.gpu\sdl\glMultiTexGenfvEXT(input_texunit input_coord input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7401) · [LMX adapter: image.lm2:13669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13669) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3791ea1fca9d4a0).

  <a id="reading-method-capi_c3791ea1fca9d4a0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexGeniEXT`](../../docs/core_catalog/bindings/image.lm2#L12967)

  **Call shape [`glMultiTexGeniEXT`](../../docs/core_catalog/bindings/image.lm2#L12967):**

  ```lm2
  image.gpu\sdl\glMultiTexGeniEXT(input_texunit input_coord input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7402) · [LMX adapter: image.lm2:12958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12958) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95f61983999ad280).

  <a id="reading-method-capi_95f61983999ad280"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexGenivEXT`](../../docs/core_catalog/bindings/image.lm2#L13713)

  **Call shape [`glMultiTexGenivEXT`](../../docs/core_catalog/bindings/image.lm2#L13713):**

  ```lm2
  image.gpu\sdl\glMultiTexGenivEXT(input_texunit input_coord input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7403) · [LMX adapter: image.lm2:13704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13704) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_974f320a8004b1c9).

  <a id="reading-method-capi_974f320a8004b1c9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPathTexGenNV`](../../docs/core_catalog/bindings/image.lm2#L14798)

  **Call shape [`glPathTexGenNV`](../../docs/core_catalog/bindings/image.lm2#L14798):**

  ```lm2
  image.gpu\sdl\glPathTexGenNV(input_texCoordSet input_genMode input_components input_coeffs)
  ```

  Source: [SDL_opengl_glext.h:11104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11104) · [LMX adapter: image.lm2:14787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14787) · [gl.xml:20189](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20189)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8b37d5519c728229).

  <a id="reading-method-capi_8b37d5519c728229"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelTexGenParameterfSGIS`](../../docs/core_catalog/bindings/image.lm2#L17630)

  **Call shape [`glPixelTexGenParameterfSGIS`](../../docs/core_catalog/bindings/image.lm2#L17630):**

  ```lm2
  image.gpu\sdl\glPixelTexGenParameterfSGIS(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:12439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12439) · [LMX adapter: image.lm2:17605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17605)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2e773af9e26a3fa).

  <a id="reading-method-capi_a2e773af9e26a3fa"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L25263)

  **Call shape [`glPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L25263):**

  ```lm2
  image.gpu\sdl\glPixelTexGenParameterfvSGIS(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12440) · [LMX adapter: image.lm2:25244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25244)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_45daa90bef597209).

  <a id="reading-method-capi_45daa90bef597209"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelTexGenParameteriSGIS`](../../docs/core_catalog/bindings/image.lm2#L18138)

  **Call shape [`glPixelTexGenParameteriSGIS`](../../docs/core_catalog/bindings/image.lm2#L18138):**

  ```lm2
  image.gpu\sdl\glPixelTexGenParameteriSGIS(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:12437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12437) · [LMX adapter: image.lm2:18101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18101)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8acf0d2200a24188).

  <a id="reading-method-capi_8acf0d2200a24188"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/image.lm2#L25511)

  **Call shape [`glPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/image.lm2#L25511):**

  ```lm2
  image.gpu\sdl\glPixelTexGenParameterivSGIS(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12438) · [LMX adapter: image.lm2:25492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25492)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c438901a103f84e).

  <a id="reading-method-capi_6c438901a103f84e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPixelTexGenSGIX`](../../docs/core_catalog/bindings/image.lm2#L5763)

  **Call shape [`glPixelTexGenSGIX`](../../docs/core_catalog/bindings/image.lm2#L5763):**

  ```lm2
  image.gpu\sdl\glPixelTexGenSGIX(input_mode)
  ```

  <a id="worked-capi_b14e160e54998478"></a>
  **LMX example · `glPixelTexGenSGIX`**

  Count calls to `glPixelTexGenSGIX` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glPixelTexGenSGIX(mode)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:12799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12799) · [LMX adapter: image.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5727) · [gl.xml:20276](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20276)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b14e160e54998478).

  <a id="reading-method-capi_b14e160e54998478"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexGend`](../../docs/core_catalog/bindings/image.lm2#L12837)

  Texture mapping

  **Call shape [`glTexGend`](../../docs/core_catalog/bindings/image.lm2#L12837):**

  ```lm2
  image.gpu\sdl\glTexGend(input_coord input_pname input_param)
  ```

  Source: [SDL_opengl.h:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1281) · [LMX adapter: image.lm2:12826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12826) · [SDL_opengl.h:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1285) · [LMX adapter: image.lm2:12826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12826)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0388f95fc06316f3).

  <a id="reading-method-capi_0388f95fc06316f3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexGendv`](../../docs/core_catalog/bindings/image.lm2#L16842)

  **Call shape [`glTexGendv`](../../docs/core_catalog/bindings/image.lm2#L16842):**

  ```lm2
  image.gpu\sdl\glTexGendv(input_coord input_pname input_params)
  ```

  Source: [SDL_opengl.h:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1289) · [LMX adapter: image.lm2:16830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16830) · [glTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexGen.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_75496b4e89e4486b).

  <a id="reading-method-capi_75496b4e89e4486b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexGenf`](../../docs/core_catalog/bindings/image.lm2#L13841)

  **Call shape [`glTexGenf`](../../docs/core_catalog/bindings/image.lm2#L13841):**

  ```lm2
  image.gpu\sdl\glTexGenf(input_coord input_pname input_param)
  ```

  Source: [SDL_opengl.h:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1286) · [LMX adapter: image.lm2:13831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13831) · [glTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexGen.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2b4fe086452c27ff).

  <a id="reading-method-capi_2b4fe086452c27ff"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexGenfv`](../../docs/core_catalog/bindings/image.lm2#L16922)

  **Call shape [`glTexGenfv`](../../docs/core_catalog/bindings/image.lm2#L16922):**

  ```lm2
  image.gpu\sdl\glTexGenfv(input_coord input_pname input_params)
  ```

  Source: [SDL_opengl.h:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1290) · [LMX adapter: image.lm2:16910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16910) · [glTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexGen.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7c3c0e9bbde3aee).

  <a id="reading-method-capi_f7c3c0e9bbde3aee"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexGeni`](../../docs/core_catalog/bindings/image.lm2#L13996)

  **Call shape [`glTexGeni`](../../docs/core_catalog/bindings/image.lm2#L13996):**

  ```lm2
  image.gpu\sdl\glTexGeni(input_coord input_pname input_param)
  ```

  Source: [SDL_opengl.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1287) · [LMX adapter: image.lm2:13986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13986) · [glTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexGen.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b09cdf96ae32cd1a).

  <a id="reading-method-capi_b09cdf96ae32cd1a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexGeniv`](../../docs/core_catalog/bindings/image.lm2#L17105)

  **Call shape [`glTexGeniv`](../../docs/core_catalog/bindings/image.lm2#L17105):**

  ```lm2
  image.gpu\sdl\glTexGeniv(input_coord input_pname input_params)
  ```

  Source: [SDL_opengl.h:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1291) · [LMX adapter: image.lm2:17093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17093) · [glTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexGen.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_384b078209f79a33).

  <a id="reading-method-capi_384b078209f79a33"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexGenxOES`](../../docs/core_catalog/bindings/image.lm2#L13769)

  **Call shape [`glTexGenxOES`](../../docs/core_catalog/bindings/image.lm2#L13769):**

  ```lm2
  image.gpu\sdl\glTexGenxOES(input_coord input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5620) · [LMX adapter: image.lm2:13761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13761) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_68a3b2ecc3094e7b).

  <a id="reading-method-capi_68a3b2ecc3094e7b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexGenxvOES`](../../docs/core_catalog/bindings/image.lm2#L16855)

  **Call shape [`glTexGenxvOES`](../../docs/core_catalog/bindings/image.lm2#L16855):**

  ```lm2
  image.gpu\sdl\glTexGenxvOES(input_coord input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5621) · [LMX adapter: image.lm2:16847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16847) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd9382f3c2ddfd83).

  <a id="reading-method-capi_bd9382f3c2ddfd83"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L21619)

  **Call shape [`glTexImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L21619):**

  ```lm2
  image.gpu\sdl\glTexImage2DMultisampleCoverageNV(input_target input_coverageSamples input_colorSamples input_internalFormat input_width input_height input_fixedSampleLocations)
  ```

  Source: [SDL_opengl_glext.h:11541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11541) · [LMX adapter: image.lm2:21603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21603) · [gl.xml:24632](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24632)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_58b748f8d48f78a4).

  <a id="reading-method-capi_58b748f8d48f78a4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L21641)

  **Call shape [`glTexImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L21641):**

  ```lm2
  image.gpu\sdl\glTexImage3DMultisampleCoverageNV(input_target input_coverageSamples input_colorSamples input_internalFormat input_width input_height input_depth input_fixedSampleLocations)
  ```

  Source: [SDL_opengl_glext.h:11542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11542) · [LMX adapter: image.lm2:21624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21624) · [gl.xml:24682](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24682)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bf063216633242df).

  <a id="reading-method-capi_bf063216633242df"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexStorage1D`](../../docs/core_catalog/bindings/image.lm2#L20769)

  **Call shape [`glTexStorage1D`](../../docs/core_catalog/bindings/image.lm2#L20769):**

  ```lm2
  image.gpu\sdl\glTexStorage1D(input_target input_levels input_internalformat input_width)
  ```

  Source: [SDL_opengl_glext.h:2455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2455) · [LMX adapter: image.lm2:20757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20757) · [glTexStorage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_faddc368fc63d651).

  <a id="reading-method-capi_faddc368fc63d651"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexStorage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L20778)

  **Call shape [`glTexStorage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L20778):**

  ```lm2
  image.gpu\sdl\glTexStorage1DEXT(input_target input_levels input_internalformat input_width)
  ```

  Source: [SDL_opengl_glext.h:8971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8971) · [LMX adapter: image.lm2:20757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20757) · [glTexStorage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9ddb855d97e31270).

  <a id="reading-method-capi_9ddb855d97e31270"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexStorage2D`](../../docs/core_catalog/bindings/image.lm2#L20797)

  **Call shape [`glTexStorage2D`](../../docs/core_catalog/bindings/image.lm2#L20797):**

  ```lm2
  image.gpu\sdl\glTexStorage2D(input_target input_levels input_internalformat input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2456) · [LMX adapter: image.lm2:20783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20783) · [glTexStorage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5d32397b3c2ae333).

  <a id="reading-method-capi_5d32397b3c2ae333"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexStorage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L20808)

  **Call shape [`glTexStorage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L20808):**

  ```lm2
  image.gpu\sdl\glTexStorage2DEXT(input_target input_levels input_internalformat input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:8972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8972) · [LMX adapter: image.lm2:20783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20783) · [glTexStorage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a1cf73ef094ad6bf).

  <a id="reading-method-capi_a1cf73ef094ad6bf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexStorage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L20915)

  **Call shape [`glTexStorage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L20915):**

  ```lm2
  image.gpu\sdl\glTexStorage2DMultisample(input_target input_samples input_internalformat input_width input_height input_fixedsamplelocations)
  ```

  Source: [SDL_opengl_glext.h:2793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2793) · [LMX adapter: image.lm2:20884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20884) · [glTexStorage2DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage2DMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ac9712e959dae167).

  <a id="reading-method-capi_ac9712e959dae167"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexStorage3D`](../../docs/core_catalog/bindings/image.lm2#L20959)

  **Call shape [`glTexStorage3D`](../../docs/core_catalog/bindings/image.lm2#L20959):**

  ```lm2
  image.gpu\sdl\glTexStorage3D(input_target input_levels input_internalformat input_width input_height input_depth)
  ```

  Source: [SDL_opengl_glext.h:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2457) · [LMX adapter: image.lm2:20944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20944) · [glTexStorage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_44be42a31a062dae).

  <a id="reading-method-capi_44be42a31a062dae"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexStorage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L20971)

  **Call shape [`glTexStorage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L20971):**

  ```lm2
  image.gpu\sdl\glTexStorage3DEXT(input_target input_levels input_internalformat input_width input_height input_depth)
  ```

  Source: [SDL_opengl_glext.h:8973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8973) · [LMX adapter: image.lm2:20944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20944) · [glTexStorage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d4db3346bf801bf).

  <a id="reading-method-capi_9d4db3346bf801bf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexStorage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L21031)

  **Call shape [`glTexStorage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L21031):**

  ```lm2
  image.gpu\sdl\glTexStorage3DMultisample(input_target input_samples input_internalformat input_width input_height input_depth input_fixedsamplelocations)
  ```

  Source: [SDL_opengl_glext.h:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2794) · [LMX adapter: image.lm2:20998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20998) · [glTexStorage3DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3DMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92d10290d32f271e).

  <a id="reading-method-capi_92d10290d32f271e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexStorage3DMultisampleOES`](../../docs/core_catalog/bindings/image.lm2#L20994)

  **Call shape [`glTexStorage3DMultisampleOES`](../../docs/core_catalog/bindings/image.lm2#L20994):**

  ```lm2
  image.gpu\sdl\glTexStorage3DMultisampleOES(input_target input_samples input_internalformat input_width input_height input_depth input_fixedsamplelocations)
  ```

  Source: [SDL_opengles2_gl2ext.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-718) · [LMX adapter: image.lm2:20976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20976) · [glTexStorage3DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexStorage3DMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_283cef5115614ba6).

  <a id="reading-method-capi_283cef5115614ba6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexStorageAttribs2DEXT`](../../docs/core_catalog/bindings/image.lm2#L21138)

  **Call shape [`glTexStorageAttribs2DEXT`](../../docs/core_catalog/bindings/image.lm2#L21138):**

  ```lm2
  image.gpu\sdl\glTexStorageAttribs2DEXT(input_target input_levels input_internalformat input_width input_height input_attrib_list)
  ```

  Source: [SDL_opengles2_gl2ext.h:2320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2320) · [LMX adapter: image.lm2:21124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21124) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f55b95eee4e2f53).

  <a id="reading-method-capi_5f55b95eee4e2f53"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexStorageAttribs3DEXT`](../../docs/core_catalog/bindings/image.lm2#L21098)

  **Call shape [`glTexStorageAttribs3DEXT`](../../docs/core_catalog/bindings/image.lm2#L21098):**

  ```lm2
  image.gpu\sdl\glTexStorageAttribs3DEXT(input_target input_levels input_internalformat input_width input_height input_depth input_attrib_list)
  ```

  Source: [SDL_opengles2_gl2ext.h:2321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2321) · [LMX adapter: image.lm2:21083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21083) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_faf573d434c0eadf).

  <a id="reading-method-capi_faf573d434c0eadf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexStorageMem1DEXT`](../../docs/core_catalog/bindings/image.lm2#L21158)

  **Call shape [`glTexStorageMem1DEXT`](../../docs/core_catalog/bindings/image.lm2#L21158):**

  ```lm2
  image.gpu\sdl\glTexStorageMem1DEXT(input_target input_levels input_internalFormat input_width input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:8091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8091) · [LMX adapter: image.lm2:21143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21143) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_722c89f00d71be5f).

  <a id="reading-method-capi_722c89f00d71be5f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexStorageMem2DEXT`](../../docs/core_catalog/bindings/image.lm2#L21119)

  **Call shape [`glTexStorageMem2DEXT`](../../docs/core_catalog/bindings/image.lm2#L21119):**

  ```lm2
  image.gpu\sdl\glTexStorageMem2DEXT(input_target input_levels input_internalFormat input_width input_height input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:8081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8081) · [LMX adapter: image.lm2:21103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21103) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f588ffdd0d2652d8).

  <a id="reading-method-capi_f588ffdd0d2652d8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L20939)

  **Call shape [`glTexStorageMem2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L20939):**

  ```lm2
  image.gpu\sdl\glTexStorageMem2DMultisampleEXT(input_target input_samples input_internalFormat input_width input_height input_fixedSampleLocations input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:8082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8082) · [LMX adapter: image.lm2:20920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20920) · [gl.xml:24979](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24979)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dce880dc213416cc).

  <a id="reading-method-capi_dce880dc213416cc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexStorageMem3DEXT`](../../docs/core_catalog/bindings/image.lm2#L21078)

  **Call shape [`glTexStorageMem3DEXT`](../../docs/core_catalog/bindings/image.lm2#L21078):**

  ```lm2
  image.gpu\sdl\glTexStorageMem3DEXT(input_target input_levels input_internalFormat input_width input_height input_depth input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:8083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8083) · [LMX adapter: image.lm2:21061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21061) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3d25f08de6f8e0a).

  <a id="reading-method-capi_d3d25f08de6f8e0a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L21056)

  **Call shape [`glTexStorageMem3DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L21056):**

  ```lm2
  image.gpu\sdl\glTexStorageMem3DMultisampleEXT(input_target input_samples input_internalFormat input_width input_height input_depth input_fixedSampleLocations input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:8084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8084) · [LMX adapter: image.lm2:21036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21036) · [gl.xml:25001](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25001)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b0309ce1bc13edda).

  <a id="reading-method-capi_b0309ce1bc13edda"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexStorageSparseAMD`](../../docs/core_catalog/bindings/image.lm2#L15213)

  **Call shape [`glTexStorageSparseAMD`](../../docs/core_catalog/bindings/image.lm2#L15213):**

  ```lm2
  image.gpu\sdl\glTexStorageSparseAMD(input_target input_internalFormat input_width input_height input_depth input_layers input_flags)
  ```

  Source: [SDL_opengl_glext.h:6054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6054) · [LMX adapter: image.lm2:15200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15200) · [gl.xml:25013](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25013)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9fc095b63fedaa27).

  <a id="reading-method-capi_9fc095b63fedaa27"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTextureImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L32494)

  **Call shape [`glTextureImage2DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L32494):**

  ```lm2
  image.gpu\sdl\glTextureImage2DMultisampleCoverageNV(input_texture input_target input_coverageSamples input_colorSamples input_internalFormat input_width input_height input_fixedSampleLocations)
  ```

  Source: [SDL_opengl_glext.h:11545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11545) · [LMX adapter: image.lm2:32476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32476) · [gl.xml:25225](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25225)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3f837d57b56573e).

  <a id="reading-method-capi_d3f837d57b56573e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTextureImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L32518)

  **Call shape [`glTextureImage3DMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L32518):**

  ```lm2
  image.gpu\sdl\glTextureImage3DMultisampleCoverageNV(input_texture input_target input_coverageSamples input_colorSamples input_internalFormat input_width input_height input_depth input_fixedSampleLocations)
  ```

  Source: [SDL_opengl_glext.h:11546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11546) · [LMX adapter: image.lm2:32499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32499) · [gl.xml:25260](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25260)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cd59666dec56b3e5).

  <a id="reading-method-capi_cd59666dec56b3e5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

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

- [`image.gpu\glMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14640)

  **Call shape [`glMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14640):**

  ```lm2
  image.gpu\sdl\glMultiTexImage1DEXT(input_texunit input_target input_level input_internalformat input_width input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7413) · [LMX adapter: image.lm2:14622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14622) · [gl.xml:19049](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19049)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_821a9b7945eb8af9).

  <a id="reading-method-capi_821a9b7945eb8af9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14709)

  **Call shape [`glMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14709):**

  ```lm2
  image.gpu\sdl\glMultiTexImage2DEXT(input_texunit input_target input_level input_internalformat input_width input_height input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7414) · [LMX adapter: image.lm2:14690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14690) · [gl.xml:19061](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19061)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f479e23b3bb804e2).

  <a id="reading-method-capi_f479e23b3bb804e2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L14734)

  **Call shape [`glMultiTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L14734):**

  ```lm2
  image.gpu\sdl\glMultiTexImage3DEXT(input_texunit input_target input_level input_internalformat input_width input_height input_depth input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7426) · [LMX adapter: image.lm2:14714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14714) · [gl.xml:19074](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19074)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a4800a2165706868).

  <a id="reading-method-capi_a4800a2165706868"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14595)

  **Call shape [`glMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14595):**

  ```lm2
  image.gpu\sdl\glMultiTexSubImage1DEXT(input_texunit input_target input_level input_xoffset input_width input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7415) · [LMX adapter: image.lm2:14579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14579) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_101baf37d80c6e6d).

  <a id="reading-method-capi_101baf37d80c6e6d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14471)

  **Call shape [`glMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14471):**

  ```lm2
  image.gpu\sdl\glMultiTexSubImage2DEXT(input_texunit input_target input_level input_xoffset input_yoffset input_width input_height input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7416) · [LMX adapter: image.lm2:14453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14453) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3328a1a97c40095d).

  <a id="reading-method-capi_3328a1a97c40095d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L14448)

  **Call shape [`glMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L14448):**

  ```lm2
  image.gpu\sdl\glMultiTexSubImage3DEXT(input_texunit input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7427) · [LMX adapter: image.lm2:14428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14428) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9a88c698ca4696f6).

  <a id="reading-method-capi_9a88c698ca4696f6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMulticastCopyImageSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L30059)

  **Call shape [`glMulticastCopyImageSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L30059):**

  ```lm2
  image.gpu\sdl\glMulticastCopyImageSubDataNV(input_srcGpu input_dstGpuMask input_srcName input_srcTarget input_srcLevel input_srcX input_srcY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_srcWidth input_srcHeight input_srcDepth)
  ```

  Source: [SDL_opengl_glext.h:10450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10450) · [LMX adapter: image.lm2:30030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30030) · [gl.xml:19213](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19213)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e32448a2e77ed87).

  <a id="reading-method-capi_5e32448a2e77ed87"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L19773)

  **Call shape [`glTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L19773):**

  ```lm2
  image.gpu\sdl\glTexImage1D(input_target input_level input_internalFormat input_width input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1327) · [LMX adapter: image.lm2:19745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19745) · [glTexImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b66b4a440db24d14).

  <a id="reading-method-capi_b66b4a440db24d14"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L19813)

  **Call shape [`glTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L19813):**

  ```lm2
  image.gpu\sdl\glTexImage2D(input_target input_level input_internalFormat input_width input_height input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1333) · [LMX adapter: image.lm2:19778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19778) · [glTexImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b8ace0ef2dad245c).

  <a id="reading-method-capi_b8ace0ef2dad245c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexImage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L20902)

  **Call shape [`glTexImage2DMultisample`](../../docs/core_catalog/bindings/image.lm2#L20902):**

  ```lm2
  image.gpu\sdl\glTexImage2DMultisample(input_target input_samples input_internalformat input_width input_height input_fixedsamplelocations)
  ```

  <a id="worked-capi_860f1a48a61d1965"></a>
  **LMX example · `glTexImage2DMultisample`**

  Count calls to `glTexImage2DMultisample` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glTexImage2DMultisample(target samples internalformat width height fixedsamplelocations)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:1784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1784) · [LMX adapter: image.lm2:20884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20884) · [glTexImage2DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexImage2DMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_860f1a48a61d1965).

  <a id="reading-method-capi_860f1a48a61d1965"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexImage3D`](../../docs/core_catalog/bindings/image.lm2#L19852)

  **Call shape [`glTexImage3D`](../../docs/core_catalog/bindings/image.lm2#L19852):**

  ```lm2
  image.gpu\sdl\glTexImage3D(input_target input_level input_internalFormat input_width input_height input_depth input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl.h:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2237) · [LMX adapter: image.lm2:19818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19818) · [glTexImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e82f5e769e7b1b19).

  <a id="reading-method-capi_e82f5e769e7b1b19"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L18670)

  **Call shape [`glTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L18670):**

  ```lm2
  image.gpu\sdl\glTexImage3DEXT(input_target input_level input_internalformat input_width input_height input_depth input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:8646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8646) · [LMX adapter: image.lm2:18650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18650) · [gl.xml:24657](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24657)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_163eb90a7f8d3ec1).

  <a id="reading-method-capi_163eb90a7f8d3ec1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexImage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L21017)

  **Call shape [`glTexImage3DMultisample`](../../docs/core_catalog/bindings/image.lm2#L21017):**

  ```lm2
  image.gpu\sdl\glTexImage3DMultisample(input_target input_samples input_internalformat input_width input_height input_depth input_fixedsamplelocations)
  ```

  Source: [SDL_opengl_glext.h:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1785) · [LMX adapter: image.lm2:20998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20998) · [glTexImage3DMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexImage3DMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_537480a7ab5693cf).

  <a id="reading-method-capi_537480a7ab5693cf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L18646)

  **Call shape [`glTexImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L18646):**

  ```lm2
  image.gpu\sdl\glTexImage3DOES(input_target input_level input_internalformat input_width input_height input_depth input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengles2_gl2ext.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-588) · [LMX adapter: image.lm2:18626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18626) · [gl.xml:24693](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24693)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90797a9e3a276404).

  <a id="reading-method-capi_90797a9e3a276404"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L18779)

  **Call shape [`glTexImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L18779):**

  ```lm2
  image.gpu\sdl\glTexImage4DSGIS(input_target input_level input_internalformat input_width input_height input_depth input_size4d input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:12501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12501) · [LMX adapter: image.lm2:18758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18758) · [gl.xml:24706](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24706)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_528b8910a4af19ff).

  <a id="reading-method-capi_528b8910a4af19ff"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L19692)

  **Call shape [`glTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L19692):**

  ```lm2
  image.gpu\sdl\glTexSubImage1D(input_target input_level input_xoffset input_width input_format input_type input_pixels)
  ```

  Source: [SDL_opengl.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1363) · [LMX adapter: image.lm2:19669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19669) · [glTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f3a4e2c3bc85787).

  <a id="reading-method-capi_6f3a4e2c3bc85787"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19664)

  **Call shape [`glTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19664):**

  ```lm2
  image.gpu\sdl\glTexSubImage1DEXT(input_target input_level input_xoffset input_width input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8580) · [LMX adapter: image.lm2:19641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19641) · [glTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage1D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f24f286d22ced8f1).

  <a id="reading-method-capi_f24f286d22ced8f1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L19580)

  **Call shape [`glTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L19580):**

  ```lm2
  image.gpu\sdl\glTexSubImage2D(input_target input_level input_xoffset input_yoffset input_width input_height input_format input_type input_pixels)
  ```

  Source: [SDL_opengl.h:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1369) · [LMX adapter: image.lm2:19553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19553) · [glTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87a39f44bfb6af48).

  <a id="reading-method-capi_87a39f44bfb6af48"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19548)

  **Call shape [`glTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19548):**

  ```lm2
  image.gpu\sdl\glTexSubImage2DEXT(input_target input_level input_xoffset input_yoffset input_width input_height input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8581) · [LMX adapter: image.lm2:19521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19521) · [glTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage2D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7dcfbe07daa8aa13).

  <a id="reading-method-capi_7dcfbe07daa8aa13"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L19412)

  **Call shape [`glTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L19412):**

  ```lm2
  image.gpu\sdl\glTexSubImage3D(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Source: [SDL_opengl.h:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2244) · [LMX adapter: image.lm2:19385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19385) · [glTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35bcdb43c5d83762).

  <a id="reading-method-capi_35bcdb43c5d83762"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L19380)

  **Call shape [`glTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L19380):**

  ```lm2
  image.gpu\sdl\glTexSubImage3DEXT(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:8647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8647) · [LMX adapter: image.lm2:19353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19353) · [glTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexSubImage3D.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7175d1a5ddeefc38).

  <a id="reading-method-capi_7175d1a5ddeefc38"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L19349)

  **Call shape [`glTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L19349):**

  ```lm2
  image.gpu\sdl\glTexSubImage3DOES(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_pixels)
  ```

  Source: [SDL_opengles2_gl2ext.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-589) · [LMX adapter: image.lm2:19330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19330) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c0758fab9381b46).

  <a id="reading-method-capi_3c0758fab9381b46"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexSubImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L19247)

  **Call shape [`glTexSubImage4DSGIS`](../../docs/core_catalog/bindings/image.lm2#L19247):**

  ```lm2
  image.gpu\sdl\glTexSubImage4DSGIS(input_target input_level input_xoffset input_yoffset input_zoffset input_woffset input_width input_height input_depth input_size4d input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:12502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12502) · [LMX adapter: image.lm2:19226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19226) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_262ff5b4ff5e27b2).

  <a id="reading-method-capi_262ff5b4ff5e27b2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L32145)

  **Call shape [`glTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L32145):**

  ```lm2
  image.gpu\sdl\glTextureImage1DEXT(input_texture input_target input_level input_internalformat input_width input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7376) · [LMX adapter: image.lm2:32126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32126) · [gl.xml:25200](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25200)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_219547696d1fa5ee).

  <a id="reading-method-capi_219547696d1fa5ee"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L32170)

  **Call shape [`glTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L32170):**

  ```lm2
  image.gpu\sdl\glTextureImage2DEXT(input_texture input_target input_level input_internalformat input_width input_height input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7377) · [LMX adapter: image.lm2:32150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32150) · [gl.xml:25212](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25212)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_146fa2d5ef3af2dd).

  <a id="reading-method-capi_146fa2d5ef3af2dd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTextureImage2DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L32425)

  **Call shape [`glTextureImage2DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L32425):**

  ```lm2
  image.gpu\sdl\glTextureImage2DMultisampleNV(input_texture input_target input_samples input_internalFormat input_width input_height input_fixedSampleLocations)
  ```

  Source: [SDL_opengl_glext.h:11543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11543) · [LMX adapter: image.lm2:32408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32408) · [gl.xml:25236](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25236)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04f225492a53dd96).

  <a id="reading-method-capi_04f225492a53dd96"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTextureImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L32196)

  **Call shape [`glTextureImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L32196):**

  ```lm2
  image.gpu\sdl\glTextureImage3DEXT(input_texture input_target input_level input_internalformat input_width input_height input_depth input_border input_format input_type input_pixels)
  ```

  Source: [SDL_opengl_glext.h:7389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7389) · [LMX adapter: image.lm2:32175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32175) · [gl.xml:25246](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25246)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48fe3480af5b563a).

  <a id="reading-method-capi_48fe3480af5b563a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTextureImage3DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L32448)

  **Call shape [`glTextureImage3DMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L32448):**

  ```lm2
  image.gpu\sdl\glTextureImage3DMultisampleNV(input_texture input_target input_samples input_internalFormat input_width input_height input_depth input_fixedSampleLocations)
  ```

  Source: [SDL_opengl_glext.h:11544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11544) · [LMX adapter: image.lm2:32430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32430) · [gl.xml:25272](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25272)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_674ec5134ff9d72c).

  <a id="reading-method-capi_674ec5134ff9d72c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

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

- [`image.gpu\glMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L13734)

  **Call shape [`glMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L13734):**

  ```lm2
  image.gpu\sdl\glMultiTexParameterIivEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7495) · [LMX adapter: image.lm2:13717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13717) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_428abd86e2e9506c).

  <a id="reading-method-capi_428abd86e2e9506c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L13756)

  **Call shape [`glMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L13756):**

  ```lm2
  image.gpu\sdl\glMultiTexParameterIuivEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7496) · [LMX adapter: image.lm2:13747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13747) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6e870b021af95e8).

  <a id="reading-method-capi_d6e870b021af95e8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L12953)

  **Call shape [`glMultiTexParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L12953):**

  ```lm2
  image.gpu\sdl\glMultiTexParameterfEXT(input_texunit input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7411) · [LMX adapter: image.lm2:12936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12936) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df2c02384ba6e28a).

  <a id="reading-method-capi_df2c02384ba6e28a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13699)

  **Call shape [`glMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13699):**

  ```lm2
  image.gpu\sdl\glMultiTexParameterfvEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7412) · [LMX adapter: image.lm2:13682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13682) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e0ccf1f64a9d9d2).

  <a id="reading-method-capi_7e0ccf1f64a9d9d2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L12988)

  **Call shape [`glMultiTexParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L12988):**

  ```lm2
  image.gpu\sdl\glMultiTexParameteriEXT(input_texunit input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7409) · [LMX adapter: image.lm2:12971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12971) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_698f8bc2e7226bec).

  <a id="reading-method-capi_698f8bc2e7226bec"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L13742)

  **Call shape [`glMultiTexParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L13742):**

  ```lm2
  image.gpu\sdl\glMultiTexParameterivEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7410) · [LMX adapter: image.lm2:13717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13717) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27872552cf3e07b3).

  <a id="reading-method-capi_27872552cf3e07b3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSamplerParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L34731)

  **Call shape [`glSamplerParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L34731):**

  ```lm2
  image.gpu\sdl\glSamplerParameterIiv(input_sampler input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:1878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1878) · [LMX adapter: image.lm2:34718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34718) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f50c965869993630).

  <a id="reading-method-capi_f50c965869993630"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSamplerParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L34759)

  **Call shape [`glSamplerParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L34759):**

  ```lm2
  image.gpu\sdl\glSamplerParameterIivEXT(input_sampler input_pname input_param)
  ```

  Source: [SDL_opengles2_gl2ext.h:2117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2117) · [LMX adapter: image.lm2:34746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34746) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_acd3a534d6d8fb71).

  <a id="reading-method-capi_acd3a534d6d8fb71"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSamplerParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L34770)

  **Call shape [`glSamplerParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L34770):**

  ```lm2
  image.gpu\sdl\glSamplerParameterIivOES(input_sampler input_pname input_param)
  ```

  Source: [SDL_opengles2_gl2ext.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-614) · [LMX adapter: image.lm2:34746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34746) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8488bb975b583f7f).

  <a id="reading-method-capi_8488bb975b583f7f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSamplerParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L34837)

  **Call shape [`glSamplerParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L34837):**

  ```lm2
  image.gpu\sdl\glSamplerParameterIuiv(input_sampler input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:1879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1879) · [LMX adapter: image.lm2:34824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34824) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f93b76da84b59e4).

  <a id="reading-method-capi_4f93b76da84b59e4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L34854)

  **Call shape [`glSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L34854):**

  ```lm2
  image.gpu\sdl\glSamplerParameterIuivEXT(input_sampler input_pname input_param)
  ```

  Source: [SDL_opengles2_gl2ext.h:2118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2118) · [LMX adapter: image.lm2:34841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34841) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f8d1ca3d80e6de0).

  <a id="reading-method-capi_6f8d1ca3d80e6de0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSamplerParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L34865)

  **Call shape [`glSamplerParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L34865):**

  ```lm2
  image.gpu\sdl\glSamplerParameterIuivOES(input_sampler input_pname input_param)
  ```

  Source: [SDL_opengles2_gl2ext.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-615) · [LMX adapter: image.lm2:34841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34841) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8bed35bf6fdcb77b).

  <a id="reading-method-capi_8bed35bf6fdcb77b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSamplerParameterf`](../../docs/core_catalog/bindings/image.lm2#L31443)

  **Call shape [`glSamplerParameterf`](../../docs/core_catalog/bindings/image.lm2#L31443):**

  ```lm2
  image.gpu\sdl\glSamplerParameterf(input_sampler input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1876) · [LMX adapter: image.lm2:31431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31431) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_010a505b0fc986c2).

  <a id="reading-method-capi_010a505b0fc986c2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSamplerParameterfv`](../../docs/core_catalog/bindings/image.lm2#L34656)

  **Call shape [`glSamplerParameterfv`](../../docs/core_catalog/bindings/image.lm2#L34656):**

  ```lm2
  image.gpu\sdl\glSamplerParameterfv(input_sampler input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1877) · [LMX adapter: image.lm2:34643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34643) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_224b1491a2392165).

  <a id="reading-method-capi_224b1491a2392165"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSamplerParameteri`](../../docs/core_catalog/bindings/image.lm2#L31563)

  **Call shape [`glSamplerParameteri`](../../docs/core_catalog/bindings/image.lm2#L31563):**

  ```lm2
  image.gpu\sdl\glSamplerParameteri(input_sampler input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:1874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1874) · [LMX adapter: image.lm2:31551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31551) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee8dc88e184560a6).

  <a id="reading-method-capi_ee8dc88e184560a6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSamplerParameteriv`](../../docs/core_catalog/bindings/image.lm2#L34742)

  **Call shape [`glSamplerParameteriv`](../../docs/core_catalog/bindings/image.lm2#L34742):**

  ```lm2
  image.gpu\sdl\glSamplerParameteriv(input_sampler input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:1875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1875) · [LMX adapter: image.lm2:34718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34718) · [glSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSamplerParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76939814d7e4f41f).

  <a id="reading-method-capi_76939814d7e4f41f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexBumpParameterfvATI`](../../docs/core_catalog/bindings/image.lm2#L25240)

  **Call shape [`glTexBumpParameterfvATI`](../../docs/core_catalog/bindings/image.lm2#L25240):**

  ```lm2
  image.gpu\sdl\glTexBumpParameterfvATI(input_pname input_param)
  ```

  <a id="worked-capi_a2402a4595ca6819"></a>
  **LMX example · `glTexBumpParameterfvATI`**

  Count calls to `glTexBumpParameterfvATI` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glTexBumpParameterfvATI(pname param)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:6377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6377) · [LMX adapter: image.lm2:25233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25233)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2402a4595ca6819).

  <a id="reading-method-capi_a2402a4595ca6819"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexBumpParameterivATI`](../../docs/core_catalog/bindings/image.lm2#L25488)

  **Call shape [`glTexBumpParameterivATI`](../../docs/core_catalog/bindings/image.lm2#L25488):**

  ```lm2
  image.gpu\sdl\glTexBumpParameterivATI(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:6376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6376) · [LMX adapter: image.lm2:25481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25481)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cd238948843d98da).

  <a id="reading-method-capi_cd238948843d98da"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexFilterFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L15312)

  **Call shape [`glTexFilterFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L15312):**

  ```lm2
  image.gpu\sdl\glTexFilterFuncSGIS(input_target input_filter input_n input_weights)
  ```

  Source: [SDL_opengl_glext.h:12533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12533) · [LMX adapter: image.lm2:15302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15302) · [gl.xml:24510](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24510)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca4bf79e21b0dade).

  <a id="reading-method-capi_ca4bf79e21b0dade"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L17223)

  **Call shape [`glTexParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L17223):**

  ```lm2
  image.gpu\sdl\glTexParameterIiv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1551) · [LMX adapter: image.lm2:17164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17164) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e571667132529e28).

  <a id="reading-method-capi_e571667132529e28"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L17238)

  **Call shape [`glTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L17238):**

  ```lm2
  image.gpu\sdl\glTexParameterIivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8823) · [LMX adapter: image.lm2:17164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17164) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e974704f0f89d12).

  <a id="reading-method-capi_4e974704f0f89d12"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L17309)

  **Call shape [`glTexParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L17309):**

  ```lm2
  image.gpu\sdl\glTexParameterIivOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-610) · [LMX adapter: image.lm2:17293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17293) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c6d03d1c24f0fa15).

  <a id="reading-method-capi_c6d03d1c24f0fa15"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L17330)

  **Call shape [`glTexParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L17330):**

  ```lm2
  image.gpu\sdl\glTexParameterIuiv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1552) · [LMX adapter: image.lm2:17314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17314) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e9be3e5730f9369e).

  <a id="reading-method-capi_e9be3e5730f9369e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L17345)

  **Call shape [`glTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L17345):**

  ```lm2
  image.gpu\sdl\glTexParameterIuivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8824) · [LMX adapter: image.lm2:17314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17314) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f18d66b3c573c41f).

  <a id="reading-method-capi_f18d66b3c573c41f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L17365)

  **Call shape [`glTexParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L17365):**

  ```lm2
  image.gpu\sdl\glTexParameterIuivOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-611) · [LMX adapter: image.lm2:17349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17349) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88c2db4060d58e9e).

  <a id="reading-method-capi_88c2db4060d58e9e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexParameterf`](../../docs/core_catalog/bindings/image.lm2#L13945)

  **Call shape [`glTexParameterf`](../../docs/core_catalog/bindings/image.lm2#L13945):**

  ```lm2
  image.gpu\sdl\glTexParameterf(input_target input_pname input_param)
  ```

  Source: [SDL_opengl.h:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1308) · [LMX adapter: image.lm2:13918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13918) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4656582175b4050c).

  <a id="reading-method-capi_4656582175b4050c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17088)

  **Call shape [`glTexParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17088):**

  ```lm2
  image.gpu\sdl\glTexParameterfv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1311) · [LMX adapter: image.lm2:17041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17041) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c381eca0bf8a4ab).

  <a id="reading-method-capi_5c381eca0bf8a4ab"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexParameteri`](../../docs/core_catalog/bindings/image.lm2#L14121)

  **Call shape [`glTexParameteri`](../../docs/core_catalog/bindings/image.lm2#L14121):**

  ```lm2
  image.gpu\sdl\glTexParameteri(input_target input_pname input_param)
  ```

  Source: [SDL_opengl.h:1309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1309) · [LMX adapter: image.lm2:14094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14094) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb33075e589ec1ba).

  <a id="reading-method-capi_cb33075e589ec1ba"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17289)

  **Call shape [`glTexParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17289):**

  ```lm2
  image.gpu\sdl\glTexParameteriv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1313) · [LMX adapter: image.lm2:17242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17242) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d57d50bf9fc6fe37).

  <a id="reading-method-capi_d57d50bf9fc6fe37"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexParameterxOES`](../../docs/core_catalog/bindings/image.lm2#L13826)

  **Call shape [`glTexParameterxOES`](../../docs/core_catalog/bindings/image.lm2#L13826):**

  ```lm2
  image.gpu\sdl\glTexParameterxOES(input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5557) · [LMX adapter: image.lm2:13804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13804) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8eef13ff652dabaf).

  <a id="reading-method-capi_8eef13ff652dabaf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L16905)

  **Call shape [`glTexParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L16905):**

  ```lm2
  image.gpu\sdl\glTexParameterxvOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5558) · [LMX adapter: image.lm2:16883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16883) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98ae4bb993ae5cb1).

  <a id="reading-method-capi_98ae4bb993ae5cb1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTextureFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L41555)

  **Call shape [`glTextureFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L41555):**

  ```lm2
  image.gpu\sdl\glTextureFoveationParametersQCOM(input_texture input_layer input_focalPoint input_focalX input_focalY input_gainX input_gainY input_foveaArea)
  ```

  Source: [SDL_opengles2_gl2ext.h:3962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3962) · [LMX adapter: image.lm2:41542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41542) · [gl.xml:25189](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25189)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2737e31b4926b2dd).

  <a id="reading-method-capi_2737e31b4926b2dd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTextureParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L34819)

  **Call shape [`glTextureParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L34819):**

  ```lm2
  image.gpu\sdl\glTextureParameterIiv(input_texture input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3081) · [LMX adapter: image.lm2:34805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34805) · [glTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa17da109305ac59).

  <a id="reading-method-capi_fa17da109305ac59"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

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

- [`image.gpu\glMultiTexCoord2dvARB`](../../docs/core_catalog/bindings/image.lm2#L25042)

  **Call shape [`glMultiTexCoord2dvARB`](../../docs/core_catalog/bindings/image.lm2#L25042):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2dvARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2968) · [LMX adapter: image.lm2:25005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25005) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_602e204526cfef2a).

  <a id="reading-method-capi_602e204526cfef2a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L17784)

  **Call shape [`glMultiTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L17784):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2f(input_target input_s input_t)
  ```

  Source: [SDL_opengl.h:2747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2747) · [LMX adapter: image.lm2:17772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17772) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_15b0f3a2528d5ace).

  <a id="reading-method-capi_15b0f3a2528d5ace"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord2fARB`](../../docs/core_catalog/bindings/image.lm2#L17795)

  **Call shape [`glMultiTexCoord2fARB`](../../docs/core_catalog/bindings/image.lm2#L17795):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2fARB(input_target input_s input_t)
  ```

  Source: [SDL_opengl.h:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2969) · [LMX adapter: image.lm2:17772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17772) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_97e925c5d96f4642).

  <a id="reading-method-capi_97e925c5d96f4642"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L25401)

  **Call shape [`glMultiTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L25401):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2fv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2749) · [LMX adapter: image.lm2:25373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25373) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b56df0598530f1ae).

  <a id="reading-method-capi_b56df0598530f1ae"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord2fvARB`](../../docs/core_catalog/bindings/image.lm2#L25410)

  **Call shape [`glMultiTexCoord2fvARB`](../../docs/core_catalog/bindings/image.lm2#L25410):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2fvARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2970) · [LMX adapter: image.lm2:25373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25373) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c538731e8912e56).

  <a id="reading-method-capi_7c538731e8912e56"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L18056)

  **Call shape [`glMultiTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L18056):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2hNV(input_target input_s input_t)
  ```

  Source: [SDL_opengl_glext.h:10607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10607) · [LMX adapter: image.lm2:18048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18048) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_edfc517b59453729).

  <a id="reading-method-capi_edfc517b59453729"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L25464)

  **Call shape [`glMultiTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L25464):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2hvNV(input_target input_v)
  ```

  Source: [SDL_opengl_glext.h:10608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10608) · [LMX adapter: image.lm2:25451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25451) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7f72c13fa39cecc).

  <a id="reading-method-capi_d7f72c13fa39cecc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L18946)

  **Call shape [`glMultiTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L18946):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2i(input_target input_s input_t)
  ```

  Source: [SDL_opengl.h:2751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2751) · [LMX adapter: image.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18934) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_38f5d9e9b20de3be).

  <a id="reading-method-capi_38f5d9e9b20de3be"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord2iARB`](../../docs/core_catalog/bindings/image.lm2#L18957)

  **Call shape [`glMultiTexCoord2iARB`](../../docs/core_catalog/bindings/image.lm2#L18957):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2iARB(input_target input_s input_t)
  ```

  Source: [SDL_opengl.h:2971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2971) · [LMX adapter: image.lm2:18934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18934) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5567d2ce376cf1b5).

  <a id="reading-method-capi_5567d2ce376cf1b5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L25620)

  **Call shape [`glMultiTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L25620):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2iv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2753) · [LMX adapter: image.lm2:25592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25592) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_831de5efb65a5ef3).

  <a id="reading-method-capi_831de5efb65a5ef3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord2ivARB`](../../docs/core_catalog/bindings/image.lm2#L25629)

  **Call shape [`glMultiTexCoord2ivARB`](../../docs/core_catalog/bindings/image.lm2#L25629):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2ivARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2972) · [LMX adapter: image.lm2:25592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25592) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08070b47a88a8cf4).

  <a id="reading-method-capi_08070b47a88a8cf4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L20555)

  **Call shape [`glMultiTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L20555):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2s(input_target input_s input_t)
  ```

  Source: [SDL_opengl.h:2755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2755) · [LMX adapter: image.lm2:20543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20543) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9cea54d25182bdd4).

  <a id="reading-method-capi_9cea54d25182bdd4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord2sARB`](../../docs/core_catalog/bindings/image.lm2#L20566)

  **Call shape [`glMultiTexCoord2sARB`](../../docs/core_catalog/bindings/image.lm2#L20566):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2sARB(input_target input_s input_t)
  ```

  Source: [SDL_opengl.h:2973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2973) · [LMX adapter: image.lm2:20543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20543) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42949b437e8c036c).

  <a id="reading-method-capi_42949b437e8c036c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L25776)

  **Call shape [`glMultiTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L25776):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2sv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2757) · [LMX adapter: image.lm2:25748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25748) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f4788358aa91df6e).

  <a id="reading-method-capi_f4788358aa91df6e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord2svARB`](../../docs/core_catalog/bindings/image.lm2#L25785)

  **Call shape [`glMultiTexCoord2svARB`](../../docs/core_catalog/bindings/image.lm2#L25785):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2svARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2974) · [LMX adapter: image.lm2:25748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25748) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fcfd9aaa72427bca).

  <a id="reading-method-capi_fcfd9aaa72427bca"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L17516)

  **Call shape [`glMultiTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L17516):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2xOES(input_texture input_s input_t)
  ```

  Source: [SDL_opengl_glext.h:5592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5592) · [LMX adapter: image.lm2:17508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17508) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa37bab347dad5ae).

  <a id="reading-method-capi_fa37bab347dad5ae"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L25135)

  **Call shape [`glMultiTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L25135):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord2xvOES(input_texture input_coords)
  ```

  Source: [SDL_opengl_glext.h:5593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5593) · [LMX adapter: image.lm2:25122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25122) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3a3d8fbce09e8ff).

  <a id="reading-method-capi_d3a3d8fbce09e8ff"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L12362)

  **Call shape [`glMultiTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L12362):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3bOES(input_texture input_s input_t input_r)
  ```

  Source: [SDL_opengl_glext.h:5382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5382) · [LMX adapter: image.lm2:12353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12353) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f356c97871fba3a9).

  <a id="reading-method-capi_f356c97871fba3a9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L24905)

  **Call shape [`glMultiTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L24905):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3bvOES(input_texture input_coords)
  ```

  Source: [SDL_opengl_glext.h:5383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5383) · [LMX adapter: image.lm2:24886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24886) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e81b6f3e9d324912).

  <a id="reading-method-capi_e81b6f3e9d324912"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L12555)

  **Call shape [`glMultiTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L12555):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3d(input_target input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:2759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2759) · [LMX adapter: image.lm2:12541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12541) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3044121bf182ff31).

  <a id="reading-method-capi_3044121bf182ff31"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3dARB`](../../docs/core_catalog/bindings/image.lm2#L12568)

  **Call shape [`glMultiTexCoord3dARB`](../../docs/core_catalog/bindings/image.lm2#L12568):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3dARB(input_target input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:2975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2975) · [LMX adapter: image.lm2:12541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12541) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b9f9e85bc6fe4b17).

  <a id="reading-method-capi_b9f9e85bc6fe4b17"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L25051)

  **Call shape [`glMultiTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L25051):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3dv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2761) · [LMX adapter: image.lm2:25005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25005) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6618875c69eb8e89).

  <a id="reading-method-capi_6618875c69eb8e89"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3dvARB`](../../docs/core_catalog/bindings/image.lm2#L25060)

  **Call shape [`glMultiTexCoord3dvARB`](../../docs/core_catalog/bindings/image.lm2#L25060):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3dvARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2976) · [LMX adapter: image.lm2:25005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25005) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eca29dac40af0e58).

  <a id="reading-method-capi_eca29dac40af0e58"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L17861)

  **Call shape [`glMultiTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L17861):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3f(input_target input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:2763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2763) · [LMX adapter: image.lm2:17847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17847) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_74f1af255008e5b5).

  <a id="reading-method-capi_74f1af255008e5b5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3fARB`](../../docs/core_catalog/bindings/image.lm2#L17874)

  **Call shape [`glMultiTexCoord3fARB`](../../docs/core_catalog/bindings/image.lm2#L17874):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3fARB(input_target input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:2977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2977) · [LMX adapter: image.lm2:17847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17847) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c35b4ad32bc2795).

  <a id="reading-method-capi_9c35b4ad32bc2795"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L25419)

  **Call shape [`glMultiTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L25419):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3fv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2765) · [LMX adapter: image.lm2:25373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25373) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d2eb2061be52c7d9).

  <a id="reading-method-capi_d2eb2061be52c7d9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3fvARB`](../../docs/core_catalog/bindings/image.lm2#L25428)

  **Call shape [`glMultiTexCoord3fvARB`](../../docs/core_catalog/bindings/image.lm2#L25428):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3fvARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2978) · [LMX adapter: image.lm2:25373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25373) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_12cf2cd3adbb66eb).

  <a id="reading-method-capi_12cf2cd3adbb66eb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L18070)

  **Call shape [`glMultiTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L18070):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3hNV(input_target input_s input_t input_r)
  ```

  Source: [SDL_opengl_glext.h:10609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10609) · [LMX adapter: image.lm2:18061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18061) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_89df083b4bacf2b3).

  <a id="reading-method-capi_89df083b4bacf2b3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L25470)

  **Call shape [`glMultiTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L25470):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3hvNV(input_target input_v)
  ```

  Source: [SDL_opengl_glext.h:10610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10610) · [LMX adapter: image.lm2:25451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25451) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73bbdd8c501a41c5).

  <a id="reading-method-capi_73bbdd8c501a41c5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L19002)

  **Call shape [`glMultiTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L19002):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3i(input_target input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:2767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2767) · [LMX adapter: image.lm2:18988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18988) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77341d54a7574c3b).

  <a id="reading-method-capi_77341d54a7574c3b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3iARB`](../../docs/core_catalog/bindings/image.lm2#L19015)

  **Call shape [`glMultiTexCoord3iARB`](../../docs/core_catalog/bindings/image.lm2#L19015):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3iARB(input_target input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2979) · [LMX adapter: image.lm2:18988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18988) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_262dc2dcaa95d7fb).

  <a id="reading-method-capi_262dc2dcaa95d7fb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L25638)

  **Call shape [`glMultiTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L25638):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3iv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2769) · [LMX adapter: image.lm2:25592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25592) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a4300f51375b7a8).

  <a id="reading-method-capi_5a4300f51375b7a8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3ivARB`](../../docs/core_catalog/bindings/image.lm2#L25647)

  **Call shape [`glMultiTexCoord3ivARB`](../../docs/core_catalog/bindings/image.lm2#L25647):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3ivARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2980) · [LMX adapter: image.lm2:25592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25592) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_00198742827d86c8).

  <a id="reading-method-capi_00198742827d86c8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L20611)

  **Call shape [`glMultiTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L20611):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3s(input_target input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2771) · [LMX adapter: image.lm2:20597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20597) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b9e6fed052a3c680).

  <a id="reading-method-capi_b9e6fed052a3c680"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3sARB`](../../docs/core_catalog/bindings/image.lm2#L20624)

  **Call shape [`glMultiTexCoord3sARB`](../../docs/core_catalog/bindings/image.lm2#L20624):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3sARB(input_target input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:2981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2981) · [LMX adapter: image.lm2:20597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20597) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_471d87ff97646478).

  <a id="reading-method-capi_471d87ff97646478"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L25794)

  **Call shape [`glMultiTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L25794):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3sv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2773) · [LMX adapter: image.lm2:25748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25748) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ace57743d33a5ed).

  <a id="reading-method-capi_4ace57743d33a5ed"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3svARB`](../../docs/core_catalog/bindings/image.lm2#L25803)

  **Call shape [`glMultiTexCoord3svARB`](../../docs/core_catalog/bindings/image.lm2#L25803):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3svARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2982) · [LMX adapter: image.lm2:25748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25748) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad8801e669cfa09d).

  <a id="reading-method-capi_ad8801e669cfa09d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L17530)

  **Call shape [`glMultiTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L17530):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3xOES(input_texture input_s input_t input_r)
  ```

  Source: [SDL_opengl_glext.h:5594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5594) · [LMX adapter: image.lm2:17521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17521) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_559f6fadd22c8517).

  <a id="reading-method-capi_559f6fadd22c8517"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L25141)

  **Call shape [`glMultiTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L25141):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord3xvOES(input_texture input_coords)
  ```

  Source: [SDL_opengl_glext.h:5595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5595) · [LMX adapter: image.lm2:25122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25122) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea7c637b290641af).

  <a id="reading-method-capi_ea7c637b290641af"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L12377)

  **Call shape [`glMultiTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L12377):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4bOES(input_texture input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl_glext.h:5384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5384) · [LMX adapter: image.lm2:12367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12367) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a22bc5482464732).

  <a id="reading-method-capi_3a22bc5482464732"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L24911)

  **Call shape [`glMultiTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L24911):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4bvOES(input_texture input_coords)
  ```

  Source: [SDL_opengl_glext.h:5385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5385) · [LMX adapter: image.lm2:24886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24886) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_373430fad436f370).

  <a id="reading-method-capi_373430fad436f370"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L12617)

  **Call shape [`glMultiTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L12617):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4d(input_target input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2775) · [LMX adapter: image.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12601) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc508c71983355bc).

  <a id="reading-method-capi_dc508c71983355bc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4dARB`](../../docs/core_catalog/bindings/image.lm2#L12632)

  **Call shape [`glMultiTexCoord4dARB`](../../docs/core_catalog/bindings/image.lm2#L12632):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4dARB(input_target input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:2983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2983) · [LMX adapter: image.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12601) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_10b28031612927b5).

  <a id="reading-method-capi_10b28031612927b5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L25069)

  **Call shape [`glMultiTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L25069):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4dv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2777) · [LMX adapter: image.lm2:25005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25005) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a31a938fac707fe).

  <a id="reading-method-capi_0a31a938fac707fe"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4dvARB`](../../docs/core_catalog/bindings/image.lm2#L25078)

  **Call shape [`glMultiTexCoord4dvARB`](../../docs/core_catalog/bindings/image.lm2#L25078):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4dvARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2984) · [LMX adapter: image.lm2:25005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25005) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ced73e4e2c174f6).

  <a id="reading-method-capi_4ced73e4e2c174f6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L17923)

  **Call shape [`glMultiTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L17923):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4f(input_target input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2779) · [LMX adapter: image.lm2:17907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17907) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d4c12460ddee078).

  <a id="reading-method-capi_8d4c12460ddee078"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4fARB`](../../docs/core_catalog/bindings/image.lm2#L17938)

  **Call shape [`glMultiTexCoord4fARB`](../../docs/core_catalog/bindings/image.lm2#L17938):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4fARB(input_target input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:2985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2985) · [LMX adapter: image.lm2:17907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17907) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_abf945e2f70d2ebd).

  <a id="reading-method-capi_abf945e2f70d2ebd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L25437)

  **Call shape [`glMultiTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L25437):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4fv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2781) · [LMX adapter: image.lm2:25373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25373) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d4d4e4378da4766f).

  <a id="reading-method-capi_d4d4e4378da4766f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4fvARB`](../../docs/core_catalog/bindings/image.lm2#L25446)

  **Call shape [`glMultiTexCoord4fvARB`](../../docs/core_catalog/bindings/image.lm2#L25446):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4fvARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2986) · [LMX adapter: image.lm2:25373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25373) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a84764e180262506).

  <a id="reading-method-capi_a84764e180262506"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L18085)

  **Call shape [`glMultiTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L18085):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4hNV(input_target input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl_glext.h:10611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10611) · [LMX adapter: image.lm2:18075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18075) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f692d6bdf7f12345).

  <a id="reading-method-capi_f692d6bdf7f12345"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L25476)

  **Call shape [`glMultiTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L25476):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4hvNV(input_target input_v)
  ```

  Source: [SDL_opengl_glext.h:10612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10612) · [LMX adapter: image.lm2:25451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25451) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ac97e6cceb74282).

  <a id="reading-method-capi_3ac97e6cceb74282"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L19065)

  **Call shape [`glMultiTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L19065):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4i(input_target input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2783) · [LMX adapter: image.lm2:19049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19049) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4cbdb25044fdac1a).

  <a id="reading-method-capi_4cbdb25044fdac1a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4iARB`](../../docs/core_catalog/bindings/image.lm2#L19080)

  **Call shape [`glMultiTexCoord4iARB`](../../docs/core_catalog/bindings/image.lm2#L19080):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4iARB(input_target input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:2987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2987) · [LMX adapter: image.lm2:19049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19049) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a586adb5aaa0d550).

  <a id="reading-method-capi_a586adb5aaa0d550"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L25656)

  **Call shape [`glMultiTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L25656):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4iv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2785) · [LMX adapter: image.lm2:25592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25592) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e07fe2f0862f4ca3).

  <a id="reading-method-capi_e07fe2f0862f4ca3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4ivARB`](../../docs/core_catalog/bindings/image.lm2#L25665)

  **Call shape [`glMultiTexCoord4ivARB`](../../docs/core_catalog/bindings/image.lm2#L25665):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4ivARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2988) · [LMX adapter: image.lm2:25592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25592) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5e124cc857bdca33).

  <a id="reading-method-capi_5e124cc857bdca33"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L20659)

  **Call shape [`glMultiTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L20659):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4s(input_target input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:2787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2787) · [LMX adapter: image.lm2:20643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20643) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0559c8c398a0074d).

  <a id="reading-method-capi_0559c8c398a0074d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4sARB`](../../docs/core_catalog/bindings/image.lm2#L20674)

  **Call shape [`glMultiTexCoord4sARB`](../../docs/core_catalog/bindings/image.lm2#L20674):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4sARB(input_target input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:2989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2989) · [LMX adapter: image.lm2:20643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20643) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7af7159e5e0d9f5e).

  <a id="reading-method-capi_7af7159e5e0d9f5e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L25812)

  **Call shape [`glMultiTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L25812):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4sv(input_target input_v)
  ```

  Source: [SDL_opengl.h:2789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2789) · [LMX adapter: image.lm2:25748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25748) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_96de3de7762e0fd0).

  <a id="reading-method-capi_96de3de7762e0fd0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4svARB`](../../docs/core_catalog/bindings/image.lm2#L25821)

  **Call shape [`glMultiTexCoord4svARB`](../../docs/core_catalog/bindings/image.lm2#L25821):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4svARB(input_target input_v)
  ```

  Source: [SDL_opengl.h:2990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2990) · [LMX adapter: image.lm2:25748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25748) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0cf347bb627135eb).

  <a id="reading-method-capi_0cf347bb627135eb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L17545)

  **Call shape [`glMultiTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L17545):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4xOES(input_texture input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl_glext.h:5547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5547) · [LMX adapter: image.lm2:17535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17535) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f15f769f1e65cba8).

  <a id="reading-method-capi_f15f769f1e65cba8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L25147)

  **Call shape [`glMultiTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L25147):**

  ```lm2
  image.gpu\sdl\glMultiTexCoord4xvOES(input_texture input_coords)
  ```

  Source: [SDL_opengl_glext.h:5596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5596) · [LMX adapter: image.lm2:25122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25122) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4dbcb8e99321d368).

  <a id="reading-method-capi_4dbcb8e99321d368"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L15384)

  **Call shape [`glMultiTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L15384):**

  ```lm2
  image.gpu\sdl\glMultiTexCoordP1ui(input_texture input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1910) · [LMX adapter: image.lm2:15376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15376) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a916483e5c16a199).

  <a id="reading-method-capi_a916483e5c16a199"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L17377)

  **Call shape [`glMultiTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L17377):**

  ```lm2
  image.gpu\sdl\glMultiTexCoordP1uiv(input_texture input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1911) · [LMX adapter: image.lm2:17369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17369) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28d02b13c977a735).

  <a id="reading-method-capi_28d02b13c977a735"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L15391)

  **Call shape [`glMultiTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L15391):**

  ```lm2
  image.gpu\sdl\glMultiTexCoordP2ui(input_texture input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1912) · [LMX adapter: image.lm2:15376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15376) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d0abc7567817697).

  <a id="reading-method-capi_2d0abc7567817697"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L17384)

  **Call shape [`glMultiTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L17384):**

  ```lm2
  image.gpu\sdl\glMultiTexCoordP2uiv(input_texture input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1913) · [LMX adapter: image.lm2:17369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17369) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2b8e02fc7d5d13b7).

  <a id="reading-method-capi_2b8e02fc7d5d13b7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L15398)

  **Call shape [`glMultiTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L15398):**

  ```lm2
  image.gpu\sdl\glMultiTexCoordP3ui(input_texture input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1914) · [LMX adapter: image.lm2:15376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15376) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c5e5a65a0dad1c2).

  <a id="reading-method-capi_8c5e5a65a0dad1c2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L17391)

  **Call shape [`glMultiTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L17391):**

  ```lm2
  image.gpu\sdl\glMultiTexCoordP3uiv(input_texture input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1915) · [LMX adapter: image.lm2:17369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17369) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d512c4dbc0c7454e).

  <a id="reading-method-capi_d512c4dbc0c7454e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L15405)

  **Call shape [`glMultiTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L15405):**

  ```lm2
  image.gpu\sdl\glMultiTexCoordP4ui(input_texture input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1916) · [LMX adapter: image.lm2:15376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15376) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd37e86fa980d25a).

  <a id="reading-method-capi_fd37e86fa980d25a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L17398)

  **Call shape [`glMultiTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L17398):**

  ```lm2
  image.gpu\sdl\glMultiTexCoordP4uiv(input_texture input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1917) · [LMX adapter: image.lm2:17369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17369) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f0ceee008d86885).

  <a id="reading-method-capi_7f0ceee008d86885"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L18816)

  **Call shape [`glMultiTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L18816):**

  ```lm2
  image.gpu\sdl\glMultiTexCoordPointerEXT(input_texunit input_size input_type input_stride input_pointer)
  ```

  Source: [SDL_opengl_glext.h:7393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7393) · [LMX adapter: image.lm2:18803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18803) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_359bf4a8685ac682).

  <a id="reading-method-capi_359bf4a8685ac682"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPassTexCoordATI`](../../docs/core_catalog/bindings/image.lm2#L40387)

  **Call shape [`glPassTexCoordATI`](../../docs/core_catalog/bindings/image.lm2#L40387):**

  ```lm2
  image.gpu\sdl\glPassTexCoordATI(input_dst input_coord input_swizzle)
  ```

  Source: [SDL_opengl_glext.h:6509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6509) · [LMX adapter: image.lm2:40379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40379) · [gl.xml:19997](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19997)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92c846bb0f05352e).

  <a id="reading-method-capi_92c846bb0f05352e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35265)

  **Call shape [`glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35265):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fSUN(input_rc input_s input_t input_r input_g input_b input_a input_nx input_ny input_nz input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13193) · [LMX adapter: image.lm2:35247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35247) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_efa166866a358435).

  <a id="reading-method-capi_efa166866a358435"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45824)

  **Call shape [`glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45824):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiTexCoord2fColor4fNormal3fVertex3fvSUN(input_rc input_tc input_c input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:13194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13194) · [LMX adapter: image.lm2:45814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45814) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ae2ba9fd72685f9).

  <a id="reading-method-capi_0ae2ba9fd72685f9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeuiTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35305)

  **Call shape [`glReplacementCodeuiTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35305):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiTexCoord2fNormal3fVertex3fSUN(input_rc input_s input_t input_nx input_ny input_nz input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13191) · [LMX adapter: image.lm2:35291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35291) · [gl.xml:22720](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22720)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5625ae68c9bee8eb).

  <a id="reading-method-capi_5625ae68c9bee8eb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeuiTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45851)

  **Call shape [`glReplacementCodeuiTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45851):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiTexCoord2fNormal3fVertex3fvSUN(input_rc input_tc input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:13192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13192) · [LMX adapter: image.lm2:45842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45842) · [gl.xml:22732](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22732)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4449bb7e5e6a6c84).

  <a id="reading-method-capi_4449bb7e5e6a6c84"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeuiTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35209)

  **Call shape [`glReplacementCodeuiTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L35209):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiTexCoord2fVertex3fSUN(input_rc input_s input_t input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13189) · [LMX adapter: image.lm2:35198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35198) · [gl.xml:22739](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22739)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_369fbd051cf0d51a).

  <a id="reading-method-capi_369fbd051cf0d51a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReplacementCodeuiTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45809)

  **Call shape [`glReplacementCodeuiTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45809):**

  ```lm2
  image.gpu\sdl\glReplacementCodeuiTexCoord2fVertex3fvSUN(input_rc input_tc input_v)
  ```

  Source: [SDL_opengl_glext.h:13190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13190) · [LMX adapter: image.lm2:45801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45801) · [gl.xml:22748](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22748)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7529e9849cbe5213).

  <a id="reading-method-capi_7529e9849cbe5213"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord1bOES`](../../docs/core_catalog/bindings/image.lm2#L4918)

  **Call shape [`glTexCoord1bOES`](../../docs/core_catalog/bindings/image.lm2#L4918):**

  ```lm2
  image.gpu\sdl\glTexCoord1bOES(input_s)
  ```

  Source: [SDL_opengl_glext.h:5386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5386) · [LMX adapter: image.lm2:4913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4913)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_caae2c2c7f3c807b).

  <a id="reading-method-capi_caae2c2c7f3c807b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord1bvOES`](../../docs/core_catalog/bindings/image.lm2#L46789)

  **Call shape [`glTexCoord1bvOES`](../../docs/core_catalog/bindings/image.lm2#L46789):**

  ```lm2
  image.gpu\sdl\glTexCoord1bvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5387) · [LMX adapter: image.lm2:46784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46784)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78aa5807c236c3b1).

  <a id="reading-method-capi_78aa5807c236c3b1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord1d`](../../docs/core_catalog/bindings/image.lm2#L5232)

  **Call shape [`glTexCoord1d`](../../docs/core_catalog/bindings/image.lm2#L5232):**

  ```lm2
  image.gpu\sdl\glTexCoord1d(input_s)
  ```

  <a id="worked-capi_c9dd30f84f3802fc"></a>
  **LMX example · `glTexCoord1d`**

  Count calls to `glTexCoord1d` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glTexCoord1d(s)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1075) · [LMX adapter: image.lm2:5226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5226) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9dd30f84f3802fc).

  <a id="reading-method-capi_c9dd30f84f3802fc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L47081)

  **Call shape [`glTexCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L47081):**

  ```lm2
  image.gpu\sdl\glTexCoord1dv(input_v)
  ```

  Source: [SDL_opengl.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1095) · [LMX adapter: image.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47039) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5977602c174cfa7).

  <a id="reading-method-capi_e5977602c174cfa7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord1f`](../../docs/core_catalog/bindings/image.lm2#L7134)

  **Call shape [`glTexCoord1f`](../../docs/core_catalog/bindings/image.lm2#L7134):**

  ```lm2
  image.gpu\sdl\glTexCoord1f(input_s)
  ```

  Source: [SDL_opengl.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1076) · [LMX adapter: image.lm2:7128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7128) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3bc97d5a6f52dbc).

  <a id="reading-method-capi_b3bc97d5a6f52dbc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L47534)

  **Call shape [`glTexCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L47534):**

  ```lm2
  image.gpu\sdl\glTexCoord1fv(input_v)
  ```

  Source: [SDL_opengl.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1096) · [LMX adapter: image.lm2:47492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47492) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11f94a5c9a678f9f).

  <a id="reading-method-capi_11f94a5c9a678f9f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord1hNV`](../../docs/core_catalog/bindings/image.lm2#L7533)

  **Call shape [`glTexCoord1hNV`](../../docs/core_catalog/bindings/image.lm2#L7533):**

  ```lm2
  image.gpu\sdl\glTexCoord1hNV(input_s)
  ```

  Source: [SDL_opengl_glext.h:10597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10597) · [LMX adapter: image.lm2:7528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7528)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1ccd3dc5f5b3af0).

  <a id="reading-method-capi_c1ccd3dc5f5b3af0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord1hvNV`](../../docs/core_catalog/bindings/image.lm2#L47618)

  **Call shape [`glTexCoord1hvNV`](../../docs/core_catalog/bindings/image.lm2#L47618):**

  ```lm2
  image.gpu\sdl\glTexCoord1hvNV(input_v)
  ```

  Source: [SDL_opengl_glext.h:10598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10598) · [LMX adapter: image.lm2:47593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47593)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d748c1e9c528e70).

  <a id="reading-method-capi_9d748c1e9c528e70"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord1i`](../../docs/core_catalog/bindings/image.lm2#L7925)

  **Call shape [`glTexCoord1i`](../../docs/core_catalog/bindings/image.lm2#L7925):**

  ```lm2
  image.gpu\sdl\glTexCoord1i(input_s)
  ```

  Source: [SDL_opengl.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1077) · [LMX adapter: image.lm2:7914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7914) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78277937fbac35af).

  <a id="reading-method-capi_78277937fbac35af"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord1iv`](../../docs/core_catalog/bindings/image.lm2#L47789)

  **Call shape [`glTexCoord1iv`](../../docs/core_catalog/bindings/image.lm2#L47789):**

  ```lm2
  image.gpu\sdl\glTexCoord1iv(input_v)
  ```

  Source: [SDL_opengl.h:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1097) · [LMX adapter: image.lm2:47747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47747) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe8b46897b59cc8a).

  <a id="reading-method-capi_fe8b46897b59cc8a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord1s`](../../docs/core_catalog/bindings/image.lm2#L8225)

  **Call shape [`glTexCoord1s`](../../docs/core_catalog/bindings/image.lm2#L8225):**

  ```lm2
  image.gpu\sdl\glTexCoord1s(input_s)
  ```

  Source: [SDL_opengl.h:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1078) · [LMX adapter: image.lm2:8219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8219) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11378276e088a36e).

  <a id="reading-method-capi_11378276e088a36e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord1sv`](../../docs/core_catalog/bindings/image.lm2#L47957)

  **Call shape [`glTexCoord1sv`](../../docs/core_catalog/bindings/image.lm2#L47957):**

  ```lm2
  image.gpu\sdl\glTexCoord1sv(input_v)
  ```

  Source: [SDL_opengl.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1098) · [LMX adapter: image.lm2:47915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47915) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed32032b28c43260).

  <a id="reading-method-capi_ed32032b28c43260"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L6535)

  **Call shape [`glTexCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L6535):**

  ```lm2
  image.gpu\sdl\glTexCoord1xOES(input_s)
  ```

  Source: [SDL_opengl_glext.h:5612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5612) · [LMX adapter: image.lm2:6530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6530)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8911dcb3e74780c7).

  <a id="reading-method-capi_8911dcb3e74780c7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L47184)

  **Call shape [`glTexCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L47184):**

  ```lm2
  image.gpu\sdl\glTexCoord1xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5613) · [LMX adapter: image.lm2:47145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47145)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a00c0e9746176263).

  <a id="reading-method-capi_a00c0e9746176263"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2bOES`](../../docs/core_catalog/bindings/image.lm2#L4928)

  **Call shape [`glTexCoord2bOES`](../../docs/core_catalog/bindings/image.lm2#L4928):**

  ```lm2
  image.gpu\sdl\glTexCoord2bOES(input_s input_t)
  ```

  Source: [SDL_opengl_glext.h:5388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5388) · [LMX adapter: image.lm2:4922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4922)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3201cbda89d22ce).

  <a id="reading-method-capi_f3201cbda89d22ce"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2bvOES`](../../docs/core_catalog/bindings/image.lm2#L46794)

  **Call shape [`glTexCoord2bvOES`](../../docs/core_catalog/bindings/image.lm2#L46794):**

  ```lm2
  image.gpu\sdl\glTexCoord2bvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5389) · [LMX adapter: image.lm2:46784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46784)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a54490fbfe0d69a).

  <a id="reading-method-capi_7a54490fbfe0d69a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2d`](../../docs/core_catalog/bindings/image.lm2#L5244)

  **Call shape [`glTexCoord2d`](../../docs/core_catalog/bindings/image.lm2#L5244):**

  ```lm2
  image.gpu\sdl\glTexCoord2d(input_s input_t)
  ```

  Source: [SDL_opengl.h:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1080) · [LMX adapter: image.lm2:5236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5236) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_025fea4a3a712c17).

  <a id="reading-method-capi_025fea4a3a712c17"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L47087)

  **Call shape [`glTexCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L47087):**

  ```lm2
  image.gpu\sdl\glTexCoord2dv(input_v)
  ```

  Source: [SDL_opengl.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1100) · [LMX adapter: image.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47039) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_94519a0e8989178e).

  <a id="reading-method-capi_94519a0e8989178e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L7155)

  **Call shape [`glTexCoord2f`](../../docs/core_catalog/bindings/image.lm2#L7155):**

  ```lm2
  image.gpu\sdl\glTexCoord2f(input_s input_t)
  ```

  Source: [SDL_opengl.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1081) · [LMX adapter: image.lm2:7147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7147) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_da391eb081125e0f).

  <a id="reading-method-capi_da391eb081125e0f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2fColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7201)

  **Call shape [`glTexCoord2fColor3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7201):**

  ```lm2
  image.gpu\sdl\glTexCoord2fColor3fVertex3fSUN(input_s input_t input_r input_g input_b input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13171) · [LMX adapter: image.lm2:7189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7189) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab3f8ae00e46c58b).

  <a id="reading-method-capi_ab3f8ae00e46c58b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2fColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47370)

  **Call shape [`glTexCoord2fColor3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47370):**

  ```lm2
  image.gpu\sdl\glTexCoord2fColor3fVertex3fvSUN(input_tc input_c input_v)
  ```

  Source: [SDL_opengl_glext.h:13172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13172) · [LMX adapter: image.lm2:47363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47363) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c701efaf888227bc).

  <a id="reading-method-capi_c701efaf888227bc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7124)

  **Call shape [`glTexCoord2fColor4fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7124):**

  ```lm2
  image.gpu\sdl\glTexCoord2fColor4fNormal3fVertex3fSUN(input_s input_t input_r input_g input_b input_a input_nx input_ny input_nz input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13175) · [LMX adapter: image.lm2:7108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7108) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2243baa02ca6c144).

  <a id="reading-method-capi_2243baa02ca6c144"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47351)

  **Call shape [`glTexCoord2fColor4fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47351):**

  ```lm2
  image.gpu\sdl\glTexCoord2fColor4fNormal3fVertex3fvSUN(input_tc input_c input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:13176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13176) · [LMX adapter: image.lm2:47343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47343) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b96a20db71c9c5b9).

  <a id="reading-method-capi_b96a20db71c9c5b9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2fColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L26093)

  **Call shape [`glTexCoord2fColor4ubVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L26093):**

  ```lm2
  image.gpu\sdl\glTexCoord2fColor4ubVertex3fSUN(input_s input_t input_r input_g input_b input_a input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13169) · [LMX adapter: image.lm2:26078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26078) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5281a5909fac2c37).

  <a id="reading-method-capi_5281a5909fac2c37"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2fColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45724)

  **Call shape [`glTexCoord2fColor4ubVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L45724):**

  ```lm2
  image.gpu\sdl\glTexCoord2fColor4ubVertex3fvSUN(input_tc input_c input_v)
  ```

  Source: [SDL_opengl_glext.h:13170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13170) · [LMX adapter: image.lm2:45715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45715) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9852c0f6ea50c34e).

  <a id="reading-method-capi_9852c0f6ea50c34e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7081)

  **Call shape [`glTexCoord2fNormal3fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7081):**

  ```lm2
  image.gpu\sdl\glTexCoord2fNormal3fVertex3fSUN(input_s input_t input_nx input_ny input_nz input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13173) · [LMX adapter: image.lm2:7069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7069)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6dceb86a38dd6bc).

  <a id="reading-method-capi_a6dceb86a38dd6bc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47381)

  **Call shape [`glTexCoord2fNormal3fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47381):**

  ```lm2
  image.gpu\sdl\glTexCoord2fNormal3fVertex3fvSUN(input_tc input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:13174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13174) · [LMX adapter: image.lm2:47374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47374) · [gl.xml:24089](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24089)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33cf9b553ae41312).

  <a id="reading-method-capi_33cf9b553ae41312"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7230)

  **Call shape [`glTexCoord2fVertex3fSUN`](../../docs/core_catalog/bindings/image.lm2#L7230):**

  ```lm2
  image.gpu\sdl\glTexCoord2fVertex3fSUN(input_s input_t input_x input_y input_z)
  ```

  Source: [SDL_opengl_glext.h:13165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13165) · [LMX adapter: image.lm2:7221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7221)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_227c8d6df9ea3b6d).

  <a id="reading-method-capi_227c8d6df9ea3b6d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47391)

  **Call shape [`glTexCoord2fVertex3fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47391):**

  ```lm2
  image.gpu\sdl\glTexCoord2fVertex3fvSUN(input_tc input_v)
  ```

  Source: [SDL_opengl_glext.h:13166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13166) · [LMX adapter: image.lm2:47385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47385) · [gl.xml:24103](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24103)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed94fe13f1f9fae3).

  <a id="reading-method-capi_ed94fe13f1f9fae3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L47540)

  **Call shape [`glTexCoord2fv`](../../docs/core_catalog/bindings/image.lm2#L47540):**

  ```lm2
  image.gpu\sdl\glTexCoord2fv(input_v)
  ```

  Source: [SDL_opengl.h:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1101) · [LMX adapter: image.lm2:47492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47492) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca345d9e74690176).

  <a id="reading-method-capi_ca345d9e74690176"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L7543)

  **Call shape [`glTexCoord2hNV`](../../docs/core_catalog/bindings/image.lm2#L7543):**

  ```lm2
  image.gpu\sdl\glTexCoord2hNV(input_s input_t)
  ```

  Source: [SDL_opengl_glext.h:10599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10599) · [LMX adapter: image.lm2:7537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7537)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23bcacc6d5897d19).

  <a id="reading-method-capi_23bcacc6d5897d19"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L47623)

  **Call shape [`glTexCoord2hvNV`](../../docs/core_catalog/bindings/image.lm2#L47623):**

  ```lm2
  image.gpu\sdl\glTexCoord2hvNV(input_v)
  ```

  Source: [SDL_opengl_glext.h:10600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10600) · [LMX adapter: image.lm2:47593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47593)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_89831dd9caceddba).

  <a id="reading-method-capi_89831dd9caceddba"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L7937)

  **Call shape [`glTexCoord2i`](../../docs/core_catalog/bindings/image.lm2#L7937):**

  ```lm2
  image.gpu\sdl\glTexCoord2i(input_s input_t)
  ```

  Source: [SDL_opengl.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1082) · [LMX adapter: image.lm2:7929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7929) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_22cc9ece256010d5).

  <a id="reading-method-capi_22cc9ece256010d5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L47795)

  **Call shape [`glTexCoord2iv`](../../docs/core_catalog/bindings/image.lm2#L47795):**

  ```lm2
  image.gpu\sdl\glTexCoord2iv(input_v)
  ```

  Source: [SDL_opengl.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1102) · [LMX adapter: image.lm2:47747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47747) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb024cf6a9f42673).

  <a id="reading-method-capi_fb024cf6a9f42673"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L8237)

  **Call shape [`glTexCoord2s`](../../docs/core_catalog/bindings/image.lm2#L8237):**

  ```lm2
  image.gpu\sdl\glTexCoord2s(input_s input_t)
  ```

  Source: [SDL_opengl.h:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1083) · [LMX adapter: image.lm2:8229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8229) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_883605b6d77afd86).

  <a id="reading-method-capi_883605b6d77afd86"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L47963)

  **Call shape [`glTexCoord2sv`](../../docs/core_catalog/bindings/image.lm2#L47963):**

  ```lm2
  image.gpu\sdl\glTexCoord2sv(input_v)
  ```

  Source: [SDL_opengl.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1103) · [LMX adapter: image.lm2:47915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47915) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d89eb2b067d0875f).

  <a id="reading-method-capi_d89eb2b067d0875f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L6554)

  **Call shape [`glTexCoord2xOES`](../../docs/core_catalog/bindings/image.lm2#L6554):**

  ```lm2
  image.gpu\sdl\glTexCoord2xOES(input_s input_t)
  ```

  Source: [SDL_opengl_glext.h:5614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5614) · [LMX adapter: image.lm2:6548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6548)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_101bf85dbffc0255).

  <a id="reading-method-capi_101bf85dbffc0255"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L47189)

  **Call shape [`glTexCoord2xvOES`](../../docs/core_catalog/bindings/image.lm2#L47189):**

  ```lm2
  image.gpu\sdl\glTexCoord2xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5615) · [LMX adapter: image.lm2:47145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47145)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ec4cb99488c41401).

  <a id="reading-method-capi_ec4cb99488c41401"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L4939)

  **Call shape [`glTexCoord3bOES`](../../docs/core_catalog/bindings/image.lm2#L4939):**

  ```lm2
  image.gpu\sdl\glTexCoord3bOES(input_s input_t input_r)
  ```

  Source: [SDL_opengl_glext.h:5390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5390) · [LMX adapter: image.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4932)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_354466c2d4283774).

  <a id="reading-method-capi_354466c2d4283774"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L46799)

  **Call shape [`glTexCoord3bvOES`](../../docs/core_catalog/bindings/image.lm2#L46799):**

  ```lm2
  image.gpu\sdl\glTexCoord3bvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5391) · [LMX adapter: image.lm2:46784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46784)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee9fd2638ec075e3).

  <a id="reading-method-capi_ee9fd2638ec075e3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L5258)

  **Call shape [`glTexCoord3d`](../../docs/core_catalog/bindings/image.lm2#L5258):**

  ```lm2
  image.gpu\sdl\glTexCoord3d(input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1085) · [LMX adapter: image.lm2:5248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5248) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c5ed0081a214e4e).

  <a id="reading-method-capi_6c5ed0081a214e4e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L47093)

  **Call shape [`glTexCoord3dv`](../../docs/core_catalog/bindings/image.lm2#L47093):**

  ```lm2
  image.gpu\sdl\glTexCoord3dv(input_v)
  ```

  Source: [SDL_opengl.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1105) · [LMX adapter: image.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47039) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32f553076ab66b95).

  <a id="reading-method-capi_32f553076ab66b95"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L7185)

  **Call shape [`glTexCoord3f`](../../docs/core_catalog/bindings/image.lm2#L7185):**

  ```lm2
  image.gpu\sdl\glTexCoord3f(input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1086) · [LMX adapter: image.lm2:7175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7175) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3ae6fb3221cb07f).

  <a id="reading-method-capi_f3ae6fb3221cb07f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L47546)

  **Call shape [`glTexCoord3fv`](../../docs/core_catalog/bindings/image.lm2#L47546):**

  ```lm2
  image.gpu\sdl\glTexCoord3fv(input_v)
  ```

  Source: [SDL_opengl.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1106) · [LMX adapter: image.lm2:47492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47492) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6848dd4985aeeaa).

  <a id="reading-method-capi_a6848dd4985aeeaa"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L7554)

  **Call shape [`glTexCoord3hNV`](../../docs/core_catalog/bindings/image.lm2#L7554):**

  ```lm2
  image.gpu\sdl\glTexCoord3hNV(input_s input_t input_r)
  ```

  Source: [SDL_opengl_glext.h:10601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10601) · [LMX adapter: image.lm2:7547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7547)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_29b1d945d285e5dd).

  <a id="reading-method-capi_29b1d945d285e5dd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L47628)

  **Call shape [`glTexCoord3hvNV`](../../docs/core_catalog/bindings/image.lm2#L47628):**

  ```lm2
  image.gpu\sdl\glTexCoord3hvNV(input_v)
  ```

  Source: [SDL_opengl_glext.h:10602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10602) · [LMX adapter: image.lm2:47593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47593)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7ac431143aa1f0c).

  <a id="reading-method-capi_f7ac431143aa1f0c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L7951)

  **Call shape [`glTexCoord3i`](../../docs/core_catalog/bindings/image.lm2#L7951):**

  ```lm2
  image.gpu\sdl\glTexCoord3i(input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1087) · [LMX adapter: image.lm2:7941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7941) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c4efa9f694dff25).

  <a id="reading-method-capi_3c4efa9f694dff25"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L47801)

  **Call shape [`glTexCoord3iv`](../../docs/core_catalog/bindings/image.lm2#L47801):**

  ```lm2
  image.gpu\sdl\glTexCoord3iv(input_v)
  ```

  Source: [SDL_opengl.h:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1107) · [LMX adapter: image.lm2:47747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47747) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f16a4d7a8be60638).

  <a id="reading-method-capi_f16a4d7a8be60638"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L8251)

  **Call shape [`glTexCoord3s`](../../docs/core_catalog/bindings/image.lm2#L8251):**

  ```lm2
  image.gpu\sdl\glTexCoord3s(input_s input_t input_r)
  ```

  Source: [SDL_opengl.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1088) · [LMX adapter: image.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8241) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19348523590a1645).

  <a id="reading-method-capi_19348523590a1645"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L47969)

  **Call shape [`glTexCoord3sv`](../../docs/core_catalog/bindings/image.lm2#L47969):**

  ```lm2
  image.gpu\sdl\glTexCoord3sv(input_v)
  ```

  Source: [SDL_opengl.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1108) · [LMX adapter: image.lm2:47915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47915) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_081abacb34de6814).

  <a id="reading-method-capi_081abacb34de6814"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L6565)

  **Call shape [`glTexCoord3xOES`](../../docs/core_catalog/bindings/image.lm2#L6565):**

  ```lm2
  image.gpu\sdl\glTexCoord3xOES(input_s input_t input_r)
  ```

  Source: [SDL_opengl_glext.h:5616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5616) · [LMX adapter: image.lm2:6558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6558)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad72431690868880).

  <a id="reading-method-capi_ad72431690868880"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47194)

  **Call shape [`glTexCoord3xvOES`](../../docs/core_catalog/bindings/image.lm2#L47194):**

  ```lm2
  image.gpu\sdl\glTexCoord3xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5617) · [LMX adapter: image.lm2:47145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47145)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_182254344440b7b2).

  <a id="reading-method-capi_182254344440b7b2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L4951)

  **Call shape [`glTexCoord4bOES`](../../docs/core_catalog/bindings/image.lm2#L4951):**

  ```lm2
  image.gpu\sdl\glTexCoord4bOES(input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl_glext.h:5392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5392) · [LMX adapter: image.lm2:4943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4943)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f0f1febe07c8d575).

  <a id="reading-method-capi_f0f1febe07c8d575"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L46804)

  **Call shape [`glTexCoord4bvOES`](../../docs/core_catalog/bindings/image.lm2#L46804):**

  ```lm2
  image.gpu\sdl\glTexCoord4bvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5393) · [LMX adapter: image.lm2:46784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46784)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cdedb01c3279fcae).

  <a id="reading-method-capi_cdedb01c3279fcae"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L5274)

  **Call shape [`glTexCoord4d`](../../docs/core_catalog/bindings/image.lm2#L5274):**

  ```lm2
  image.gpu\sdl\glTexCoord4d(input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1090) · [LMX adapter: image.lm2:5262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5262) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_788e4d9d71d5650d).

  <a id="reading-method-capi_788e4d9d71d5650d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L47099)

  **Call shape [`glTexCoord4dv`](../../docs/core_catalog/bindings/image.lm2#L47099):**

  ```lm2
  image.gpu\sdl\glTexCoord4dv(input_v)
  ```

  Source: [SDL_opengl.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1110) · [LMX adapter: image.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47039) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7bfb6411866442f9).

  <a id="reading-method-capi_7bfb6411866442f9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L7217)

  **Call shape [`glTexCoord4f`](../../docs/core_catalog/bindings/image.lm2#L7217):**

  ```lm2
  image.gpu\sdl\glTexCoord4f(input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1091) · [LMX adapter: image.lm2:7205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7205) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f5df7e811300eda7).

  <a id="reading-method-capi_f5df7e811300eda7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord4fColor4fNormal3fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L7104)

  **Call shape [`glTexCoord4fColor4fNormal3fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L7104):**

  ```lm2
  image.gpu\sdl\glTexCoord4fColor4fNormal3fVertex4fSUN(input_s input_t input_p input_q input_r input_g input_b input_a input_nx input_ny input_nz input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:13177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13177) · [LMX adapter: image.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7085) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7938fe1e00f1913f).

  <a id="reading-method-capi_7938fe1e00f1913f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord4fColor4fNormal3fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47359)

  **Call shape [`glTexCoord4fColor4fNormal3fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47359):**

  ```lm2
  image.gpu\sdl\glTexCoord4fColor4fNormal3fVertex4fvSUN(input_tc input_c input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:13178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13178) · [LMX adapter: image.lm2:47343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47343) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c84b349ac7bcf92).

  <a id="reading-method-capi_4c84b349ac7bcf92"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord4fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L7171)

  **Call shape [`glTexCoord4fVertex4fSUN`](../../docs/core_catalog/bindings/image.lm2#L7171):**

  ```lm2
  image.gpu\sdl\glTexCoord4fVertex4fSUN(input_s input_t input_p input_q input_x input_y input_z input_w)
  ```

  Source: [SDL_opengl_glext.h:13167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13167) · [LMX adapter: image.lm2:7159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7159) · [gl.xml:24292](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24292)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_066e07a6379561ab).

  <a id="reading-method-capi_066e07a6379561ab"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord4fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47397)

  **Call shape [`glTexCoord4fVertex4fvSUN`](../../docs/core_catalog/bindings/image.lm2#L47397):**

  ```lm2
  image.gpu\sdl\glTexCoord4fVertex4fvSUN(input_tc input_v)
  ```

  Source: [SDL_opengl_glext.h:13168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13168) · [LMX adapter: image.lm2:47385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47385) · [gl.xml:24303](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24303)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1172e46b79b62729).

  <a id="reading-method-capi_1172e46b79b62729"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L47552)

  **Call shape [`glTexCoord4fv`](../../docs/core_catalog/bindings/image.lm2#L47552):**

  ```lm2
  image.gpu\sdl\glTexCoord4fv(input_v)
  ```

  Source: [SDL_opengl.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1111) · [LMX adapter: image.lm2:47492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47492) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f293756f84c058c).

  <a id="reading-method-capi_2f293756f84c058c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L7566)

  **Call shape [`glTexCoord4hNV`](../../docs/core_catalog/bindings/image.lm2#L7566):**

  ```lm2
  image.gpu\sdl\glTexCoord4hNV(input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl_glext.h:10603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10603) · [LMX adapter: image.lm2:7558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7558)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71491e66aa5d0a58).

  <a id="reading-method-capi_71491e66aa5d0a58"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L47633)

  **Call shape [`glTexCoord4hvNV`](../../docs/core_catalog/bindings/image.lm2#L47633):**

  ```lm2
  image.gpu\sdl\glTexCoord4hvNV(input_v)
  ```

  Source: [SDL_opengl_glext.h:10604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10604) · [LMX adapter: image.lm2:47593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47593)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_764e3cb1bd87677f).

  <a id="reading-method-capi_764e3cb1bd87677f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L7967)

  **Call shape [`glTexCoord4i`](../../docs/core_catalog/bindings/image.lm2#L7967):**

  ```lm2
  image.gpu\sdl\glTexCoord4i(input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1092) · [LMX adapter: image.lm2:7955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7955) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b781ada12008e91).

  <a id="reading-method-capi_3b781ada12008e91"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L47807)

  **Call shape [`glTexCoord4iv`](../../docs/core_catalog/bindings/image.lm2#L47807):**

  ```lm2
  image.gpu\sdl\glTexCoord4iv(input_v)
  ```

  Source: [SDL_opengl.h:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1112) · [LMX adapter: image.lm2:47747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47747) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32effadda6f6bf87).

  <a id="reading-method-capi_32effadda6f6bf87"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L8267)

  **Call shape [`glTexCoord4s`](../../docs/core_catalog/bindings/image.lm2#L8267):**

  ```lm2
  image.gpu\sdl\glTexCoord4s(input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1093) · [LMX adapter: image.lm2:8255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8255) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e73931b6d5cbb44).

  <a id="reading-method-capi_4e73931b6d5cbb44"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L47975)

  **Call shape [`glTexCoord4sv`](../../docs/core_catalog/bindings/image.lm2#L47975):**

  ```lm2
  image.gpu\sdl\glTexCoord4sv(input_v)
  ```

  Source: [SDL_opengl.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1113) · [LMX adapter: image.lm2:47915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47915) · [glTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9dc7c1392f79f69f).

  <a id="reading-method-capi_9dc7c1392f79f69f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L6577)

  **Call shape [`glTexCoord4xOES`](../../docs/core_catalog/bindings/image.lm2#L6577):**

  ```lm2
  image.gpu\sdl\glTexCoord4xOES(input_s input_t input_r input_q)
  ```

  Source: [SDL_opengl_glext.h:5618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5618) · [LMX adapter: image.lm2:6569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6569)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3046765843728de).

  <a id="reading-method-capi_a3046765843728de"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L47199)

  **Call shape [`glTexCoord4xvOES`](../../docs/core_catalog/bindings/image.lm2#L47199):**

  ```lm2
  image.gpu\sdl\glTexCoord4xvOES(input_coords)
  ```

  Source: [SDL_opengl_glext.h:5619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5619) · [LMX adapter: image.lm2:47145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47145)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b42defe9d3af586).

  <a id="reading-method-capi_3b42defe9d3af586"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoordFormatNV`](../../docs/core_catalog/bindings/image.lm2#L26434)

  **Call shape [`glTexCoordFormatNV`](../../docs/core_catalog/bindings/image.lm2#L26434):**

  ```lm2
  image.gpu\sdl\glTexCoordFormatNV(input_size input_type input_stride)
  ```

  Source: [SDL_opengl_glext.h:11922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11922) · [LMX adapter: image.lm2:26411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26411) · [gl.xml:24363](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24363)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f8fddf68fb03fd0e).

  <a id="reading-method-capi_f8fddf68fb03fd0e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L22580)

  **Call shape [`glTexCoordP1ui`](../../docs/core_catalog/bindings/image.lm2#L22580):**

  ```lm2
  image.gpu\sdl\glTexCoordP1ui(input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1902) · [LMX adapter: image.lm2:22567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22567) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c1e059ecefc75dc).

  <a id="reading-method-capi_7c1e059ecefc75dc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L25952)

  **Call shape [`glTexCoordP1uiv`](../../docs/core_catalog/bindings/image.lm2#L25952):**

  ```lm2
  image.gpu\sdl\glTexCoordP1uiv(input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1903) · [LMX adapter: image.lm2:25939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25939) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a5e45a445b615665).

  <a id="reading-method-capi_a5e45a445b615665"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L22586)

  **Call shape [`glTexCoordP2ui`](../../docs/core_catalog/bindings/image.lm2#L22586):**

  ```lm2
  image.gpu\sdl\glTexCoordP2ui(input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1904) · [LMX adapter: image.lm2:22567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22567) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca097969e67209c6).

  <a id="reading-method-capi_ca097969e67209c6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L25958)

  **Call shape [`glTexCoordP2uiv`](../../docs/core_catalog/bindings/image.lm2#L25958):**

  ```lm2
  image.gpu\sdl\glTexCoordP2uiv(input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1905) · [LMX adapter: image.lm2:25939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25939) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71d90f370dc98990).

  <a id="reading-method-capi_71d90f370dc98990"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L22592)

  **Call shape [`glTexCoordP3ui`](../../docs/core_catalog/bindings/image.lm2#L22592):**

  ```lm2
  image.gpu\sdl\glTexCoordP3ui(input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1906) · [LMX adapter: image.lm2:22567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22567) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_557c28dfc1242d80).

  <a id="reading-method-capi_557c28dfc1242d80"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L25964)

  **Call shape [`glTexCoordP3uiv`](../../docs/core_catalog/bindings/image.lm2#L25964):**

  ```lm2
  image.gpu\sdl\glTexCoordP3uiv(input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1907) · [LMX adapter: image.lm2:25939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25939) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c1d4ba0ef69ece7).

  <a id="reading-method-capi_3c1d4ba0ef69ece7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L22598)

  **Call shape [`glTexCoordP4ui`](../../docs/core_catalog/bindings/image.lm2#L22598):**

  ```lm2
  image.gpu\sdl\glTexCoordP4ui(input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1908) · [LMX adapter: image.lm2:22567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22567) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_52d875dafe8dd0d3).

  <a id="reading-method-capi_52d875dafe8dd0d3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L25970)

  **Call shape [`glTexCoordP4uiv`](../../docs/core_catalog/bindings/image.lm2#L25970):**

  ```lm2
  image.gpu\sdl\glTexCoordP4uiv(input_type input_coords)
  ```

  Source: [SDL_opengl_glext.h:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1909) · [LMX adapter: image.lm2:25939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25939) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_462a6dd39a7e732c).

  <a id="reading-method-capi_462a6dd39a7e732c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L26564)

  **Call shape [`glTexCoordPointer`](../../docs/core_catalog/bindings/image.lm2#L26564):**

  ```lm2
  image.gpu\sdl\glTexCoordPointer(input_size input_type input_stride input_ptr)
  ```

  Source: [SDL_opengl.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1175) · [LMX adapter: image.lm2:26537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26537) · [glTexCoordPointer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexCoordPointer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54f3ac2561559cf1).

  <a id="reading-method-capi_54f3ac2561559cf1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26467)

  **Call shape [`glTexCoordPointerEXT`](../../docs/core_catalog/bindings/image.lm2#L26467):**

  ```lm2
  image.gpu\sdl\glTexCoordPointerEXT(input_size input_type input_stride input_count input_pointer)
  ```

  Source: [SDL_opengl_glext.h:9083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9083) · [LMX adapter: image.lm2:26446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26446) · [gl.xml:24416](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24416)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_294568361e48371b).

  <a id="reading-method-capi_294568361e48371b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26397)

  **Call shape [`glTexCoordPointerListIBM`](../../docs/core_catalog/bindings/image.lm2#L26397):**

  ```lm2
  image.gpu\sdl\glTexCoordPointerListIBM(input_size input_type input_stride input_pointer input_ptrstride)
  ```

  Source: [SDL_opengl_glext.h:9526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9526) · [LMX adapter: image.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26366) · [gl.xml:24424](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24424)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2047797bb87904d6).

  <a id="reading-method-capi_2047797bb87904d6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexCoordPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L26597)

  **Call shape [`glTexCoordPointervINTEL`](../../docs/core_catalog/bindings/image.lm2#L26597):**

  ```lm2
  image.gpu\sdl\glTexCoordPointervINTEL(input_size input_type input_pointer)
  ```

  Source: [SDL_opengl_glext.h:9609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9609) · [LMX adapter: image.lm2:26581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26581) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9927166e6c172651).

  <a id="reading-method-capi_9927166e6c172651"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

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

- [`image.gpu\glMultiTexEnvfEXT`](../../docs/core_catalog/bindings/image.lm2#L12945)

  **Call shape [`glMultiTexEnvfEXT`](../../docs/core_catalog/bindings/image.lm2#L12945):**

  ```lm2
  image.gpu\sdl\glMultiTexEnvfEXT(input_texunit input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7394) · [LMX adapter: image.lm2:12936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12936) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_693cbc107edb33c6).

  <a id="reading-method-capi_693cbc107edb33c6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13691)

  **Call shape [`glMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/image.lm2#L13691):**

  ```lm2
  image.gpu\sdl\glMultiTexEnvfvEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7395) · [LMX adapter: image.lm2:13682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13682) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f581126dfe74ae3).

  <a id="reading-method-capi_9f581126dfe74ae3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexEnviEXT`](../../docs/core_catalog/bindings/image.lm2#L12980)

  **Call shape [`glMultiTexEnviEXT`](../../docs/core_catalog/bindings/image.lm2#L12980):**

  ```lm2
  image.gpu\sdl\glMultiTexEnviEXT(input_texunit input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7396) · [LMX adapter: image.lm2:12971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12971) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f871c26c99ae455).

  <a id="reading-method-capi_9f871c26c99ae455"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiTexEnvivEXT`](../../docs/core_catalog/bindings/image.lm2#L13726)

  **Call shape [`glMultiTexEnvivEXT`](../../docs/core_catalog/bindings/image.lm2#L13726):**

  ```lm2
  image.gpu\sdl\glMultiTexEnvivEXT(input_texunit input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7397) · [LMX adapter: image.lm2:13717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13717) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6225074f9acdcb18).

  <a id="reading-method-capi_6225074f9acdcb18"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPrioritizeTextures`](../../docs/core_catalog/bindings/image.lm2#L29623)

  **Call shape [`glPrioritizeTextures`](../../docs/core_catalog/bindings/image.lm2#L29623):**

  ```lm2
  image.gpu\sdl\glPrioritizeTextures(input_n input_textures input_priorities)
  ```

  Source: [SDL_opengl.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1352) · [LMX adapter: image.lm2:29613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29613) · [glPrioritizeTextures.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPrioritizeTextures.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_419a705cf2fa5b2c).

  <a id="reading-method-capi_419a705cf2fa5b2c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPrioritizeTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L29609)

  **Call shape [`glPrioritizeTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L29609):**

  ```lm2
  image.gpu\sdl\glPrioritizeTexturesEXT(input_n input_textures input_priorities)
  ```

  Source: [SDL_opengl_glext.h:8865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8865) · [LMX adapter: image.lm2:29599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29599) · [glPrioritizeTextures.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPrioritizeTextures.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3737182e00aa17b6).

  <a id="reading-method-capi_3737182e00aa17b6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPrioritizeTexturesxOES`](../../docs/core_catalog/bindings/image.lm2#L29637)

  **Call shape [`glPrioritizeTexturesxOES`](../../docs/core_catalog/bindings/image.lm2#L29637):**

  ```lm2
  image.gpu\sdl\glPrioritizeTexturesxOES(input_n input_textures input_priorities)
  ```

  Source: [SDL_opengl_glext.h:5603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5603) · [LMX adapter: image.lm2:29628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29628) · [gl.xml:20654](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20654)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_defd266a66d437c9).

  <a id="reading-method-capi_defd266a66d437c9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L21919)

  **Call shape [`glSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L21919):**

  ```lm2
  image.gpu\sdl\glSharpenTexFuncSGIS(input_target input_n input_points)
  ```

  Source: [SDL_opengl_glext.h:12481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12481) · [LMX adapter: image.lm2:21903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21903) · [gl.xml:23523](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23523)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3faef8b2329dec4).

  <a id="reading-method-capi_c3faef8b2329dec4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexEnvf`](../../docs/core_catalog/bindings/image.lm2#L13931)

  **Call shape [`glTexEnvf`](../../docs/core_catalog/bindings/image.lm2#L13931):**

  ```lm2
  image.gpu\sdl\glTexEnvf(input_target input_pname input_param)
  ```

  Source: [SDL_opengl.h:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1298) · [LMX adapter: image.lm2:13918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13918) · [glTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexEnv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_63a85b311b951b11).

  <a id="reading-method-capi_63a85b311b951b11"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexEnvfv`](../../docs/core_catalog/bindings/image.lm2#L17073)

  **Call shape [`glTexEnvfv`](../../docs/core_catalog/bindings/image.lm2#L17073):**

  ```lm2
  image.gpu\sdl\glTexEnvfv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1301) · [LMX adapter: image.lm2:17041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17041) · [glTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexEnv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f1fd513832531a59).

  <a id="reading-method-capi_f1fd513832531a59"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexEnvi`](../../docs/core_catalog/bindings/image.lm2#L14107)

  **Call shape [`glTexEnvi`](../../docs/core_catalog/bindings/image.lm2#L14107):**

  ```lm2
  image.gpu\sdl\glTexEnvi(input_target input_pname input_param)
  ```

  Source: [SDL_opengl.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1299) · [LMX adapter: image.lm2:14094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14094) · [glTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexEnv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d9b21bad33feb61).

  <a id="reading-method-capi_1d9b21bad33feb61"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexEnviv`](../../docs/core_catalog/bindings/image.lm2#L17274)

  **Call shape [`glTexEnviv`](../../docs/core_catalog/bindings/image.lm2#L17274):**

  ```lm2
  image.gpu\sdl\glTexEnviv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1302) · [LMX adapter: image.lm2:17242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17242) · [glTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glTexEnv.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9dfbb02deaddcbe8).

  <a id="reading-method-capi_9dfbb02deaddcbe8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexEnvxOES`](../../docs/core_catalog/bindings/image.lm2#L13819)

  **Call shape [`glTexEnvxOES`](../../docs/core_catalog/bindings/image.lm2#L13819):**

  ```lm2
  image.gpu\sdl\glTexEnvxOES(input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5555) · [LMX adapter: image.lm2:13804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13804) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f4c10751d1472199).

  <a id="reading-method-capi_f4c10751d1472199"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexEnvxvOES`](../../docs/core_catalog/bindings/image.lm2#L16898)

  **Call shape [`glTexEnvxvOES`](../../docs/core_catalog/bindings/image.lm2#L16898):**

  ```lm2
  image.gpu\sdl\glTexEnvxvOES(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5556) · [LMX adapter: image.lm2:16883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16883) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4fd8b432dd08312e).

  <a id="reading-method-capi_4fd8b432dd08312e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTextureColorMaskSGIS`](../../docs/core_catalog/bindings/image.lm2#L4807)

  **Call shape [`glTextureColorMaskSGIS`](../../docs/core_catalog/bindings/image.lm2#L4807):**

  ```lm2
  image.gpu\sdl\glTextureColorMaskSGIS(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl_glext.h:12516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12516) · [LMX adapter: image.lm2:4799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4799)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9afd767ce62d8e5).

  <a id="reading-method-capi_c9afd767ce62d8e5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTextureLightEXT`](../../docs/core_catalog/bindings/image.lm2#L5946)

  **Call shape [`glTextureLightEXT`](../../docs/core_catalog/bindings/image.lm2#L5946):**

  ```lm2
  image.gpu\sdl\glTextureLightEXT(input_pname)
  ```

  <a id="worked-capi_12b1b289fce08536"></a>
  **LMX example · `glTextureLightEXT`**

  Count calls to `glTextureLightEXT` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glTextureLightEXT(pname)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:8036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8036) · [LMX adapter: image.lm2:5941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5941)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_12b1b289fce08536).

  <a id="reading-method-capi_12b1b289fce08536"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTextureMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L5552)

  **Call shape [`glTextureMaterialEXT`](../../docs/core_catalog/bindings/image.lm2#L5552):**

  ```lm2
  image.gpu\sdl\glTextureMaterialEXT(input_face input_mode)
  ```

  Source: [SDL_opengl_glext.h:8037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8037) · [LMX adapter: image.lm2:5534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5534) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d94da8ff031de45).

  <a id="reading-method-capi_6d94da8ff031de45"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTextureNormalEXT`](../../docs/core_catalog/bindings/image.lm2#L5783)

  **Call shape [`glTextureNormalEXT`](../../docs/core_catalog/bindings/image.lm2#L5783):**

  ```lm2
  image.gpu\sdl\glTextureNormalEXT(input_mode)
  ```

  Source: [SDL_opengl_glext.h:8875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8875) · [LMX adapter: image.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5727) · [gl.xml:25292](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25292)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e6783ae0d122eb03).

  <a id="reading-method-capi_e6783ae0d122eb03"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-textures-view"></a>
### Views and memory placement

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `texture`, `target` | Texture, sampler or their arrays; unit/texunit selects a texture unit, and first selects the first slot for a multi-object binding. |
| `internalformat` | Storage format and transferred component type. internalformat describes GPU storage; format/type describes transferred data. |
| `buffer`, `memory`, `offset`, `size` | Buffer/memory object, byte offset/range length; pointer is an external-memory address. |
| `level`, `layer`, `xoffset`, `yoffset`, `zoffset`, `width`, `height`, `depth`, `commit` | Sparse-texture region and whether its pages are committed or released. |

- [`image.gpu\glTexAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L23357)

  **Call shape [`glTexAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L23357):**

  ```lm2
  image.gpu\sdl\glTexAttachMemoryNV(input_target input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:10673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10673) · [LMX adapter: image.lm2:23341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23341) · [gl.xml:23859](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23859)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e00e40b61d67390).

  <a id="reading-method-capi_4e00e40b61d67390"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexBuffer`](../../docs/core_catalog/bindings/image.lm2#L15343)

  **Call shape [`glTexBuffer`](../../docs/core_catalog/bindings/image.lm2#L15343):**

  ```lm2
  image.gpu\sdl\glTexBuffer(input_target input_internalformat input_buffer)
  ```

  <a id="worked-capi_ae6da99d240e383e"></a>
  **LMX example · `glTexBuffer`**

  Count calls to `glTexBuffer` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glTexBuffer(target internalformat buffer)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:1667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1667) · [LMX adapter: image.lm2:15334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15334) · [glTexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae6da99d240e383e).

  <a id="reading-method-capi_ae6da99d240e383e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexBufferARB`](../../docs/core_catalog/bindings/image.lm2#L15351)

  **Call shape [`glTexBufferARB`](../../docs/core_catalog/bindings/image.lm2#L15351):**

  ```lm2
  image.gpu\sdl\glTexBufferARB(input_target input_internalformat input_buffer)
  ```

  Source: [SDL_opengl_glext.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4641) · [LMX adapter: image.lm2:15334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15334) · [glTexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_99be46fab6a9f73f).

  <a id="reading-method-capi_99be46fab6a9f73f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L15359)

  **Call shape [`glTexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L15359):**

  ```lm2
  image.gpu\sdl\glTexBufferEXT(input_target input_internalformat input_buffer)
  ```

  Source: [SDL_opengl_glext.h:8676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8676) · [LMX adapter: image.lm2:15334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15334) · [glTexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bbcf3fcd52458039).

  <a id="reading-method-capi_bbcf3fcd52458039"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexBufferOES`](../../docs/core_catalog/bindings/image.lm2#L15372)

  **Call shape [`glTexBufferOES`](../../docs/core_catalog/bindings/image.lm2#L15372):**

  ```lm2
  image.gpu\sdl\glTexBufferOES(input_target input_internalformat input_buffer)
  ```

  Source: [SDL_opengles2_gl2ext.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-640) · [LMX adapter: image.lm2:15363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15363) · [glTexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2464cf8570a31a38).

  <a id="reading-method-capi_2464cf8570a31a38"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexBufferRange`](../../docs/core_catalog/bindings/image.lm2#L15679)

  **Call shape [`glTexBufferRange`](../../docs/core_catalog/bindings/image.lm2#L15679):**

  ```lm2
  image.gpu\sdl\glTexBufferRange(input_target input_internalformat input_buffer input_offset input_size)
  ```

  Source: [SDL_opengl_glext.h:2792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2792) · [LMX adapter: image.lm2:15666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15666) · [glTexBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBufferRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_83d8327f0b6f2f38).

  <a id="reading-method-capi_83d8327f0b6f2f38"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L15696)

  **Call shape [`glTexBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L15696):**

  ```lm2
  image.gpu\sdl\glTexBufferRangeEXT(input_target input_internalformat input_buffer input_offset input_size)
  ```

  Source: [SDL_opengles2_gl2ext.h:2144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2144) · [LMX adapter: image.lm2:15683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15683) · [glTexBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBufferRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3230678b8f666c59).

  <a id="reading-method-capi_3230678b8f666c59"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexBufferRangeOES`](../../docs/core_catalog/bindings/image.lm2#L15706)

  **Call shape [`glTexBufferRangeOES`](../../docs/core_catalog/bindings/image.lm2#L15706):**

  ```lm2
  image.gpu\sdl\glTexBufferRangeOES(input_target input_internalformat input_buffer input_offset input_size)
  ```

  Source: [SDL_opengles2_gl2ext.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-641) · [LMX adapter: image.lm2:15683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15683) · [glTexBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBufferRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e67d38843023f644).

  <a id="reading-method-capi_e67d38843023f644"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L19305)

  **Call shape [`glTexPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L19305):**

  ```lm2
  image.gpu\sdl\glTexPageCommitmentARB(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_commit)
  ```

  Source: [SDL_opengl_glext.h:4595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4595) · [LMX adapter: image.lm2:19289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19289) · [gl.xml:24721](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24721)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6890ea4727e780fc).

  <a id="reading-method-capi_6890ea4727e780fc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexPageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L19325)

  **Call shape [`glTexPageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L19325):**

  ```lm2
  image.gpu\sdl\glTexPageCommitmentEXT(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_commit)
  ```

  Source: [SDL_opengles2_gl2ext.h:2037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2037) · [LMX adapter: image.lm2:19309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19309) · [gl.xml:24733](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24733)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49f8d142de4b5cde).

  <a id="reading-method-capi_49f8d142de4b5cde"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L19221)

  **Call shape [`glTexPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L19221):**

  ```lm2
  image.gpu\sdl\glTexPageCommitmentMemNV(input_target input_layer input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_memory input_offset input_commit)
  ```

  Source: [SDL_opengl_glext.h:10688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10688) · [LMX adapter: image.lm2:19200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19200) · [gl.xml:24746](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L24746)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e9a56e84e3d284d).

  <a id="reading-method-capi_6e9a56e84e3d284d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTextureAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L41493)

  **Call shape [`glTextureAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L41493):**

  ```lm2
  image.gpu\sdl\glTextureAttachMemoryNV(input_texture input_memory input_offset)
  ```

  Source: [SDL_opengl_glext.h:10675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10675) · [LMX adapter: image.lm2:41485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41485) · [gl.xml:25138](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25138)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a08cae8686404cd).

  <a id="reading-method-capi_1a08cae8686404cd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTextureBuffer`](../../docs/core_catalog/bindings/image.lm2#L32642)

  **Call shape [`glTextureBuffer`](../../docs/core_catalog/bindings/image.lm2#L32642):**

  ```lm2
  image.gpu\sdl\glTextureBuffer(input_texture input_internalformat input_buffer)
  ```

  Source: [SDL_opengl_glext.h:3062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3062) · [LMX adapter: image.lm2:32633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32633) · [glTexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glTexBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a352a1e41192642).

  <a id="reading-method-capi_5a352a1e41192642"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTextureBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L31147)

  **Call shape [`glTextureBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L31147):**

  ```lm2
  image.gpu\sdl\glTextureBufferEXT(input_texture input_target input_internalformat input_buffer)
  ```

  Source: [SDL_opengl_glext.h:7489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7489) · [LMX adapter: image.lm2:31137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31137) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb605ad52aaeabd2).

  <a id="reading-method-capi_cb605ad52aaeabd2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTextureBufferRange`](../../docs/core_catalog/bindings/image.lm2#L32888)

  **Call shape [`glTextureBufferRange`](../../docs/core_catalog/bindings/image.lm2#L32888):**

  ```lm2
  image.gpu\sdl\glTextureBufferRange(input_texture input_internalformat input_buffer input_offset input_size)
  ```

  Source: [SDL_opengl_glext.h:3063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3063) · [LMX adapter: image.lm2:32875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32875) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1456d801956b84ac).

  <a id="reading-method-capi_1456d801956b84ac"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTextureBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L31210)

  **Call shape [`glTextureBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L31210):**

  ```lm2
  image.gpu\sdl\glTextureBufferRangeEXT(input_texture input_target input_internalformat input_buffer input_offset input_size)
  ```

  Source: [SDL_opengl_glext.h:7595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7595) · [LMX adapter: image.lm2:31196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31196) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_489bab85539d7e00).

  <a id="reading-method-capi_489bab85539d7e00"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexturePageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L36520)

  **Call shape [`glTexturePageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L36520):**

  ```lm2
  image.gpu\sdl\glTexturePageCommitmentEXT(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_commit)
  ```

  Source: [SDL_opengl_glext.h:7608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7608) · [LMX adapter: image.lm2:36504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36504) · [gl.xml:25296](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25296)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19ed3d408d666f76).

  <a id="reading-method-capi_19ed3d408d666f76"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexturePageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L36462)

  **Call shape [`glTexturePageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L36462):**

  ```lm2
  image.gpu\sdl\glTexturePageCommitmentMemNV(input_texture input_layer input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_memory input_offset input_commit)
  ```

  Source: [SDL_opengl_glext.h:10690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10690) · [LMX adapter: image.lm2:36441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36441) · [gl.xml:25308](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25308)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_722b73f83dc1b240).

  <a id="reading-method-capi_722b73f83dc1b240"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-textures-motion"></a>
### Motion estimation and extrapolation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ref`, `target` | Equal-sized input images: GL_R8 or an EGLImage with a luminance plane. Dimensions are multiples of the motion-search block size. |
| `output` | GL_RGBA16F output texture with one texel per search block. R/G receives X/Y displacement in pixels. |
| `mask` | GL_R8UI texture matching output dimensions. Zero skips the corresponding block; a nonzero texel enables it. |

- [`image.gpu\glTexEstimateMotionQCOM`](../../docs/core_catalog/bindings/image.lm2#L9577)

  **Call shape [`glTexEstimateMotionQCOM`](../../docs/core_catalog/bindings/image.lm2#L9577):**

  ```lm2
  image.gpu\sdl\glTexEstimateMotionQCOM(input_ref input_target input_output)
  ```

  <a id="worked-capi_49592a9b0a733a34"></a>
  **LMX example · `glTexEstimateMotionQCOM`**

  Count calls to `glTexEstimateMotionQCOM` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glTexEstimateMotionQCOM(ref target output)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengles2_gl2ext.h:3910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3910) · [LMX adapter: image.lm2:9570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9570) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49592a9b0a733a34).

  <a id="reading-method-capi_49592a9b0a733a34"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTexEstimateMotionRegionsQCOM`](../../docs/core_catalog/bindings/image.lm2#L9566)

  **Call shape [`glTexEstimateMotionRegionsQCOM`](../../docs/core_catalog/bindings/image.lm2#L9566):**

  ```lm2
  image.gpu\sdl\glTexEstimateMotionRegionsQCOM(input_ref input_target input_output input_mask)
  ```

  Source: [SDL_opengles2_gl2ext.h:3911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3911) · [LMX adapter: image.lm2:9558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9558) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6974420eb79a3525).

  <a id="reading-method-capi_6974420eb79a3525"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-textures-coordinates-extra"></a>
### Texture coordinates and matrix

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `u`, `v` | Two texture coordinates of the current vertex. The texture-matrix selection method takes no arguments. |

- [`image.gpu\sgl_t2f`](../../docs/core_catalog/bindings/image.lm2#L54354)

  these functions only set the internal 'current texcoord / color / point size' (valid inside or outside begin/end)

  **Call shape [`sgl_t2f`](../../docs/core_catalog/bindings/image.lm2#L54354):**

  ```lm2
  image.gpu\sokol\sgl_t2f(input_u input_v)
  ```

  <a id="worked-capi_73998d482e47d47d"></a>
  **LMX example · `sgl_t2f`**

  Count calls to `sgl_t2f` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sokol\sgl_t2f(u v)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [sokol_gl.h:4117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4117) · [LMX adapter: image.lm2:54347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54347)

  Source: [sokol_gl.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-897) · [LMX adapter: image.lm2:54347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54347) · [sokol_gl.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-898) · [LMX adapter: image.lm2:54347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54347)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_73998d482e47d47d).

  <a id="reading-method-capi_73998d482e47d47d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
