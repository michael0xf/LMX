# Color, depth and raster state — 1

Color, depth and raster state — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2633) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-raster-state"></a>
## Color, depth and raster state

Raster state determines which fragments pass the tests and how their color reaches the result. Color, blending, depth and stencil settings work with the selected geometry and render target.

<a id="family-raster-state-depth"></a>
### Depth and stencil

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `func`, `face` | Depth/stencil comparison function and primitive face. frontfunc/backfunc sets separate face tests. |
| `reference` | Stencil reference and mask of compared or writable bits. |
| `near_val`, `far_val`, `zNear`, `zFar`, `zmin`, `zmax`, `n`, `f`, `v` | Near/far depth-range bounds or an array of ranges. |
| `first`, `count`, `index` | First viewport, range count and an individual viewport index. |
| `d`, `depth`, `s` | Depth/stencil clear value, or clear-extension tag and its bit count. |
| `flag`, `render_pass` | Depth-write enable flag, or SDL pass whose stencil reference is set. |

- [`image\gpu\SetGPUStencilReference`](../../docs/core_catalog/bindings/image.lm2#L46468)

  Sets the current stencil reference value on a command buffer.

  **Call shape [`SDL_SetGPUStencilReference`](../../docs/core_catalog/bindings/image.lm2#L46468):**

  ```lm2
  image\gpu\sdl\SetGPUStencilReference(input_render_pass input_reference)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2012)

  Source: [SDL_gpu.h:3343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3343) · [LMX adapter: image.lm2:46461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46461) · [SDL_gpu.h:3351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3351) · [LMX adapter: image.lm2:46461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46461)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b78b409cca7aa9c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_SetGPUStencilReference](https://wiki.libsdl.org/SDL3/SDL_SetGPUStencilReference) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glActiveStencilFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L4767)

  **Call shape [`glActiveStencilFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L4767):**

  ```lm2
  image\gpu\sdl\glActiveStencilFaceEXT(input_face)
  ```

  Source: [SDL_opengl_glext.h:8565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8565) · [LMX adapter: image.lm2:4762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4762) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d3e8a71a9714967).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearDepth`](../../docs/core_catalog/bindings/image.lm2#L4038)

  Depth Buffer

  **Call shape [`glClearDepth`](../../docs/core_catalog/bindings/image.lm2#L4038):**

  ```lm2
  image\gpu\sdl\glClearDepth(input_depth)
  ```

  <a id="worked-capi_3de5b7a742d010ba"></a>
  **LMX example · `glClearDepth`**

  Call `glClearDepth` only after a settings change.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glClearDepth(depth)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  Source: [SDL_opengl.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-879) · [LMX adapter: image.lm2:4032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4032) · [SDL_opengl.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-883) · [LMX adapter: image.lm2:4032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4032)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3de5b7a742d010ba).

  **Further reading:** [DevDocs: glClearDepth](https://devdocs.io/opengl~4/glcleardepth.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearDepthdNV`](../../docs/core_catalog/bindings/image.lm2#L4192)

  **Call shape [`glClearDepthdNV`](../../docs/core_catalog/bindings/image.lm2#L4192):**

  ```lm2
  image\gpu\sdl\glClearDepthdNV(input_depth)
  ```

  Source: [SDL_opengl_glext.h:10154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10154) · [LMX adapter: image.lm2:4187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4187) · [gl.xml:8551](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8551)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a0d122206aa248c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearDepthf`](../../docs/core_catalog/bindings/image.lm2#L5996)

  **Call shape [`glClearDepthf`](../../docs/core_catalog/bindings/image.lm2#L5996):**

  ```lm2
  image\gpu\sdl\glClearDepthf(input_d)
  ```

  Source: [SDL_opengl_glext.h:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2234) · [LMX adapter: image.lm2:5991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5991) · [glClearDepth.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearDepth.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f8543e943cd7703f).

  **Further reading:** [DevDocs: glClearDepthf](https://devdocs.io/opengl~4/glcleardepth.xhtml#glClearDepthf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearDepthfOES`](../../docs/core_catalog/bindings/image.lm2#L4082)

  **Call shape [`glClearDepthfOES`](../../docs/core_catalog/bindings/image.lm2#L4082):**

  ```lm2
  image\gpu\sdl\glClearDepthfOES(input_depth)
  ```

  Source: [SDL_opengl_glext.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5654) · [LMX adapter: image.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4077) · [glClearDepth.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearDepth.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e3c0b6d581ef3ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearDepthxOES`](../../docs/core_catalog/bindings/image.lm2#L5594)

  **Call shape [`glClearDepthxOES`](../../docs/core_catalog/bindings/image.lm2#L5594):**

  ```lm2
  image\gpu\sdl\glClearDepthxOES(input_depth)
  ```

  Source: [SDL_opengl_glext.h:5527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5527) · [LMX adapter: image.lm2:5589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5589) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_05bf58a8932bfcd8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearStencil`](../../docs/core_catalog/bindings/image.lm2#L7374)

  **Call shape [`glClearStencil`](../../docs/core_catalog/bindings/image.lm2#L7374):**

  ```lm2
  image\gpu\sdl\glClearStencil(input_s)
  ```

  Source: [SDL_opengl.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1277) · [LMX adapter: image.lm2:7369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7369) · [glClearStencil.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearStencil.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0923adc96b0d9b11).

  **Further reading:** [DevDocs: glClearStencil](https://devdocs.io/opengl~4/glclearstencil.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthBoundsEXT`](../../docs/core_catalog/bindings/image.lm2#L4062)

  **Call shape [`glDepthBoundsEXT`](../../docs/core_catalog/bindings/image.lm2#L4062):**

  ```lm2
  image\gpu\sdl\glDepthBoundsEXT(input_zmin input_zmax)
  ```

  Source: [SDL_opengl_glext.h:7090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7090) · [LMX adapter: image.lm2:4055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4055) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_873e29bae078075d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthBoundsdNV`](../../docs/core_catalog/bindings/image.lm2#L4578)

  **Call shape [`glDepthBoundsdNV`](../../docs/core_catalog/bindings/image.lm2#L4578):**

  ```lm2
  image\gpu\sdl\glDepthBoundsdNV(input_zmin input_zmax)
  ```

  Source: [SDL_opengl_glext.h:10155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10155) · [LMX adapter: image.lm2:4571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4571) · [gl.xml:10957](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10957)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14e6f840c0551fe9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthFunc`](../../docs/core_catalog/bindings/image.lm2#L4815)

  **Call shape [`glDepthFunc`](../../docs/core_catalog/bindings/image.lm2#L4815):**

  ```lm2
  image\gpu\sdl\glDepthFunc(input_func)
  ```

  Source: [SDL_opengl.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-885) · [LMX adapter: image.lm2:4809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4809) · [glDepthFunc.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthFunc.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae2d6f4667d2593c).

  **Further reading:** [DevDocs: glDepthFunc](https://devdocs.io/opengl~4/gldepthfunc.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthMask`](../../docs/core_catalog/bindings/image.lm2#L3741)

  **Call shape [`glDepthMask`](../../docs/core_catalog/bindings/image.lm2#L3741):**

  ```lm2
  image\gpu\sdl\glDepthMask(input_flag)
  ```

  Source: [SDL_opengl.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-887) · [LMX adapter: image.lm2:3735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3735) · [glDepthMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthMask.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1bccc29a9c295b2).

  **Further reading:** [DevDocs: glDepthMask](https://devdocs.io/opengl~4/gldepthmask.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRange`](../../docs/core_catalog/bindings/image.lm2#L4051)

  **Call shape [`glDepthRange`](../../docs/core_catalog/bindings/image.lm2#L4051):**

  ```lm2
  image\gpu\sdl\glDepthRange(input_near_val input_far_val)
  ```

  Source: [SDL_opengl.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-889) · [LMX adapter: image.lm2:4042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4042) · [glDepthRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_431a4040f573a430).

  **Further reading:** [DevDocs: glDepthRange](https://devdocs.io/opengl~4/gldepthrange.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangeArraydvNV`](../../docs/core_catalog/bindings/image.lm2#L41348)

  **Call shape [`glDepthRangeArraydvNV`](../../docs/core_catalog/bindings/image.lm2#L41348):**

  ```lm2
  image\gpu\sdl\glDepthRangeArraydvNV(input_first input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:5194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5194) · [LMX adapter: image.lm2:41339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41339) · [gl.xml:10979](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10979)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef3c2fb73cdd79c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangeArrayfvNV`](../../docs/core_catalog/bindings/image.lm2#L41474)

  **Call shape [`glDepthRangeArrayfvNV`](../../docs/core_catalog/bindings/image.lm2#L41474):**

  ```lm2
  image\gpu\sdl\glDepthRangeArrayfvNV(input_first input_count input_v)
  ```

  Source: [SDL_opengles2_gl2ext.h:3742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3742) · [LMX adapter: image.lm2:41465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41465) · [gl.xml:10985](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10985)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03893a2c9553e9b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangeArrayfvOES`](../../docs/core_catalog/bindings/image.lm2#L41481)

  **Call shape [`glDepthRangeArrayfvOES`](../../docs/core_catalog/bindings/image.lm2#L41481):**

  ```lm2
  image\gpu\sdl\glDepthRangeArrayfvOES(input_first input_count input_v)
  ```

  Source: [SDL_opengles2_gl2ext.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-782) · [LMX adapter: image.lm2:41465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41465) · [gl.xml:10991](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10991)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_50514acfa5c095a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangeArrayv`](../../docs/core_catalog/bindings/image.lm2#L41356)

  **Call shape [`glDepthRangeArrayv`](../../docs/core_catalog/bindings/image.lm2#L41356):**

  ```lm2
  image\gpu\sdl\glDepthRangeArrayv(input_first input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:2314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2314) · [LMX adapter: image.lm2:41339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41339) · [glDepthRangeArray.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthRangeArray.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86505d17345af217).

  **Further reading:** [DevDocs: glDepthRangeArrayv](https://devdocs.io/opengl~4/gldepthrangearray.xhtml#glDepthRangeArrayv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangeIndexed`](../../docs/core_catalog/bindings/image.lm2#L31724)

  **Call shape [`glDepthRangeIndexed`](../../docs/core_catalog/bindings/image.lm2#L31724):**

  ```lm2
  image\gpu\sdl\glDepthRangeIndexed(input_index input_n input_f)
  ```

  Source: [SDL_opengl_glext.h:2315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2315) · [LMX adapter: image.lm2:31715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31715) · [glDepthRangeIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthRangeIndexed.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dcb0097f645bec6a).

  **Further reading:** [DevDocs: glDepthRangeIndexed](https://devdocs.io/opengl~4/gldepthrangeindexed.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangeIndexeddNV`](../../docs/core_catalog/bindings/image.lm2#L31731)

  **Call shape [`glDepthRangeIndexeddNV`](../../docs/core_catalog/bindings/image.lm2#L31731):**

  ```lm2
  image\gpu\sdl\glDepthRangeIndexeddNV(input_index input_n input_f)
  ```

  Source: [SDL_opengl_glext.h:5195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5195) · [LMX adapter: image.lm2:31715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31715) · [gl.xml:11009](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11009)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ac649bf61260ad2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangeIndexedfNV`](../../docs/core_catalog/bindings/image.lm2#L36675)

  **Call shape [`glDepthRangeIndexedfNV`](../../docs/core_catalog/bindings/image.lm2#L36675):**

  ```lm2
  image\gpu\sdl\glDepthRangeIndexedfNV(input_index input_n input_f)
  ```

  Source: [SDL_opengles2_gl2ext.h:3743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3743) · [LMX adapter: image.lm2:36666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36666) · [gl.xml:11015](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11015)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53713ceb0be96711).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangeIndexedfOES`](../../docs/core_catalog/bindings/image.lm2#L36682)

  **Call shape [`glDepthRangeIndexedfOES`](../../docs/core_catalog/bindings/image.lm2#L36682):**

  ```lm2
  image\gpu\sdl\glDepthRangeIndexedfOES(input_index input_n input_f)
  ```

  Source: [SDL_opengles2_gl2ext.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-783) · [LMX adapter: image.lm2:36666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36666) · [gl.xml:11021](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11021)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e2e7866d38f8acb8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangedNV`](../../docs/core_catalog/bindings/image.lm2#L4567)

  **Call shape [`glDepthRangedNV`](../../docs/core_catalog/bindings/image.lm2#L4567):**

  ```lm2
  image\gpu\sdl\glDepthRangedNV(input_zNear input_zFar)
  ```

  Source: [SDL_opengl_glext.h:10153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10153) · [LMX adapter: image.lm2:4560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4560) · [gl.xml:11027](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11027)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e35b8774de0fdf73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangef`](../../docs/core_catalog/bindings/image.lm2#L6191)

  **Call shape [`glDepthRangef`](../../docs/core_catalog/bindings/image.lm2#L6191):**

  ```lm2
  image\gpu\sdl\glDepthRangef(input_n input_f)
  ```

  Source: [SDL_opengl_glext.h:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2233) · [LMX adapter: image.lm2:6184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6184) · [glDepthRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_05715a8c7ac17fec).

  **Further reading:** [DevDocs: glDepthRangef](https://devdocs.io/opengl~4/gldepthrange.xhtml#glDepthRangef) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangefOES`](../../docs/core_catalog/bindings/image.lm2#L4093)

  **Call shape [`glDepthRangefOES`](../../docs/core_catalog/bindings/image.lm2#L4093):**

  ```lm2
  image\gpu\sdl\glDepthRangefOES(input_n input_f)
  ```

  Source: [SDL_opengl_glext.h:5656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5656) · [LMX adapter: image.lm2:4086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4086) · [glDepthRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_568a7ce1dde3884d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDepthRangexOES`](../../docs/core_catalog/bindings/image.lm2#L5645)

  **Call shape [`glDepthRangexOES`](../../docs/core_catalog/bindings/image.lm2#L5645):**

  ```lm2
  image\gpu\sdl\glDepthRangexOES(input_n input_f)
  ```

  Source: [SDL_opengl_glext.h:5530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5530) · [LMX adapter: image.lm2:5638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5638) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b2796db04f07b400).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResolveDepthValuesNV`](../../docs/core_catalog/bindings/image.lm2#L48328)

  **Call shape [`glResolveDepthValuesNV`](../../docs/core_catalog/bindings/image.lm2#L48328):**

  ```lm2
  image\gpu\sdl\glResolveDepthValuesNV()
  ```

  Source: [SDL_opengl_glext.h:11333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11333) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b4db42cc256ee5e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-raster-state-blend"></a>
### Blending and alpha

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `func`, `ref` | Alpha-test comparison function and reference alpha. |
| `mode`, `factor` | Alpha-combination/blending mode and selected operation factor. |

- [`image\gpu\glAlphaFunc`](../../docs/core_catalog/bindings/image.lm2#L12964)

  **Call shape [`glAlphaFunc`](../../docs/core_catalog/bindings/image.lm2#L12964):**

  ```lm2
  image\gpu\sdl\glAlphaFunc(input_func input_ref)
  ```

  Source: [SDL_opengl.h:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-797) · [LMX adapter: image.lm2:12954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12954) · [glAlphaFunc.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glAlphaFunc.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb4c4adf41be3042).

  **Further reading:** [DevDocs: glAlphaFunc](https://devdocs.io/opengl~2.1/glalphafunc.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAlphaFuncQCOM`](../../docs/core_catalog/bindings/image.lm2#L12975)

  **Call shape [`glAlphaFuncQCOM`](../../docs/core_catalog/bindings/image.lm2#L12975):**

  ```lm2
  image\gpu\sdl\glAlphaFuncQCOM(input_func input_ref)
  ```

  Source: [SDL_opengles2_gl2ext.h:3810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3810) · [LMX adapter: image.lm2:12968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12968) · [gl.xml:7304](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7304)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a7629c75708fc740).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAlphaFuncxOES`](../../docs/core_catalog/bindings/image.lm2#L18422)

  **Call shape [`glAlphaFuncxOES`](../../docs/core_catalog/bindings/image.lm2#L18422):**

  ```lm2
  image\gpu\sdl\glAlphaFuncxOES(input_func input_ref)
  ```

  Source: [SDL_opengl_glext.h:5525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5525) · [LMX adapter: image.lm2:18415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18415) · [gl.xml:7314](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7314)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_566335281fb6b6bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAlphaToCoverageDitherControlNV`](../../docs/core_catalog/bindings/image.lm2#L4877)

  **Call shape [`glAlphaToCoverageDitherControlNV`](../../docs/core_catalog/bindings/image.lm2#L4877):**

  ```lm2
  image\gpu\sdl\glAlphaToCoverageDitherControlNV(input_mode)
  ```

  Source: [SDL_opengl_glext.h:9858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9858) · [LMX adapter: image.lm2:4872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4872) · [gl.xml:7319](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7319)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_587fd732c17e0cb8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGlobalAlphaFactorbSUN`](../../docs/core_catalog/bindings/image.lm2#L3832)

  **Call shape [`glGlobalAlphaFactorbSUN`](../../docs/core_catalog/bindings/image.lm2#L3832):**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactorbSUN(input_factor)
  ```

  <a id="worked-capi_3b250577348a46f3"></a>
  **LMX example · `glGlobalAlphaFactorbSUN`**

  Count calls to `glGlobalAlphaFactorbSUN` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glGlobalAlphaFactorbSUN(factor)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:13049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13049) · [LMX adapter: image.lm2:3827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3827) · [gl.xml:16538](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16538)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b250577348a46f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGlobalAlphaFactordSUN`](../../docs/core_catalog/bindings/image.lm2#L4201)

  **Call shape [`glGlobalAlphaFactordSUN`](../../docs/core_catalog/bindings/image.lm2#L4201):**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactordSUN(input_factor)
  ```

  Source: [SDL_opengl_glext.h:13053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13053) · [LMX adapter: image.lm2:4196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4196) · [gl.xml:16542](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16542)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87502bd702c1bda8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGlobalAlphaFactorfSUN`](../../docs/core_catalog/bindings/image.lm2#L6016)

  **Call shape [`glGlobalAlphaFactorfSUN`](../../docs/core_catalog/bindings/image.lm2#L6016):**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactorfSUN(input_factor)
  ```

  Source: [SDL_opengl_glext.h:13052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13052) · [LMX adapter: image.lm2:6011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6011) · [gl.xml:16546](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16546)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3943e5b50aefb63).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGlobalAlphaFactoriSUN`](../../docs/core_catalog/bindings/image.lm2#L7142)

  **Call shape [`glGlobalAlphaFactoriSUN`](../../docs/core_catalog/bindings/image.lm2#L7142):**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactoriSUN(input_factor)
  ```

  Source: [SDL_opengl_glext.h:13051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13051) · [LMX adapter: image.lm2:7132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7132) · [gl.xml:16550](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16550)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_efc11e68ed89a344).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGlobalAlphaFactorsSUN`](../../docs/core_catalog/bindings/image.lm2#L7669)

  **Call shape [`glGlobalAlphaFactorsSUN`](../../docs/core_catalog/bindings/image.lm2#L7669):**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactorsSUN(input_factor)
  ```

  Source: [SDL_opengl_glext.h:13050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13050) · [LMX adapter: image.lm2:7664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7664) · [gl.xml:16554](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16554)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_07b7730f07be69f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGlobalAlphaFactorubSUN`](../../docs/core_catalog/bindings/image.lm2#L8104)

  **Call shape [`glGlobalAlphaFactorubSUN`](../../docs/core_catalog/bindings/image.lm2#L8104):**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactorubSUN(input_factor)
  ```

  Source: [SDL_opengl_glext.h:13054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13054) · [LMX adapter: image.lm2:8099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8099) · [gl.xml:16558](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16558)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_039900b5ba7e15a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGlobalAlphaFactoruiSUN`](../../docs/core_catalog/bindings/image.lm2#L8467)

  **Call shape [`glGlobalAlphaFactoruiSUN`](../../docs/core_catalog/bindings/image.lm2#L8467):**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactoruiSUN(input_factor)
  ```

  Source: [SDL_opengl_glext.h:13056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13056) · [LMX adapter: image.lm2:8462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8462) · [gl.xml:16562](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16562)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f6d05e58e70e859).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGlobalAlphaFactorusSUN`](../../docs/core_catalog/bindings/image.lm2#L9628)

  **Call shape [`glGlobalAlphaFactorusSUN`](../../docs/core_catalog/bindings/image.lm2#L9628):**

  ```lm2
  image\gpu\sdl\glGlobalAlphaFactorusSUN(input_factor)
  ```

  Source: [SDL_opengl_glext.h:13055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13055) · [LMX adapter: image.lm2:9623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9623) · [gl.xml:16566](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16566)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33a9fb27d4263ee3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-raster-state-lighting"></a>
### Lighting and materials

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `light`, `face`, `pname`, `param`, `params` | Light index or material face, property selector and value/component array. |
| `mode`, `coord`, `fog`, `value` | Lighting/fog mode and fog coordinate or value. |
| `points`, `type`, `stride`, `n` | Fog-coordinate array, component type and byte stride; n counts fog-function table entries. |
| `device`, `allowed_frames_in_flight` | SDL device and allowed frames in flight, limiting presentation latency. |

- [`image\gpu\SetGPUAllowedFramesInFlight`](../../docs/core_catalog/bindings/image.lm2#L45925)

  Configures the maximum allowed number of frames in flight.

  **Result:** true if successful, false on error; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetGPUAllowedFramesInFlight`](../../docs/core_catalog/bindings/image.lm2#L45925):**

  ```lm2
  image\gpu\sdl\SetGPUAllowedFramesInFlight(input_device input_allowed_frames_in_flight)
  ```

  <a id="worked-capi_347235a1e1c2b617"></a>
  **LMX example · `SDL_SetGPUAllowedFramesInFlight`**

  Record the answer from `SetGPUAllowedFramesInFlight` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\SetGPUAllowedFramesInFlight(device allowed_frames_in_flight)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  The default value when the device is created is 2. This means that after
  you have submitted 2 frames for presentation, if the GPU has not finished
  working on the first frame, SDL_AcquireGPUSwapchainTexture() will fill the
  swapchain texture pointer with NULL, and
  SDL_WaitAndAcquireGPUSwapchainTexture() will block.

  Higher values increase throughput at the expense of visual latency. Lower
  values decrease visual latency at the expense of throughput.

  Note that calling this function will stall and flush the command queue to
  prevent synchronization issues.

  The minimum value of allowed frames in flight is 1, and the maximum is 3.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:3295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3295)

  Source: [SDL_gpu.h:4198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4198) · [LMX adapter: image.lm2:45916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45916) · [SDL_gpu.h:4223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4223) · [LMX adapter: image.lm2:45916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45916)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_347235a1e1c2b617).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_SetGPUAllowedFramesInFlight](https://wiki.libsdl.org/SDL3/SDL_SetGPUAllowedFramesInFlight) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindLightParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L4835)

  **Call shape [`glBindLightParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L4835):**

  ```lm2
  image\gpu\sdl\glBindLightParameterEXT(input_light input_value)
  ```

  Source: [SDL_opengl_glext.h:9311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9311) · [LMX adapter: image.lm2:4828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4828) · [gl.xml:7691](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7691)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a8d866507a70c201).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindMaterialParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L4778)

  **Call shape [`glBindMaterialParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L4778):**

  ```lm2
  image\gpu\sdl\glBindMaterialParameterEXT(input_face input_value)
  ```

  Source: [SDL_opengl_glext.h:9312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9312) · [LMX adapter: image.lm2:4771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4771) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7f9f5506847451f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorMaterial`](../../docs/core_catalog/bindings/image.lm2#L4702)

  **Call shape [`glColorMaterial`](../../docs/core_catalog/bindings/image.lm2#L4702):**

  ```lm2
  image\gpu\sdl\glColorMaterial(input_face input_mode)
  ```

  Source: [SDL_opengl.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1223) · [LMX adapter: image.lm2:4691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4691) · [glColorMaterial.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorMaterial.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f2ab086e8257eb7).

  **Further reading:** [DevDocs: glColorMaterial](https://devdocs.io/opengl~2.1/glcolormaterial.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordFormatNV`](../../docs/core_catalog/bindings/image.lm2#L21909)

  **Call shape [`glFogCoordFormatNV`](../../docs/core_catalog/bindings/image.lm2#L21909):**

  ```lm2
  image\gpu\sdl\glFogCoordFormatNV(input_type input_stride)
  ```

  Source: [SDL_opengl_glext.h:11925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11925) · [LMX adapter: image.lm2:21902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21902) · [gl.xml:12232](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12232)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21daf686c801b0df).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordd`](../../docs/core_catalog/bindings/image.lm2#L4178)

  **Call shape [`glFogCoordd`](../../docs/core_catalog/bindings/image.lm2#L4178):**

  ```lm2
  image\gpu\sdl\glFogCoordd(input_coord)
  ```

  Source: [SDL_opengl_glext.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-722) · [LMX adapter: image.lm2:4173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4173) · [glFogCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFogCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_182f927015ab38ff).

  **Further reading:** [DevDocs: glFogCoordd](https://devdocs.io/opengl~2.1/glfogcoord.xml#glFogCoordd) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoorddEXT`](../../docs/core_catalog/bindings/image.lm2#L4183)

  **Call shape [`glFogCoorddEXT`](../../docs/core_catalog/bindings/image.lm2#L4183):**

  ```lm2
  image\gpu\sdl\glFogCoorddEXT(input_coord)
  ```

  Source: [SDL_opengl_glext.h:7670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7670) · [LMX adapter: image.lm2:4173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4173) · [glFogCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFogCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be0df5537c2ca5c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoorddv`](../../docs/core_catalog/bindings/image.lm2#L49080)

  **Call shape [`glFogCoorddv`](../../docs/core_catalog/bindings/image.lm2#L49080):**

  ```lm2
  image\gpu\sdl\glFogCoorddv(input_coord)
  ```

  Source: [SDL_opengl_glext.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-723) · [LMX adapter: image.lm2:49075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49075) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cf7233f2872e1d6e).

  **Further reading:** [DevDocs: glFogCoorddv](https://devdocs.io/opengl~2.1/glfogcoord.xml#glFogCoorddv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoorddvEXT`](../../docs/core_catalog/bindings/image.lm2#L49085)

  **Call shape [`glFogCoorddvEXT`](../../docs/core_catalog/bindings/image.lm2#L49085):**

  ```lm2
  image\gpu\sdl\glFogCoorddvEXT(input_coord)
  ```

  Source: [SDL_opengl_glext.h:7671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7671) · [LMX adapter: image.lm2:49075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49075) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a25dac4249f2142).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordf`](../../docs/core_catalog/bindings/image.lm2#L5982)

  **Call shape [`glFogCoordf`](../../docs/core_catalog/bindings/image.lm2#L5982):**

  ```lm2
  image\gpu\sdl\glFogCoordf(input_coord)
  ```

  Source: [SDL_opengl_glext.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-720) · [LMX adapter: image.lm2:5977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5977) · [glFogCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFogCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_633c462096a87316).

  **Further reading:** [DevDocs: glFogCoordf](https://devdocs.io/opengl~2.1/glfogcoord.xml#glFogCoordf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordfEXT`](../../docs/core_catalog/bindings/image.lm2#L5987)

  **Call shape [`glFogCoordfEXT`](../../docs/core_catalog/bindings/image.lm2#L5987):**

  ```lm2
  image\gpu\sdl\glFogCoordfEXT(input_coord)
  ```

  Source: [SDL_opengl_glext.h:7668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7668) · [LMX adapter: image.lm2:5977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5977) · [glFogCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFogCoord.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8348d36a7d91cea1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordfv`](../../docs/core_catalog/bindings/image.lm2#L49468)

  **Call shape [`glFogCoordfv`](../../docs/core_catalog/bindings/image.lm2#L49468):**

  ```lm2
  image\gpu\sdl\glFogCoordfv(input_coord)
  ```

  Source: [SDL_opengl_glext.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-721) · [LMX adapter: image.lm2:49463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49463) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f2f5f7917c866867).

  **Further reading:** [DevDocs: glFogCoordfv](https://devdocs.io/opengl~2.1/glfogcoord.xml#glFogCoordfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordfvEXT`](../../docs/core_catalog/bindings/image.lm2#L49473)

  **Call shape [`glFogCoordfvEXT`](../../docs/core_catalog/bindings/image.lm2#L49473):**

  ```lm2
  image\gpu\sdl\glFogCoordfvEXT(input_coord)
  ```

  Source: [SDL_opengl_glext.h:7669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7669) · [LMX adapter: image.lm2:49463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49463) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d341040b3dc5066).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordhNV`](../../docs/core_catalog/bindings/image.lm2#L6852)

  **Call shape [`glFogCoordhNV`](../../docs/core_catalog/bindings/image.lm2#L6852):**

  ```lm2
  image\gpu\sdl\glFogCoordhNV(input_fog)
  ```

  Source: [SDL_opengl_glext.h:10613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10613) · [LMX adapter: image.lm2:6847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6847) · [gl.xml:12301](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12301)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7fd852e1ce0e1eee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogCoordhvNV`](../../docs/core_catalog/bindings/image.lm2#L49786)

  **Call shape [`glFogCoordhvNV`](../../docs/core_catalog/bindings/image.lm2#L49786):**

  ```lm2
  image\gpu\sdl\glFogCoordhvNV(input_fog)
  ```

  Source: [SDL_opengl_glext.h:10614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10614) · [LMX adapter: image.lm2:49781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49781) · [gl.xml:12306](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12306)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0250d633f7b3973b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L30661)

  **Call shape [`glFogFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L30661):**

  ```lm2
  image\gpu\sdl\glFogFuncSGIS(input_n input_points)
  ```

  Source: [SDL_opengl_glext.h:12387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12387) · [LMX adapter: image.lm2:30654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30654) · [gl.xml:12311](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12311)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5439de69acf8c93c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogf`](../../docs/core_catalog/bindings/image.lm2#L18665)

  Fog

  **Call shape [`glFogf`](../../docs/core_catalog/bindings/image.lm2#L18665):**

  ```lm2
  image\gpu\sdl\glFogf(input_pname input_param)
  ```

  Source: [SDL_opengl.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1453) · [LMX adapter: image.lm2:18656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18656) · [SDL_opengl.h:1457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1457) · [LMX adapter: image.lm2:18656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18656)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7901da728e022a2).

  **Further reading:** [DevDocs: glFogf](https://devdocs.io/opengl~2.1/glfog.xml#glFogf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogfv`](../../docs/core_catalog/bindings/image.lm2#L26657)

  **Call shape [`glFogfv`](../../docs/core_catalog/bindings/image.lm2#L26657):**

  ```lm2
  image\gpu\sdl\glFogfv(input_pname input_params)
  ```

  Source: [SDL_opengl.h:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1461) · [LMX adapter: image.lm2:26648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26648) · [glFog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFog.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ba8eda07e36d71e3).

  **Further reading:** [DevDocs: glFogfv](https://devdocs.io/opengl~2.1/glfog.xml#glFogfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogi`](../../docs/core_catalog/bindings/image.lm2#L19201)

  **Call shape [`glFogi`](../../docs/core_catalog/bindings/image.lm2#L19201):**

  ```lm2
  image\gpu\sdl\glFogi(input_pname input_param)
  ```

  Source: [SDL_opengl.h:1459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1459) · [LMX adapter: image.lm2:19193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19193) · [glFog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFog.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de9a88678df05954).

  **Further reading:** [DevDocs: glFogi](https://devdocs.io/opengl~2.1/glfog.xml#glFogi) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogiv`](../../docs/core_catalog/bindings/image.lm2#L26889)

  **Call shape [`glFogiv`](../../docs/core_catalog/bindings/image.lm2#L26889):**

  ```lm2
  image\gpu\sdl\glFogiv(input_pname input_params)
  ```

  Source: [SDL_opengl.h:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1463) · [LMX adapter: image.lm2:26880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26880) · [glFog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glFog.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1e56ec6d92a757bf).

  **Further reading:** [DevDocs: glFogiv](https://devdocs.io/opengl~2.1/glfog.xml#glFogiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogxOES`](../../docs/core_catalog/bindings/image.lm2#L18444)

  **Call shape [`glFogxOES`](../../docs/core_catalog/bindings/image.lm2#L18444):**

  ```lm2
  image\gpu\sdl\glFogxOES(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5531) · [LMX adapter: image.lm2:18437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18437) · [gl.xml:12346](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12346)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f707fdc7d96e6a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFogxvOES`](../../docs/core_catalog/bindings/image.lm2#L26444)

  **Call shape [`glFogxvOES`](../../docs/core_catalog/bindings/image.lm2#L26444):**

  ```lm2
  image\gpu\sdl\glFogxvOES(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5532) · [LMX adapter: image.lm2:26437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26437) · [gl.xml:12356](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12356)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ffc1ede21fa068dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentColorMaterialSGIX`](../../docs/core_catalog/bindings/image.lm2#L4675)

  **Call shape [`glFragmentColorMaterialSGIX`](../../docs/core_catalog/bindings/image.lm2#L4675):**

  ```lm2
  image\gpu\sdl\glFragmentColorMaterialSGIX(input_face input_mode)
  ```

  Source: [SDL_opengl_glext.h:12704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12704) · [LMX adapter: image.lm2:4668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4668) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_164f2a6740695734).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentLightModelfSGIX`](../../docs/core_catalog/bindings/image.lm2#L18600)

  **Call shape [`glFragmentLightModelfSGIX`](../../docs/core_catalog/bindings/image.lm2#L18600):**

  ```lm2
  image\gpu\sdl\glFragmentLightModelfSGIX(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:12709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12709) · [LMX adapter: image.lm2:18587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18587)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cc73ddaa951e3339).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentLightModelfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L26600)

  **Call shape [`glFragmentLightModelfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L26600):**

  ```lm2
  image\gpu\sdl\glFragmentLightModelfvSGIX(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12710) · [LMX adapter: image.lm2:26587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26587)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_884eff02afa4ceac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentLightModeliSGIX`](../../docs/core_catalog/bindings/image.lm2#L19139)

  **Call shape [`glFragmentLightModeliSGIX`](../../docs/core_catalog/bindings/image.lm2#L19139):**

  ```lm2
  image\gpu\sdl\glFragmentLightModeliSGIX(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:12711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12711) · [LMX adapter: image.lm2:19120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19120)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76077c1a16a75374).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentLightModelivSGIX`](../../docs/core_catalog/bindings/image.lm2#L26848)

  **Call shape [`glFragmentLightModelivSGIX`](../../docs/core_catalog/bindings/image.lm2#L26848):**

  ```lm2
  image\gpu\sdl\glFragmentLightModelivSGIX(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12712) · [LMX adapter: image.lm2:26835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26835)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3153d2f436dc263).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentLightfSGIX`](../../docs/core_catalog/bindings/image.lm2#L14599)

  **Call shape [`glFragmentLightfSGIX`](../../docs/core_catalog/bindings/image.lm2#L14599):**

  ```lm2
  image\gpu\sdl\glFragmentLightfSGIX(input_light input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:12705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12705) · [LMX adapter: image.lm2:14590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14590) · [gl.xml:12390](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12390)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d804b0dd7088885).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentLightfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L17913)

  **Call shape [`glFragmentLightfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L17913):**

  ```lm2
  image\gpu\sdl\glFragmentLightfvSGIX(input_light input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12706) · [LMX adapter: image.lm2:17904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17904) · [gl.xml:12396](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12396)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42e4e4bdf5b00c04).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentLightiSGIX`](../../docs/core_catalog/bindings/image.lm2#L14763)

  **Call shape [`glFragmentLightiSGIX`](../../docs/core_catalog/bindings/image.lm2#L14763):**

  ```lm2
  image\gpu\sdl\glFragmentLightiSGIX(input_light input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:12707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12707) · [LMX adapter: image.lm2:14754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14754) · [gl.xml:12402](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12402)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8a973d366e534a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentLightivSGIX`](../../docs/core_catalog/bindings/image.lm2#L18104)

  **Call shape [`glFragmentLightivSGIX`](../../docs/core_catalog/bindings/image.lm2#L18104):**

  ```lm2
  image\gpu\sdl\glFragmentLightivSGIX(input_light input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12708) · [LMX adapter: image.lm2:18095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18095) · [gl.xml:12408](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12408)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb3004c5d603e155).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentMaterialfSGIX`](../../docs/core_catalog/bindings/image.lm2#L14571)

  **Call shape [`glFragmentMaterialfSGIX`](../../docs/core_catalog/bindings/image.lm2#L14571):**

  ```lm2
  image\gpu\sdl\glFragmentMaterialfSGIX(input_face input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:12713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12713) · [LMX adapter: image.lm2:14562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14562) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_57d0aecc08e72b32).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentMaterialfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L17885)

  **Call shape [`glFragmentMaterialfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L17885):**

  ```lm2
  image\gpu\sdl\glFragmentMaterialfvSGIX(input_face input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12714) · [LMX adapter: image.lm2:17876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17876) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c4ce308a8e9c933).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentMaterialiSGIX`](../../docs/core_catalog/bindings/image.lm2#L14735)

  **Call shape [`glFragmentMaterialiSGIX`](../../docs/core_catalog/bindings/image.lm2#L14735):**

  ```lm2
  image\gpu\sdl\glFragmentMaterialiSGIX(input_face input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:12715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12715) · [LMX adapter: image.lm2:14726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14726) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1f7c97e2f163ef7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentMaterialivSGIX`](../../docs/core_catalog/bindings/image.lm2#L18076)

  **Call shape [`glFragmentMaterialivSGIX`](../../docs/core_catalog/bindings/image.lm2#L18076):**

  ```lm2
  image\gpu\sdl\glFragmentMaterialivSGIX(input_face input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12716) · [LMX adapter: image.lm2:18067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18067) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_318cc9e8e911586e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFogFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L48504)

  **Call shape [`glGetFogFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L48504):**

  ```lm2
  image\gpu\sdl\glGetFogFuncSGIS(input_points)
  ```

  Source: [SDL_opengl_glext.h:12388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12388) · [LMX adapter: image.lm2:48499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48499) · [gl.xml:13695](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13695)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_94eadc7d37c9dc2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFragmentLightfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L17001)

  **Call shape [`glGetFragmentLightfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L17001):**

  ```lm2
  image\gpu\sdl\glGetFragmentLightfvSGIX(input_light input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12717) · [LMX adapter: image.lm2:16992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16992) · [gl.xml:13721](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13721)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_481d7207759c3645).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFragmentLightivSGIX`](../../docs/core_catalog/bindings/image.lm2#L17311)

  **Call shape [`glGetFragmentLightivSGIX`](../../docs/core_catalog/bindings/image.lm2#L17311):**

  ```lm2
  image\gpu\sdl\glGetFragmentLightivSGIX(input_light input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12718) · [LMX adapter: image.lm2:17302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17302) · [gl.xml:13727](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13727)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9bfd3e42da5e7002).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFragmentMaterialfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L16973)

  **Call shape [`glGetFragmentMaterialfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L16973):**

  ```lm2
  image\gpu\sdl\glGetFragmentMaterialfvSGIX(input_face input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12719) · [LMX adapter: image.lm2:16964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16964) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5062ded9ea0bda0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFragmentMaterialivSGIX`](../../docs/core_catalog/bindings/image.lm2#L17283)

  **Call shape [`glGetFragmentMaterialivSGIX`](../../docs/core_catalog/bindings/image.lm2#L17283):**

  ```lm2
  image\gpu\sdl\glGetFragmentMaterialivSGIX(input_face input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12720) · [LMX adapter: image.lm2:17274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17274) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5b063dce314714f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetLightfv`](../../docs/core_catalog/bindings/image.lm2#L17018)

  **Call shape [`glGetLightfv`](../../docs/core_catalog/bindings/image.lm2#L17018):**

  ```lm2
  image\gpu\sdl\glGetLightfv(input_light input_pname input_params)
  ```

  Source: [SDL_opengl.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1205) · [LMX adapter: image.lm2:17005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17005) · [glGetLight.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetLight.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_114accdaa5067b38).

  **Further reading:** [DevDocs: glGetLightfv](https://devdocs.io/opengl~2.1/glgetlight.xml#glGetLightfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetLightiv`](../../docs/core_catalog/bindings/image.lm2#L17328)

  **Call shape [`glGetLightiv`](../../docs/core_catalog/bindings/image.lm2#L17328):**

  ```lm2
  image\gpu\sdl\glGetLightiv(input_light input_pname input_params)
  ```

  Source: [SDL_opengl.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1207) · [LMX adapter: image.lm2:17315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17315) · [glGetLight.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetLight.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9db952339d5138bb).

  **Further reading:** [DevDocs: glGetLightiv](https://devdocs.io/opengl~2.1/glgetlight.xml#glGetLightiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetLightxOES`](../../docs/core_catalog/bindings/image.lm2#L16872)

  **Call shape [`glGetLightxOES`](../../docs/core_catalog/bindings/image.lm2#L16872):**

  ```lm2
  image\gpu\sdl\glGetLightxOES(input_light input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5576) · [LMX adapter: image.lm2:16863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16863) · [gl.xml:14028](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14028)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_72723ceee78da0a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMaterialfv`](../../docs/core_catalog/bindings/image.lm2#L16988)

  **Call shape [`glGetMaterialfv`](../../docs/core_catalog/bindings/image.lm2#L16988):**

  ```lm2
  image\gpu\sdl\glGetMaterialfv(input_face input_pname input_params)
  ```

  Source: [SDL_opengl.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1220) · [LMX adapter: image.lm2:16977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16977) · [glGetMaterial.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMaterial.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1544ee857b04ae00).

  **Further reading:** [DevDocs: glGetMaterialfv](https://devdocs.io/opengl~2.1/glgetmaterial.xml#glGetMaterialfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMaterialiv`](../../docs/core_catalog/bindings/image.lm2#L17298)

  **Call shape [`glGetMaterialiv`](../../docs/core_catalog/bindings/image.lm2#L17298):**

  ```lm2
  image\gpu\sdl\glGetMaterialiv(input_face input_pname input_params)
  ```

  Source: [SDL_opengl.h:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1221) · [LMX adapter: image.lm2:17287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17287) · [glGetMaterial.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMaterial.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f012fd47dbb8265d).

  **Further reading:** [DevDocs: glGetMaterialiv](https://devdocs.io/opengl~2.1/glgetmaterial.xml#glGetMaterialiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMaterialxOES`](../../docs/core_catalog/bindings/image.lm2#L14495)

  **Call shape [`glGetMaterialxOES`](../../docs/core_catalog/bindings/image.lm2#L14495):**

  ```lm2
  image\gpu\sdl\glGetMaterialxOES(input_face input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5578) · [LMX adapter: image.lm2:14486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14486) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca6ec4ceb63518a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightEnviSGIX`](../../docs/core_catalog/bindings/image.lm2#L19145)

  **Call shape [`glLightEnviSGIX`](../../docs/core_catalog/bindings/image.lm2#L19145):**

  ```lm2
  image\gpu\sdl\glLightEnviSGIX(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:12721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12721) · [LMX adapter: image.lm2:19120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19120)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2138216ec12e8390).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightModelf`](../../docs/core_catalog/bindings/image.lm2#L18672)

  **Call shape [`glLightModelf`](../../docs/core_catalog/bindings/image.lm2#L18672):**

  ```lm2
  image\gpu\sdl\glLightModelf(input_pname input_param)
  ```

  Source: [SDL_opengl.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1210) · [LMX adapter: image.lm2:18656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18656) · [glLightModel.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLightModel.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_189270896166ab1a).

  **Further reading:** [DevDocs: glLightModelf](https://devdocs.io/opengl~2.1/gllightmodel.xml#glLightModelf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightModelfv`](../../docs/core_catalog/bindings/image.lm2#L26664)

  **Call shape [`glLightModelfv`](../../docs/core_catalog/bindings/image.lm2#L26664):**

  ```lm2
  image\gpu\sdl\glLightModelfv(input_pname input_params)
  ```

  Source: [SDL_opengl.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1212) · [LMX adapter: image.lm2:26648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26648) · [glLightModel.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLightModel.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1cd0324ee6dff66f).

  **Further reading:** [DevDocs: glLightModelfv](https://devdocs.io/opengl~2.1/gllightmodel.xml#glLightModelfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightModeli`](../../docs/core_catalog/bindings/image.lm2#L19208)

  **Call shape [`glLightModeli`](../../docs/core_catalog/bindings/image.lm2#L19208):**

  ```lm2
  image\gpu\sdl\glLightModeli(input_pname input_param)
  ```

  Source: [SDL_opengl.h:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1211) · [LMX adapter: image.lm2:19193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19193) · [glLightModel.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLightModel.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de4dc32b91e913ca).

  **Further reading:** [DevDocs: glLightModeli](https://devdocs.io/opengl~2.1/gllightmodel.xml#glLightModeli) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightModeliv`](../../docs/core_catalog/bindings/image.lm2#L26896)

  **Call shape [`glLightModeliv`](../../docs/core_catalog/bindings/image.lm2#L26896):**

  ```lm2
  image\gpu\sdl\glLightModeliv(input_pname input_params)
  ```

  Source: [SDL_opengl.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1213) · [LMX adapter: image.lm2:26880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26880) · [glLightModel.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLightModel.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_237b3fb13c68aa56).

  **Further reading:** [DevDocs: glLightModeliv](https://devdocs.io/opengl~2.1/gllightmodel.xml#glLightModeliv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightModelxOES`](../../docs/core_catalog/bindings/image.lm2#L18450)

  **Call shape [`glLightModelxOES`](../../docs/core_catalog/bindings/image.lm2#L18450):**

  ```lm2
  image\gpu\sdl\glLightModelxOES(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5538) · [LMX adapter: image.lm2:18437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18437)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ecbb68aaae4723a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightModelxvOES`](../../docs/core_catalog/bindings/image.lm2#L26450)

  **Call shape [`glLightModelxvOES`](../../docs/core_catalog/bindings/image.lm2#L26450):**

  ```lm2
  image\gpu\sdl\glLightModelxvOES(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5539) · [LMX adapter: image.lm2:26437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26437)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa793fe76cd55dcd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightf`](../../docs/core_catalog/bindings/image.lm2#L14616)

  **Call shape [`glLightf`](../../docs/core_catalog/bindings/image.lm2#L14616):**

  ```lm2
  image\gpu\sdl\glLightf(input_light input_pname input_param)
  ```

  Source: [SDL_opengl.h:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1198) · [LMX adapter: image.lm2:14603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14603) · [glLight.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLight.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_29afa7a06e0739a8).

  **Further reading:** [DevDocs: glLightf](https://devdocs.io/opengl~2.1/gllight.xml#glLightf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightfv`](../../docs/core_catalog/bindings/image.lm2#L17931)

  **Call shape [`glLightfv`](../../docs/core_catalog/bindings/image.lm2#L17931):**

  ```lm2
  image\gpu\sdl\glLightfv(input_light input_pname input_params)
  ```

  Source: [SDL_opengl.h:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1200) · [LMX adapter: image.lm2:17917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17917) · [glLight.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLight.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e9b46075daeaf9ad).

  **Further reading:** [DevDocs: glLightfv](https://devdocs.io/opengl~2.1/gllight.xml#glLightfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLighti`](../../docs/core_catalog/bindings/image.lm2#L14780)

  **Call shape [`glLighti`](../../docs/core_catalog/bindings/image.lm2#L14780):**

  ```lm2
  image\gpu\sdl\glLighti(input_light input_pname input_param)
  ```

  Source: [SDL_opengl.h:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1199) · [LMX adapter: image.lm2:14767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14767) · [glLight.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLight.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f6b5a65814c92fcf).

  **Further reading:** [DevDocs: glLighti](https://devdocs.io/opengl~2.1/gllight.xml#glLighti) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightiv`](../../docs/core_catalog/bindings/image.lm2#L18122)

  **Call shape [`glLightiv`](../../docs/core_catalog/bindings/image.lm2#L18122):**

  ```lm2
  image\gpu\sdl\glLightiv(input_light input_pname input_params)
  ```

  Source: [SDL_opengl.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1202) · [LMX adapter: image.lm2:18108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18108) · [glLight.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLight.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a8af5ed9af337f70).

  **Further reading:** [DevDocs: glLightiv](https://devdocs.io/opengl~2.1/gllight.xml#glLightiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightxOES`](../../docs/core_catalog/bindings/image.lm2#L14515)

  **Call shape [`glLightxOES`](../../docs/core_catalog/bindings/image.lm2#L14515):**

  ```lm2
  image\gpu\sdl\glLightxOES(input_light input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5540) · [LMX adapter: image.lm2:14506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14506) · [gl.xml:17251](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17251)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c21fd1a98948aa6b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLightxvOES`](../../docs/core_catalog/bindings/image.lm2#L17827)

  **Call shape [`glLightxvOES`](../../docs/core_catalog/bindings/image.lm2#L17827):**

  ```lm2
  image\gpu\sdl\glLightxvOES(input_light input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5541) · [LMX adapter: image.lm2:17818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17818) · [gl.xml:17263](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17263)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d135fe5b355b13da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMaterialf`](../../docs/core_catalog/bindings/image.lm2#L14586)

  **Call shape [`glMaterialf`](../../docs/core_catalog/bindings/image.lm2#L14586):**

  ```lm2
  image\gpu\sdl\glMaterialf(input_face input_pname input_param)
  ```

  Source: [SDL_opengl.h:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1215) · [LMX adapter: image.lm2:14575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14575) · [glMaterial.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMaterial.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa1b486347122064).

  **Further reading:** [DevDocs: glMaterialf](https://devdocs.io/opengl~2.1/glmaterial.xml#glMaterialf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMaterialfv`](../../docs/core_catalog/bindings/image.lm2#L17900)

  **Call shape [`glMaterialfv`](../../docs/core_catalog/bindings/image.lm2#L17900):**

  ```lm2
  image\gpu\sdl\glMaterialfv(input_face input_pname input_params)
  ```

  Source: [SDL_opengl.h:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1217) · [LMX adapter: image.lm2:17889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17889) · [glMaterial.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMaterial.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_030eac80613da420).

  **Further reading:** [DevDocs: glMaterialfv](https://devdocs.io/opengl~2.1/glmaterial.xml#glMaterialfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMateriali`](../../docs/core_catalog/bindings/image.lm2#L14750)

  **Call shape [`glMateriali`](../../docs/core_catalog/bindings/image.lm2#L14750):**

  ```lm2
  image\gpu\sdl\glMateriali(input_face input_pname input_param)
  ```

  Source: [SDL_opengl.h:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1216) · [LMX adapter: image.lm2:14739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14739) · [glMaterial.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMaterial.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6da5831c8ac07732).

  **Further reading:** [DevDocs: glMateriali](https://devdocs.io/opengl~2.1/glmaterial.xml#glMateriali) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMaterialiv`](../../docs/core_catalog/bindings/image.lm2#L18091)

  **Call shape [`glMaterialiv`](../../docs/core_catalog/bindings/image.lm2#L18091):**

  ```lm2
  image\gpu\sdl\glMaterialiv(input_face input_pname input_params)
  ```

  Source: [SDL_opengl.h:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1218) · [LMX adapter: image.lm2:18080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18080) · [glMaterial.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMaterial.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_555032c428a68d87).

  **Further reading:** [DevDocs: glMaterialiv](https://devdocs.io/opengl~2.1/glmaterial.xml#glMaterialiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMaterialxOES`](../../docs/core_catalog/bindings/image.lm2#L14502)

  **Call shape [`glMaterialxOES`](../../docs/core_catalog/bindings/image.lm2#L14502):**

  ```lm2
  image\gpu\sdl\glMaterialxOES(input_face input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5544) · [LMX adapter: image.lm2:14486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14486) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce672b9fbdcd3735).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMaterialxvOES`](../../docs/core_catalog/bindings/image.lm2#L17814)

  **Call shape [`glMaterialxvOES`](../../docs/core_catalog/bindings/image.lm2#L17814):**

  ```lm2
  image\gpu\sdl\glMaterialxvOES(input_face input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:5545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5545) · [LMX adapter: image.lm2:17805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17805) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dd08367b3502eca3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-raster-state-raster"></a>
### Rasterization and multisampling

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `factor`, `units`, `clamp`, `bias` | In PolygonOffset, depth-offset scale, constant term and clamp. In LineStipple, factor is the repeat count for each bit of the 16-bit line pattern. |
| `face`, `mode`, `width` | Polygon face/rendering mode or line width. |
| `mask`, `maskNumber`, `invert`, `value`, `samples`, `fixedsamplelocations` | Sample mask/index, inversion/coverage fraction, sample count and fixed sample-location setting. |
| `pname`, `param`, `params`, `target`, `index`, `val`, `v` | Selected raster/sample-state parameter, index and value or output array. |
| `plane`, `equation`, `color`, `depth`, `origin`, `interp`, `pattern` | Plane and equation, color/depth interpolation mode, coordinate origin or raster pattern. |
| `bufSize`, `internalformat`, `count`, `n`, `components`, `dst`, `swizzle`, `operation` | Array capacity/format, component count and swizzle/operation settings for the selected extension. |

- [`image\gpu\glClipControl`](../../docs/core_catalog/bindings/image.lm2#L5049)

  **Call shape [`glClipControl`](../../docs/core_catalog/bindings/image.lm2#L5049):**

  ```lm2
  image\gpu\sdl\glClipControl(input_origin input_depth)
  ```

  Source: [SDL_opengl_glext.h:3017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3017) · [LMX adapter: image.lm2:5041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5041) · [glClipControl.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClipControl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56db0392efd380b8).

  **Further reading:** [DevDocs: glClipControl](https://devdocs.io/opengl~4/glclipcontrol.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClipControlEXT`](../../docs/core_catalog/bindings/image.lm2#L5061)

  **Call shape [`glClipControlEXT`](../../docs/core_catalog/bindings/image.lm2#L5061):**

  ```lm2
  image\gpu\sdl\glClipControlEXT(input_origin input_depth)
  ```

  Source: [SDL_opengles2_gl2ext.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1184) · [LMX adapter: image.lm2:5053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5053) · [glClipControl.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClipControl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a5c998228a92149b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClipPlane`](../../docs/core_catalog/bindings/image.lm2#L26309)

  **Call shape [`glClipPlane`](../../docs/core_catalog/bindings/image.lm2#L26309):**

  ```lm2
  image\gpu\sdl\glClipPlane(input_plane input_equation)
  ```

  Source: [SDL_opengl.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-827) · [LMX adapter: image.lm2:26300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26300) · [glClipPlane.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glClipPlane.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2485526b433063fe).

  **Further reading:** [DevDocs: glClipPlane](https://devdocs.io/opengl~2.1/glclipplane.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClipPlanefOES`](../../docs/core_catalog/bindings/image.lm2#L26572)

  **Call shape [`glClipPlanefOES`](../../docs/core_catalog/bindings/image.lm2#L26572):**

  ```lm2
  image\gpu\sdl\glClipPlanefOES(input_plane input_equation)
  ```

  Source: [SDL_opengl_glext.h:5655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5655) · [LMX adapter: image.lm2:26565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26565) · [gl.xml:8764](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8764)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91f9b944ad4540eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClipPlanexOES`](../../docs/core_catalog/bindings/image.lm2#L26433)

  **Call shape [`glClipPlanexOES`](../../docs/core_catalog/bindings/image.lm2#L26433):**

  ```lm2
  image\gpu\sdl\glClipPlanexOES(input_plane input_equation)
  ```

  Source: [SDL_opengl_glext.h:5528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5528) · [LMX adapter: image.lm2:26426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26426) · [gl.xml:8780](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8780)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_abc6be66a55e1b5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCoverageMaskNV`](../../docs/core_catalog/bindings/image.lm2#L3756)

  **Call shape [`glCoverageMaskNV`](../../docs/core_catalog/bindings/image.lm2#L3756):**

  ```lm2
  image\gpu\sdl\glCoverageMaskNV(input_mask)
  ```

  Source: [SDL_opengles2_gl2ext.h:2747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2747) · [LMX adapter: image.lm2:3751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3751) · [gl.xml:10418](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10418)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_320250911ccc7ad0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCoverageModulationNV`](../../docs/core_catalog/bindings/image.lm2#L4664)

  **Call shape [`glCoverageModulationNV`](../../docs/core_catalog/bindings/image.lm2#L4664):**

  ```lm2
  image\gpu\sdl\glCoverageModulationNV(input_components)
  ```

  Source: [SDL_opengl_glext.h:10388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10388) · [LMX adapter: image.lm2:4659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4659) · [gl.xml:10422](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10422)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3305567a665bc9d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCoverageModulationTableNV`](../../docs/core_catalog/bindings/image.lm2#L30672)

  **Call shape [`glCoverageModulationTableNV`](../../docs/core_catalog/bindings/image.lm2#L30672):**

  ```lm2
  image\gpu\sdl\glCoverageModulationTableNV(input_n input_v)
  ```

  Source: [SDL_opengl_glext.h:10386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10386) · [LMX adapter: image.lm2:30665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30665) · [gl.xml:10426](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10426)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_20928ded19d4064d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCoverageOperationNV`](../../docs/core_catalog/bindings/image.lm2#L5028)

  **Call shape [`glCoverageOperationNV`](../../docs/core_catalog/bindings/image.lm2#L5028):**

  ```lm2
  image\gpu\sdl\glCoverageOperationNV(input_operation)
  ```

  Source: [SDL_opengles2_gl2ext.h:2748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2748) · [LMX adapter: image.lm2:5023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5023) · [gl.xml:10431](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10431)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc4fc9e4f194d965).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCullFace`](../../docs/core_catalog/bindings/image.lm2#L4952)

  **Call shape [`glCullFace`](../../docs/core_catalog/bindings/image.lm2#L4952):**

  ```lm2
  image\gpu\sdl\glCullFace(input_mode)
  ```

  Source: [SDL_opengl.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-803) · [LMX adapter: image.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4932) · [glCullFace.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCullFace.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f6121489ae1d5f9).

  **Further reading:** [DevDocs: glCullFace](https://devdocs.io/opengl~4/glcullface.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCullParameterdvEXT`](../../docs/core_catalog/bindings/image.lm2#L25972)

  **Call shape [`glCullParameterdvEXT`](../../docs/core_catalog/bindings/image.lm2#L25972):**

  ```lm2
  image\gpu\sdl\glCullParameterdvEXT(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7051) · [LMX adapter: image.lm2:25965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25965)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4642df6c3a4c15d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCullParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L26054)

  **Call shape [`glCullParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L26054):**

  ```lm2
  image\gpu\sdl\glCullParameterfvEXT(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7052) · [LMX adapter: image.lm2:26047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26047)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e4d34afa946beec4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFragmentCoverageColorNV`](../../docs/core_catalog/bindings/image.lm2#L8430)

  **Call shape [`glFragmentCoverageColorNV`](../../docs/core_catalog/bindings/image.lm2#L8430):**

  ```lm2
  image\gpu\sdl\glFragmentCoverageColorNV(input_color)
  ```

  Source: [SDL_opengl_glext.h:10319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10319) · [LMX adapter: image.lm2:8425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8425) · [gl.xml:12366](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12366)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ca3d042fba7bdfe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFrontFace`](../../docs/core_catalog/bindings/image.lm2#L4967)

  **Call shape [`glFrontFace`](../../docs/core_catalog/bindings/image.lm2#L4967):**

  ```lm2
  image\gpu\sdl\glFrontFace(input_mode)
  ```

  Source: [SDL_opengl.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-805) · [LMX adapter: image.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4932) · [glFrontFace.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFrontFace.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_812015f94d5b828d).

  **Further reading:** [DevDocs: glFrontFace](https://devdocs.io/opengl~4/glfrontface.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetClipPlane`](../../docs/core_catalog/bindings/image.lm2#L25961)

  **Call shape [`glGetClipPlane`](../../docs/core_catalog/bindings/image.lm2#L25961):**

  ```lm2
  image\gpu\sdl\glGetClipPlane(input_plane input_equation)
  ```

  Source: [SDL_opengl.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-829) · [LMX adapter: image.lm2:25951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25951) · [glGetClipPlane.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetClipPlane.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b55083be7641d3b).

  **Further reading:** [DevDocs: glGetClipPlane](https://devdocs.io/opengl~2.1/glgetclipplane.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetClipPlanefOES`](../../docs/core_catalog/bindings/image.lm2#L26032)

  **Call shape [`glGetClipPlanefOES`](../../docs/core_catalog/bindings/image.lm2#L26032):**

  ```lm2
  image\gpu\sdl\glGetClipPlanefOES(input_plane input_equation)
  ```

  Source: [SDL_opengl_glext.h:5658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5658) · [LMX adapter: image.lm2:26025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26025) · [gl.xml:13292](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13292)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_932bc69ae29170ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetClipPlanexOES`](../../docs/core_catalog/bindings/image.lm2#L25996)

  **Call shape [`glGetClipPlanexOES`](../../docs/core_catalog/bindings/image.lm2#L25996):**

  ```lm2
  image\gpu\sdl\glGetClipPlanexOES(input_plane input_equation)
  ```

  Source: [SDL_opengl_glext.h:5534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5534) · [LMX adapter: image.lm2:25989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25989) · [gl.xml:13303](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13303)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d63cdc154ba14a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCoverageModulationTableNV`](../../docs/core_catalog/bindings/image.lm2#L30204)

  **Call shape [`glGetCoverageModulationTableNV`](../../docs/core_catalog/bindings/image.lm2#L30204):**

  ```lm2
  image\gpu\sdl\glGetCoverageModulationTableNV(input_bufSize input_v)
  ```

  Source: [SDL_opengl_glext.h:10387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10387) · [LMX adapter: image.lm2:30197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30197) · [gl.xml:13521](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13521)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5dde15399840bee7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetInternalformatSampleivNV`](../../docs/core_catalog/bindings/image.lm2#L15872)

  **Call shape [`glGetInternalformatSampleivNV`](../../docs/core_catalog/bindings/image.lm2#L15872):**

  ```lm2
  image\gpu\sdl\glGetInternalformatSampleivNV(input_target input_internalformat input_samples input_pname input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:10642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10642) · [LMX adapter: image.lm2:15857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15857) · [gl.xml:13971](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13971)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea12fd5179aab86f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultisamplefv`](../../docs/core_catalog/bindings/image.lm2#L25300)

  **Call shape [`glGetMultisamplefv`](../../docs/core_catalog/bindings/image.lm2#L25300):**

  ```lm2
  image\gpu\sdl\glGetMultisamplefv(input_pname input_index input_val)
  ```

  Source: [SDL_opengl_glext.h:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1786) · [LMX adapter: image.lm2:25291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25291) · [glGetMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32af1971fa7bb17d).

  **Further reading:** [DevDocs: glGetMultisamplefv](https://devdocs.io/opengl~4/glgetmultisample.xhtml#glGetMultisamplefv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultisamplefvNV`](../../docs/core_catalog/bindings/image.lm2#L25307)

  **Call shape [`glGetMultisamplefvNV`](../../docs/core_catalog/bindings/image.lm2#L25307):**

  ```lm2
  image\gpu\sdl\glGetMultisamplefvNV(input_pname input_index input_val)
  ```

  Source: [SDL_opengl_glext.h:10253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10253) · [LMX adapter: image.lm2:25291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25291) · [glGetMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b97989ca05f5476).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L48524)

  **Call shape [`glGetPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L48524):**

  ```lm2
  image\gpu\sdl\glGetPolygonStipple(input_mask)
  ```

  Source: [SDL_opengl.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-819) · [LMX adapter: image.lm2:48519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48519) · [glGetPolygonStipple.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetPolygonStipple.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a11223ab5b061a4).

  **Further reading:** [DevDocs: glGetPolygonStipple](https://devdocs.io/opengl~2.1/glgetpolygonstipple.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L30239)

  **Call shape [`glGetnPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L30239):**

  ```lm2
  image\gpu\sdl\glGetnPolygonStipple(input_bufSize input_pattern)
  ```

  Source: [SDL_opengl_glext.h:3132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3132) · [LMX adapter: image.lm2:30232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30232) · [gl.xml:16378](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16378)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_113a8b11d4cb1cee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnPolygonStippleARB`](../../docs/core_catalog/bindings/image.lm2#L30245)

  **Call shape [`glGetnPolygonStippleARB`](../../docs/core_catalog/bindings/image.lm2#L30245):**

  ```lm2
  image\gpu\sdl\glGetnPolygonStippleARB(input_bufSize input_pattern)
  ```

  Source: [SDL_opengl_glext.h:4273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4273) · [LMX adapter: image.lm2:30232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30232) · [gl.xml:16383](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16383)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_60e5f07dfbd2c27e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMinSampleShading`](../../docs/core_catalog/bindings/image.lm2#L6625)

  **Call shape [`glMinSampleShading`](../../docs/core_catalog/bindings/image.lm2#L6625):**

  ```lm2
  image\gpu\sdl\glMinSampleShading(input_value)
  ```

  Source: [SDL_opengl_glext.h:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2055) · [LMX adapter: image.lm2:6620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6620) · [glMinSampleShading.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMinSampleShading.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1adf07c75e2141fd).

  **Further reading:** [DevDocs: glMinSampleShading](https://devdocs.io/opengl~4/glminsampleshading.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMinSampleShadingARB`](../../docs/core_catalog/bindings/image.lm2#L6630)

  **Call shape [`glMinSampleShadingARB`](../../docs/core_catalog/bindings/image.lm2#L6630):**

  ```lm2
  image\gpu\sdl\glMinSampleShadingARB(input_value)
  ```

  Source: [SDL_opengl_glext.h:4312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4312) · [LMX adapter: image.lm2:6620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6620) · [glMinSampleShading.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMinSampleShading.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e16a2acce1287148).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMinSampleShadingOES`](../../docs/core_catalog/bindings/image.lm2#L6639)

  **Call shape [`glMinSampleShadingOES`](../../docs/core_catalog/bindings/image.lm2#L6639):**

  ```lm2
  image\gpu\sdl\glMinSampleShadingOES(input_value)
  ```

  Source: [SDL_opengles2_gl2ext.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-475) · [LMX adapter: image.lm2:6634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6634) · [glMinSampleShading.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMinSampleShading.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9fb43e9b6e5df181).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPolygonMode`](../../docs/core_catalog/bindings/image.lm2#L4710)

  **Call shape [`glPolygonMode`](../../docs/core_catalog/bindings/image.lm2#L4710):**

  ```lm2
  image\gpu\sdl\glPolygonMode(input_face input_mode)
  ```

  Source: [SDL_opengl.h:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-813) · [LMX adapter: image.lm2:4691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4691) · [glPolygonMode.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPolygonMode.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_908a641b94a1062d).

  **Further reading:** [DevDocs: glPolygonMode](https://devdocs.io/opengl~4/glpolygonmode.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPolygonModeNV`](../../docs/core_catalog/bindings/image.lm2#L4723)

  **Call shape [`glPolygonModeNV`](../../docs/core_catalog/bindings/image.lm2#L4723):**

  ```lm2
  image\gpu\sdl\glPolygonModeNV(input_face input_mode)
  ```

  Source: [SDL_opengles2_gl2ext.h:3524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3524) · [LMX adapter: image.lm2:4714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4714) · [glPolygonMode.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPolygonMode.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a7522e6a5748e8e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPolygonOffset`](../../docs/core_catalog/bindings/image.lm2#L6069)

  **Call shape [`glPolygonOffset`](../../docs/core_catalog/bindings/image.lm2#L6069):**

  ```lm2
  image\gpu\sdl\glPolygonOffset(input_factor input_units)
  ```

  Source: [SDL_opengl.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-815) · [LMX adapter: image.lm2:6060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6060) · [glPolygonOffset.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPolygonOffset.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1c242300853ff8e5).

  **Further reading:** [DevDocs: glPolygonOffset](https://devdocs.io/opengl~4/glpolygonoffset.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPolygonOffsetClamp`](../../docs/core_catalog/bindings/image.lm2#L6036)

  **Call shape [`glPolygonOffsetClamp`](../../docs/core_catalog/bindings/image.lm2#L6036):**

  ```lm2
  image\gpu\sdl\glPolygonOffsetClamp(input_factor input_units input_clamp)
  ```

  Source: [SDL_opengl_glext.h:3174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3174) · [LMX adapter: image.lm2:6025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6025) · [glPolygonOffsetClamp.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPolygonOffsetClamp.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_355ddcf3ed431f69).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPolygonOffsetClampEXT`](../../docs/core_catalog/bindings/image.lm2#L6045)

  **Call shape [`glPolygonOffsetClampEXT`](../../docs/core_catalog/bindings/image.lm2#L6045):**

  ```lm2
  image\gpu\sdl\glPolygonOffsetClampEXT(input_factor input_units input_clamp)
  ```

  Source: [SDL_opengl_glext.h:8291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8291) · [LMX adapter: image.lm2:6025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6025) · [glPolygonOffsetClamp.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPolygonOffsetClamp.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0aca5835d4cb9f5a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPolygonOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L6007)

  **Call shape [`glPolygonOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L6007):**

  ```lm2
  image\gpu\sdl\glPolygonOffsetEXT(input_factor input_bias)
  ```

  Source: [SDL_opengl_glext.h:8282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8282) · [LMX adapter: image.lm2:6000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6000) · [gl.xml:20502](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20502)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8b3b1775d9c376a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPolygonOffsetxOES`](../../docs/core_catalog/bindings/image.lm2#L5605)

  **Call shape [`glPolygonOffsetxOES`](../../docs/core_catalog/bindings/image.lm2#L5605):**

  ```lm2
  image\gpu\sdl\glPolygonOffsetxOES(input_factor input_units)
  ```

  Source: [SDL_opengl_glext.h:5552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5552) · [LMX adapter: image.lm2:5598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5598) · [gl.xml:20513](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20513)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c30ae2b0c567ab17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L50223)

  **Call shape [`glPolygonStipple`](../../docs/core_catalog/bindings/image.lm2#L50223):**

  ```lm2
  image\gpu\sdl\glPolygonStipple(input_mask)
  ```

  Source: [SDL_opengl.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-817) · [LMX adapter: image.lm2:50217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50217) · [glPolygonStipple.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glPolygonStipple.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28b71425305a957b).

  **Further reading:** [DevDocs: glPolygonStipple](https://devdocs.io/opengl~2.1/glpolygonstipple.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSampleCoverage`](../../docs/core_catalog/bindings/image.lm2#L12708)

  **Call shape [`glSampleCoverage`](../../docs/core_catalog/bindings/image.lm2#L12708):**

  ```lm2
  image\gpu\sdl\glSampleCoverage(input_value input_invert)
  ```

  Source: [SDL_opengl.h:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2800) · [LMX adapter: image.lm2:12699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12699) · [glSampleCoverage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSampleCoverage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dcc4db00ed961e96).

  **Further reading:** [DevDocs: glSampleCoverage](https://devdocs.io/opengl~4/glsamplecoverage.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSampleCoverageARB`](../../docs/core_catalog/bindings/image.lm2#L27416)

  **Call shape [`glSampleCoverageARB`](../../docs/core_catalog/bindings/image.lm2#L27416):**

  ```lm2
  image\gpu\sdl\glSampleCoverageARB(input_value input_invert)
  ```

  Source: [SDL_opengl_glext.h:4009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4009) · [LMX adapter: image.lm2:27407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27407) · [glSampleCoverage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSampleCoverage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_25811555d38f8724).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSampleMapATI`](../../docs/core_catalog/bindings/image.lm2#L42351)

  **Call shape [`glSampleMapATI`](../../docs/core_catalog/bindings/image.lm2#L42351):**

  ```lm2
  image\gpu\sdl\glSampleMapATI(input_dst input_interp input_swizzle)
  ```

  Source: [SDL_opengl_glext.h:6510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6510) · [LMX adapter: image.lm2:42342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42342) · [gl.xml:22879](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22879)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8bc63a322c57f019).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSampleMaskEXT`](../../docs/core_catalog/bindings/image.lm2#L12689)

  **Call shape [`glSampleMaskEXT`](../../docs/core_catalog/bindings/image.lm2#L12689):**

  ```lm2
  image\gpu\sdl\glSampleMaskEXT(input_value input_invert)
  ```

  Source: [SDL_opengl_glext.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8160) · [LMX adapter: image.lm2:12682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12682) · [gl.xml:22885](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22885)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ddc05b5578d9fbf3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSampleMaskIndexedNV`](../../docs/core_catalog/bindings/image.lm2#L31421)

  **Call shape [`glSampleMaskIndexedNV`](../../docs/core_catalog/bindings/image.lm2#L31421):**

  ```lm2
  image\gpu\sdl\glSampleMaskIndexedNV(input_index input_mask)
  ```

  Source: [SDL_opengl_glext.h:10254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10254) · [LMX adapter: image.lm2:31414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31414) · [gl.xml:22890](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22890)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_588c6119b85d91f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSampleMaskSGIS`](../../docs/core_catalog/bindings/image.lm2#L12695)

  **Call shape [`glSampleMaskSGIS`](../../docs/core_catalog/bindings/image.lm2#L12695):**

  ```lm2
  image\gpu\sdl\glSampleMaskSGIS(input_value input_invert)
  ```

  Source: [SDL_opengl_glext.h:12419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12419) · [LMX adapter: image.lm2:12682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12682) · [gl.xml:22895](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22895)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_028d1a2fc672ed4e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSampleMaski`](../../docs/core_catalog/bindings/image.lm2#L31432)

  **Call shape [`glSampleMaski`](../../docs/core_catalog/bindings/image.lm2#L31432):**

  ```lm2
  image\gpu\sdl\glSampleMaski(input_maskNumber input_mask)
  ```

  Source: [SDL_opengl_glext.h:1787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1787) · [LMX adapter: image.lm2:31425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31425) · [glSampleMaski.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSampleMaski.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c318bd28f95fcb69).

  **Further reading:** [DevDocs: glSampleMaski](https://devdocs.io/opengl~4/glsamplemaski.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSamplePatternEXT`](../../docs/core_catalog/bindings/image.lm2#L5070)

  **Call shape [`glSamplePatternEXT`](../../docs/core_catalog/bindings/image.lm2#L5070):**

  ```lm2
  image\gpu\sdl\glSamplePatternEXT(input_pattern)
  ```

  Source: [SDL_opengl_glext.h:8161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8161) · [LMX adapter: image.lm2:5065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5065) · [gl.xml:22907](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22907)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f65f89aec08f9c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSamplePatternSGIS`](../../docs/core_catalog/bindings/image.lm2#L5075)

  **Call shape [`glSamplePatternSGIS`](../../docs/core_catalog/bindings/image.lm2#L5075):**

  ```lm2
  image\gpu\sdl\glSamplePatternSGIS(input_pattern)
  ```

  Source: [SDL_opengl_glext.h:12420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12420) · [LMX adapter: image.lm2:5065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5065) · [gl.xml:22911](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22911)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f5e48070d8134f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConservativeRasterParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L18703)

  **Call shape [`glConservativeRasterParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L18703):**

  ```lm2
  image\gpu\sdl\glConservativeRasterParameterfNV(input_pname input_value)
  ```

  Source: [SDL_opengl_glext.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10099) · [LMX adapter: image.lm2:18696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18696) · [gl.xml:9780](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9780)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_821719bfe9eafbc3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glConservativeRasterParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L19133)

  **Call shape [`glConservativeRasterParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L19133):**

  ```lm2
  image\gpu\sdl\glConservativeRasterParameteriNV(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:10115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10115) · [LMX adapter: image.lm2:19120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19120)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_762411638fcde026).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLineStipple`](../../docs/core_catalog/bindings/image.lm2#L29573)

  **Call shape [`glLineStipple`](../../docs/core_catalog/bindings/image.lm2#L29573):**

  ```lm2
  image\gpu\sdl\glLineStipple(input_factor input_pattern)
  ```

  Source: [SDL_opengl.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-811) · [LMX adapter: image.lm2:29563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29563) · [glLineStipple.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glLineStipple.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_02a3183d82095834).

  **Further reading:** [DevDocs: glLineStipple](https://devdocs.io/opengl~2.1/gllinestipple.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLineWidth`](../../docs/core_catalog/bindings/image.lm2#L6657)

  **Call shape [`glLineWidth`](../../docs/core_catalog/bindings/image.lm2#L6657):**

  ```lm2
  image\gpu\sdl\glLineWidth(input_width)
  ```

  <a id="worked-capi_d2ad1de2e9bf2907"></a>
  **LMX example · `glLineWidth`**

  Count calls to `glLineWidth` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glLineWidth(width)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-809) · [LMX adapter: image.lm2:6652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6652) · [glLineWidth.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glLineWidth.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d2ad1de2e9bf2907).

  **Further reading:** [DevDocs: glLineWidth](https://devdocs.io/opengl~4/gllinewidth.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLineWidthxOES`](../../docs/core_catalog/bindings/image.lm2#L5817)

  **Call shape [`glLineWidthxOES`](../../docs/core_catalog/bindings/image.lm2#L5817):**

  ```lm2
  image\gpu\sdl\glLineWidthxOES(input_width)
  ```

  Source: [SDL_opengl_glext.h:5542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5542) · [LMX adapter: image.lm2:5812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5812) · [gl.xml:17284](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17284)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d9c178f1f2f3e9d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameterf`](../../docs/core_catalog/bindings/image.lm2#L18619)

  **Call shape [`glPointParameterf`](../../docs/core_catalog/bindings/image.lm2#L18619):**

  ```lm2
  image\gpu\sdl\glPointParameterf(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-716) · [LMX adapter: image.lm2:18587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18587) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28be38e17ee62bd2).

  **Further reading:** [DevDocs: glPointParameterf](https://devdocs.io/opengl~4/glpointparameter.xhtml#glPointParameterf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameterfARB`](../../docs/core_catalog/bindings/image.lm2#L18626)

  **Call shape [`glPointParameterfARB`](../../docs/core_catalog/bindings/image.lm2#L18626):**

  ```lm2
  image\gpu\sdl\glPointParameterfARB(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:4194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4194) · [LMX adapter: image.lm2:18587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18587) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3092a427d3fed988).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L18633)

  **Call shape [`glPointParameterfEXT`](../../docs/core_catalog/bindings/image.lm2#L18633):**

  ```lm2
  image\gpu\sdl\glPointParameterfEXT(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:8270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8270) · [LMX adapter: image.lm2:18587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18587) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4a1afd1f12e5c0d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameterfSGIS`](../../docs/core_catalog/bindings/image.lm2#L18640)

  **Call shape [`glPointParameterfSGIS`](../../docs/core_catalog/bindings/image.lm2#L18640):**

  ```lm2
  image\gpu\sdl\glPointParameterfSGIS(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:12467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12467) · [LMX adapter: image.lm2:18587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18587) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_222c257dd11bc433).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameterfv`](../../docs/core_catalog/bindings/image.lm2#L26614)

  **Call shape [`glPointParameterfv`](../../docs/core_catalog/bindings/image.lm2#L26614):**

  ```lm2
  image\gpu\sdl\glPointParameterfv(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-717) · [LMX adapter: image.lm2:26587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26587) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_83c5f3ae444c1c59).

  **Further reading:** [DevDocs: glPointParameterfv](https://devdocs.io/opengl~4/glpointparameter.xhtml#glPointParameterfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L26622)

  **Call shape [`glPointParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L26622):**

  ```lm2
  image\gpu\sdl\glPointParameterfvARB(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:4195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4195) · [LMX adapter: image.lm2:26587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26587) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23d8ea99a13dbb5e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L26630)

  **Call shape [`glPointParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L26630):**

  ```lm2
  image\gpu\sdl\glPointParameterfvEXT(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8271) · [LMX adapter: image.lm2:26587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26587) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1525ddc24fab2a0f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L26638)

  **Call shape [`glPointParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L26638):**

  ```lm2
  image\gpu\sdl\glPointParameterfvSGIS(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12468) · [LMX adapter: image.lm2:26587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26587) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f6d7f4fa01311fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameteri`](../../docs/core_catalog/bindings/image.lm2#L19164)

  **Call shape [`glPointParameteri`](../../docs/core_catalog/bindings/image.lm2#L19164):**

  ```lm2
  image\gpu\sdl\glPointParameteri(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-718) · [LMX adapter: image.lm2:19120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19120) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_609b7085c40c4a57).

  **Further reading:** [DevDocs: glPointParameteri](https://devdocs.io/opengl~4/glpointparameter.xhtml#glPointParameteri) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L19171)

  **Call shape [`glPointParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L19171):**

  ```lm2
  image\gpu\sdl\glPointParameteriNV(input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:11142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11142) · [LMX adapter: image.lm2:19120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19120) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a6841e959a331ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameteriv`](../../docs/core_catalog/bindings/image.lm2#L26862)

  **Call shape [`glPointParameteriv`](../../docs/core_catalog/bindings/image.lm2#L26862):**

  ```lm2
  image\gpu\sdl\glPointParameteriv(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-719) · [LMX adapter: image.lm2:26835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26835) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_706d522c31030c3a).

  **Further reading:** [DevDocs: glPointParameteriv](https://devdocs.io/opengl~4/glpointparameter.xhtml#glPointParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L26870)

  **Call shape [`glPointParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L26870):**

  ```lm2
  image\gpu\sdl\glPointParameterivNV(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11143) · [LMX adapter: image.lm2:26835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26835) · [glPointParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e89e17a84d682c74).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L26461)

  **Call shape [`glPointParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L26461):**

  ```lm2
  image\gpu\sdl\glPointParameterxvOES(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5550) · [LMX adapter: image.lm2:26454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26454)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e93358131e35748).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRasterSamplesEXT`](../../docs/core_catalog/bindings/image.lm2#L31587)

  **Call shape [`glRasterSamplesEXT`](../../docs/core_catalog/bindings/image.lm2#L31587):**

  ```lm2
  image\gpu\sdl\glRasterSamplesEXT(input_samples input_fixedsamplelocations)
  ```

  Source: [SDL_opengl_glext.h:8321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8321) · [LMX adapter: image.lm2:31580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31580) · [gl.xml:22336](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22336)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_338cc919d69ac2a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-raster-state-color"></a>
### Colors and write masks

**Arguments**

Packed `*P*ui` forms pass one `uint`; `*P*uiv` passes its address. `type` selects packing.

| Parameters | Meaning and use |
| --- | --- |
| `r`, `g`, `b`, `a`, `red`, `green`, `blue`, `alpha`, `color`, `v` | Color components, vector or packed value. In ColorMask, components enable writing the corresponding channels. |
| `index`, `clamp` | Color-buffer index or color-range clamping mode. |
| `target`, `table`, `pname`, `params`, `format`, `internalformat`, `internalFormat`, `type` | Color table/property and transferred component format. |
| `data`, `count`, `size`, `stride`, `bufSize`, `start`, `width`, `x`, `y` | Color array, record count/size, byte stride, output capacity and copy region. |
| `components`, `op`, `value` | Component set and color-accumulation operation with factor value. |

- [`image\gpu\glAccum`](../../docs/core_catalog/bindings/image.lm2#L18583)

  **Call shape [`glAccum`](../../docs/core_catalog/bindings/image.lm2#L18583):**

  ```lm2
  image\gpu\sdl\glAccum(input_op input_value)
  ```

  Source: [SDL_opengl.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-898) · [LMX adapter: image.lm2:18574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18574) · [glAccum.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glAccum.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0aa43c860d64dc2f).

  **Further reading:** [DevDocs: glAccum](https://devdocs.io/opengl~2.1/glaccum.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAccumxOES`](../../docs/core_catalog/bindings/image.lm2#L18433)

  **Call shape [`glAccumxOES`](../../docs/core_catalog/bindings/image.lm2#L18433):**

  ```lm2
  image\gpu\sdl\glAccumxOES(input_op input_value)
  ```

  Source: [SDL_opengl_glext.h:5560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5560) · [LMX adapter: image.lm2:18426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18426) · [gl.xml:7217](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7217)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_47f028d34c5cea76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClampColor`](../../docs/core_catalog/bindings/image.lm2#L5292)

  **Call shape [`glClampColor`](../../docs/core_catalog/bindings/image.lm2#L5292):**

  ```lm2
  image\gpu\sdl\glClampColor(input_target input_clamp)
  ```

  Source: [SDL_opengl_glext.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1514) · [LMX adapter: image.lm2:5285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5285) · [glClampColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClampColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b1dc2d4e775c6f6b).

  **Further reading:** [DevDocs: glClampColor](https://devdocs.io/opengl~4/glclampcolor.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClampColorARB`](../../docs/core_catalog/bindings/image.lm2#L5298)

  **Call shape [`glClampColorARB`](../../docs/core_catalog/bindings/image.lm2#L5298):**

  ```lm2
  image\gpu\sdl\glClampColorARB(input_target input_clamp)
  ```

  Source: [SDL_opengl_glext.h:3290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3290) · [LMX adapter: image.lm2:5285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5285) · [glClampColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClampColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab47468aaf4eeb82).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearAccum`](../../docs/core_catalog/bindings/image.lm2#L6288)

  Accumulation Buffer

  **Call shape [`glClearAccum`](../../docs/core_catalog/bindings/image.lm2#L6288):**

  ```lm2
  image\gpu\sdl\glClearAccum(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-892) · [LMX adapter: image.lm2:6272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6272) · [SDL_opengl.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-896) · [LMX adapter: image.lm2:6272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6272)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f246fdf7faae376).

  **Further reading:** [DevDocs: glClearAccum](https://devdocs.io/opengl~2.1/glclearaccum.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearAccumxOES`](../../docs/core_catalog/bindings/image.lm2#L5689)

  **Call shape [`glClearAccumxOES`](../../docs/core_catalog/bindings/image.lm2#L5689):**

  ```lm2
  image\gpu\sdl\glClearAccumxOES(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl_glext.h:5563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5563) · [LMX adapter: image.lm2:5662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5662) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b00fa4435fbea0fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearColor`](../../docs/core_catalog/bindings/image.lm2#L4120)

  **Call shape [`glClearColor`](../../docs/core_catalog/bindings/image.lm2#L4120):**

  ```lm2
  image\gpu\sdl\glClearColor(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-789) · [LMX adapter: image.lm2:4097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4097) · [glClearColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d03808138e7a5b5d).

  **Further reading:** [DevDocs: glClearColor](https://devdocs.io/opengl~4/glclearcolor.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearColorIiEXT`](../../docs/core_catalog/bindings/image.lm2#L7316)

  **Call shape [`glClearColorIiEXT`](../../docs/core_catalog/bindings/image.lm2#L7316):**

  ```lm2
  image\gpu\sdl\glClearColorIiEXT(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl_glext.h:8827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8827) · [LMX adapter: image.lm2:7305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7305) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_148f01c2b50a8bb4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearColorIuiEXT`](../../docs/core_catalog/bindings/image.lm2#L9174)

  **Call shape [`glClearColorIuiEXT`](../../docs/core_catalog/bindings/image.lm2#L9174):**

  ```lm2
  image\gpu\sdl\glClearColorIuiEXT(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl_glext.h:8828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8828) · [LMX adapter: image.lm2:9163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9163) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c329ae29f6887114).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearColorxOES`](../../docs/core_catalog/bindings/image.lm2#L5701)

  **Call shape [`glClearColorxOES`](../../docs/core_catalog/bindings/image.lm2#L5701):**

  ```lm2
  image\gpu\sdl\glClearColorxOES(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl_glext.h:5526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5526) · [LMX adapter: image.lm2:5662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5662) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dccb8a2736fd048b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3b`](../../docs/core_catalog/bindings/image.lm2#L3897)

  **Call shape [`glColor3b`](../../docs/core_catalog/bindings/image.lm2#L3897):**

  ```lm2
  image\gpu\sdl\glColor3b(input_red input_green input_blue)
  ```

  Source: [SDL_opengl.h:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1029) · [LMX adapter: image.lm2:3888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3888) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_337ddf9629e8513b).

  **Further reading:** [DevDocs: glColor3b](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3b) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3bv`](../../docs/core_catalog/bindings/image.lm2#L49038)

  **Call shape [`glColor3bv`](../../docs/core_catalog/bindings/image.lm2#L49038):**

  ```lm2
  image\gpu\sdl\glColor3bv(input_v)
  ```

  <a id="worked-capi_92ed648f877a3f9b"></a>
  **LMX example · `glColor3bv`**

  Count calls to `glColor3bv` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glColor3bv(v)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1056) · [LMX adapter: image.lm2:49032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49032) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92ed648f877a3f9b).

  **Further reading:** [DevDocs: glColor3bv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3bv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3d`](../../docs/core_catalog/bindings/image.lm2#L4299)

  **Call shape [`glColor3d`](../../docs/core_catalog/bindings/image.lm2#L4299):**

  ```lm2
  image\gpu\sdl\glColor3d(input_red input_green input_blue)
  ```

  Source: [SDL_opengl.h:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1030) · [LMX adapter: image.lm2:4290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4290) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b694add004abe01).

  **Further reading:** [DevDocs: glColor3d](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3dv`](../../docs/core_catalog/bindings/image.lm2#L49228)

  **Call shape [`glColor3dv`](../../docs/core_catalog/bindings/image.lm2#L49228):**

  ```lm2
  image\gpu\sdl\glColor3dv(input_v)
  ```

  Source: [SDL_opengl.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1057) · [LMX adapter: image.lm2:49222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49222) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f1f52ae079eecb0e).

  **Further reading:** [DevDocs: glColor3dv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3f`](../../docs/core_catalog/bindings/image.lm2#L6330)

  **Call shape [`glColor3f`](../../docs/core_catalog/bindings/image.lm2#L6330):**

  ```lm2
  image\gpu\sdl\glColor3f(input_red input_green input_blue)
  ```

  Source: [SDL_opengl.h:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1031) · [LMX adapter: image.lm2:6321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6321) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_917766fea51aec52).

  **Further reading:** [DevDocs: glColor3f](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3fv`](../../docs/core_catalog/bindings/image.lm2#L49695)

  **Call shape [`glColor3fv`](../../docs/core_catalog/bindings/image.lm2#L49695):**

  ```lm2
  image\gpu\sdl\glColor3fv(input_v)
  ```

  Source: [SDL_opengl.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1058) · [LMX adapter: image.lm2:49689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49689) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3a1321d935cc1bf).

  **Further reading:** [DevDocs: glColor3fv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3hNV`](../../docs/core_catalog/bindings/image.lm2#L6893)

  **Call shape [`glColor3hNV`](../../docs/core_catalog/bindings/image.lm2#L6893):**

  ```lm2
  image\gpu\sdl\glColor3hNV(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:10593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10593) · [LMX adapter: image.lm2:6884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6884) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d70aa675057ae63d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3hvNV`](../../docs/core_catalog/bindings/image.lm2#L49795)

  **Call shape [`glColor3hvNV`](../../docs/core_catalog/bindings/image.lm2#L49795):**

  ```lm2
  image\gpu\sdl\glColor3hvNV(input_v)
  ```

  Source: [SDL_opengl_glext.h:10594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10594) · [LMX adapter: image.lm2:49790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49790) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b06edec0f9fbe93d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3i`](../../docs/core_catalog/bindings/image.lm2#L7365)

  **Call shape [`glColor3i`](../../docs/core_catalog/bindings/image.lm2#L7365):**

  ```lm2
  image\gpu\sdl\glColor3i(input_red input_green input_blue)
  ```

  Source: [SDL_opengl.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1032) · [LMX adapter: image.lm2:7356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7356) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7bdc10921ef7575c).

  **Further reading:** [DevDocs: glColor3i](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3iv`](../../docs/core_catalog/bindings/image.lm2#L49951)

  **Call shape [`glColor3iv`](../../docs/core_catalog/bindings/image.lm2#L49951):**

  ```lm2
  image\gpu\sdl\glColor3iv(input_v)
  ```

  Source: [SDL_opengl.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1059) · [LMX adapter: image.lm2:49945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49945) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_089f82d08f6b0fa9).

  **Further reading:** [DevDocs: glColor3iv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3s`](../../docs/core_catalog/bindings/image.lm2#L7734)

  **Call shape [`glColor3s`](../../docs/core_catalog/bindings/image.lm2#L7734):**

  ```lm2
  image\gpu\sdl\glColor3s(input_red input_green input_blue)
  ```

  Source: [SDL_opengl.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1033) · [LMX adapter: image.lm2:7725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7725) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d6955b9bef1d83b).

  **Further reading:** [DevDocs: glColor3s](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3sv`](../../docs/core_catalog/bindings/image.lm2#L50120)

  **Call shape [`glColor3sv`](../../docs/core_catalog/bindings/image.lm2#L50120):**

  ```lm2
  image\gpu\sdl\glColor3sv(input_v)
  ```

  Source: [SDL_opengl.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1060) · [LMX adapter: image.lm2:50114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50114) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5d9e841602777f42).

  **Further reading:** [DevDocs: glColor3sv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3ub`](../../docs/core_catalog/bindings/image.lm2#L8153)

  **Call shape [`glColor3ub`](../../docs/core_catalog/bindings/image.lm2#L8153):**

  ```lm2
  image\gpu\sdl\glColor3ub(input_red input_green input_blue)
  ```

  Source: [SDL_opengl.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1034) · [LMX adapter: image.lm2:8144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8144) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19a68644d8b6fdc2).

  **Further reading:** [DevDocs: glColor3ub](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3ub) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3ubv`](../../docs/core_catalog/bindings/image.lm2#L50247)

  **Call shape [`glColor3ubv`](../../docs/core_catalog/bindings/image.lm2#L50247):**

  ```lm2
  image\gpu\sdl\glColor3ubv(input_v)
  ```

  Source: [SDL_opengl.h:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1061) · [LMX adapter: image.lm2:50241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50241) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a50d895c86c13633).

  **Further reading:** [DevDocs: glColor3ubv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3ubv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3ui`](../../docs/core_catalog/bindings/image.lm2#L9223)

  **Call shape [`glColor3ui`](../../docs/core_catalog/bindings/image.lm2#L9223):**

  ```lm2
  image\gpu\sdl\glColor3ui(input_red input_green input_blue)
  ```

  Source: [SDL_opengl.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1035) · [LMX adapter: image.lm2:9214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9214) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7500938d6f7fe841).

  **Further reading:** [DevDocs: glColor3ui](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3ui) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3uiv`](../../docs/core_catalog/bindings/image.lm2#L50287)

  **Call shape [`glColor3uiv`](../../docs/core_catalog/bindings/image.lm2#L50287):**

  ```lm2
  image\gpu\sdl\glColor3uiv(input_v)
  ```

  Source: [SDL_opengl.h:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1062) · [LMX adapter: image.lm2:50281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50281) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2b12c95cc87617f0).

  **Further reading:** [DevDocs: glColor3uiv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3uiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3us`](../../docs/core_catalog/bindings/image.lm2#L9677)

  **Call shape [`glColor3us`](../../docs/core_catalog/bindings/image.lm2#L9677):**

  ```lm2
  image\gpu\sdl\glColor3us(input_red input_green input_blue)
  ```

  Source: [SDL_opengl.h:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1036) · [LMX adapter: image.lm2:9668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9668) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_218ed8b0d7b8d4d8).

  **Further reading:** [DevDocs: glColor3us](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3us) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3usv`](../../docs/core_catalog/bindings/image.lm2#L50327)

  **Call shape [`glColor3usv`](../../docs/core_catalog/bindings/image.lm2#L50327):**

  ```lm2
  image\gpu\sdl\glColor3usv(input_v)
  ```

  Source: [SDL_opengl.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1063) · [LMX adapter: image.lm2:50321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50321) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e610db77a7df2c0f).

  **Further reading:** [DevDocs: glColor3usv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor3usv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3xOES`](../../docs/core_catalog/bindings/image.lm2#L5722)

  **Call shape [`glColor3xOES`](../../docs/core_catalog/bindings/image.lm2#L5722):**

  ```lm2
  image\gpu\sdl\glColor3xOES(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:5564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5564) · [LMX adapter: image.lm2:5713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5713) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1b1f26294b7ba95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor3xvOES`](../../docs/core_catalog/bindings/image.lm2#L49319)

  **Call shape [`glColor3xvOES`](../../docs/core_catalog/bindings/image.lm2#L49319):**

  ```lm2
  image\gpu\sdl\glColor3xvOES(input_components)
  ```

  Source: [SDL_opengl_glext.h:5565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5565) · [LMX adapter: image.lm2:49314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49314) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b2499e1ba9621a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4b`](../../docs/core_catalog/bindings/image.lm2#L3864)

  **Call shape [`glColor4b`](../../docs/core_catalog/bindings/image.lm2#L3864):**

  ```lm2
  image\gpu\sdl\glColor4b(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl.h:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1038) · [LMX adapter: image.lm2:3852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3852) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0526b41494c20d63).

  **Further reading:** [DevDocs: glColor4b](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4b) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4bv`](../../docs/core_catalog/bindings/image.lm2#L49044)

  **Call shape [`glColor4bv`](../../docs/core_catalog/bindings/image.lm2#L49044):**

  ```lm2
  image\gpu\sdl\glColor4bv(input_v)
  ```

  Source: [SDL_opengl.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1065) · [LMX adapter: image.lm2:49032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49032) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0aafba2a4eeffa18).

  **Further reading:** [DevDocs: glColor4bv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4bv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4d`](../../docs/core_catalog/bindings/image.lm2#L4266)

  **Call shape [`glColor4d`](../../docs/core_catalog/bindings/image.lm2#L4266):**

  ```lm2
  image\gpu\sdl\glColor4d(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl.h:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1040) · [LMX adapter: image.lm2:4254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4254) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_963e7692fd4085d7).

  **Further reading:** [DevDocs: glColor4d](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4dv`](../../docs/core_catalog/bindings/image.lm2#L49234)

  **Call shape [`glColor4dv`](../../docs/core_catalog/bindings/image.lm2#L49234):**

  ```lm2
  image\gpu\sdl\glColor4dv(input_v)
  ```

  Source: [SDL_opengl.h:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1066) · [LMX adapter: image.lm2:49222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49222) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c7d6417709d49a8).

  **Further reading:** [DevDocs: glColor4dv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4dv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4f`](../../docs/core_catalog/bindings/image.lm2#L6297)

  **Call shape [`glColor4f`](../../docs/core_catalog/bindings/image.lm2#L6297):**

  ```lm2
  image\gpu\sdl\glColor4f(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1042) · [LMX adapter: image.lm2:6272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6272) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5cc0ae1adc903864).

  **Further reading:** [DevDocs: glColor4f](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4f) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4fv`](../../docs/core_catalog/bindings/image.lm2#L49701)

  **Call shape [`glColor4fv`](../../docs/core_catalog/bindings/image.lm2#L49701):**

  ```lm2
  image\gpu\sdl\glColor4fv(input_v)
  ```

  Source: [SDL_opengl.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1067) · [LMX adapter: image.lm2:49689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49689) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3b0854479c61e57).

  **Further reading:** [DevDocs: glColor4fv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4fv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4hNV`](../../docs/core_catalog/bindings/image.lm2#L6880)

  **Call shape [`glColor4hNV`](../../docs/core_catalog/bindings/image.lm2#L6880):**

  ```lm2
  image\gpu\sdl\glColor4hNV(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl_glext.h:10595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10595) · [LMX adapter: image.lm2:6869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6869) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_51343c3f9f726ee1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4hvNV`](../../docs/core_catalog/bindings/image.lm2#L49800)

  **Call shape [`glColor4hvNV`](../../docs/core_catalog/bindings/image.lm2#L49800):**

  ```lm2
  image\gpu\sdl\glColor4hvNV(input_v)
  ```

  Source: [SDL_opengl_glext.h:10596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10596) · [LMX adapter: image.lm2:49790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49790) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c20c0f9cadd95a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4i`](../../docs/core_catalog/bindings/image.lm2#L7332)

  **Call shape [`glColor4i`](../../docs/core_catalog/bindings/image.lm2#L7332):**

  ```lm2
  image\gpu\sdl\glColor4i(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1044) · [LMX adapter: image.lm2:7320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7320) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9ee2e61191583d09).

  **Further reading:** [DevDocs: glColor4i](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4i) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4iv`](../../docs/core_catalog/bindings/image.lm2#L49957)

  **Call shape [`glColor4iv`](../../docs/core_catalog/bindings/image.lm2#L49957):**

  ```lm2
  image\gpu\sdl\glColor4iv(input_v)
  ```

  Source: [SDL_opengl.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1068) · [LMX adapter: image.lm2:49945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49945) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b740c7ca8e18acc).

  **Further reading:** [DevDocs: glColor4iv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4iv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4s`](../../docs/core_catalog/bindings/image.lm2#L7701)

  **Call shape [`glColor4s`](../../docs/core_catalog/bindings/image.lm2#L7701):**

  ```lm2
  image\gpu\sdl\glColor4s(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl.h:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1046) · [LMX adapter: image.lm2:7689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7689) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c9932cb0919508a).

  **Further reading:** [DevDocs: glColor4s](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4s) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4sv`](../../docs/core_catalog/bindings/image.lm2#L50126)

  **Call shape [`glColor4sv`](../../docs/core_catalog/bindings/image.lm2#L50126):**

  ```lm2
  image\gpu\sdl\glColor4sv(input_v)
  ```

  Source: [SDL_opengl.h:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1069) · [LMX adapter: image.lm2:50114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50114) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_65f91ef09c70b55b).

  **Further reading:** [DevDocs: glColor4sv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4sv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4ub`](../../docs/core_catalog/bindings/image.lm2#L8120)

  **Call shape [`glColor4ub`](../../docs/core_catalog/bindings/image.lm2#L8120):**

  ```lm2
  image\gpu\sdl\glColor4ub(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl.h:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1048) · [LMX adapter: image.lm2:8108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8108) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d42371f4485d735).

  **Further reading:** [DevDocs: glColor4ub](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4ub) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4ubv`](../../docs/core_catalog/bindings/image.lm2#L50253)

  **Call shape [`glColor4ubv`](../../docs/core_catalog/bindings/image.lm2#L50253):**

  ```lm2
  image\gpu\sdl\glColor4ubv(input_v)
  ```

  Source: [SDL_opengl.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1070) · [LMX adapter: image.lm2:50241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50241) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_159d986dd11da50d).

  **Further reading:** [DevDocs: glColor4ubv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4ubv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4ui`](../../docs/core_catalog/bindings/image.lm2#L9190)

  **Call shape [`glColor4ui`](../../docs/core_catalog/bindings/image.lm2#L9190):**

  ```lm2
  image\gpu\sdl\glColor4ui(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1050) · [LMX adapter: image.lm2:9178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9178) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a7793030a1a25b2e).

  **Further reading:** [DevDocs: glColor4ui](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4ui) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4uiv`](../../docs/core_catalog/bindings/image.lm2#L50293)

  **Call shape [`glColor4uiv`](../../docs/core_catalog/bindings/image.lm2#L50293):**

  ```lm2
  image\gpu\sdl\glColor4uiv(input_v)
  ```

  Source: [SDL_opengl.h:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1071) · [LMX adapter: image.lm2:50281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50281) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2ff4505377c4c707).

  **Further reading:** [DevDocs: glColor4uiv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4uiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4us`](../../docs/core_catalog/bindings/image.lm2#L9644)

  **Call shape [`glColor4us`](../../docs/core_catalog/bindings/image.lm2#L9644):**

  ```lm2
  image\gpu\sdl\glColor4us(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1052) · [LMX adapter: image.lm2:9632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9632) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_052126233ddec51e).

  **Further reading:** [DevDocs: glColor4us](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4us) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4usv`](../../docs/core_catalog/bindings/image.lm2#L50333)

  **Call shape [`glColor4usv`](../../docs/core_catalog/bindings/image.lm2#L50333):**

  ```lm2
  image\gpu\sdl\glColor4usv(input_v)
  ```

  Source: [SDL_opengl.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1072) · [LMX adapter: image.lm2:50321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-50321) · [glColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e6e49f8a6a7f89a1).

  **Further reading:** [DevDocs: glColor4usv](https://devdocs.io/opengl~2.1/glcolor.xml#glColor4usv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4xOES`](../../docs/core_catalog/bindings/image.lm2#L5709)

  **Call shape [`glColor4xOES`](../../docs/core_catalog/bindings/image.lm2#L5709):**

  ```lm2
  image\gpu\sdl\glColor4xOES(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl_glext.h:5529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5529) · [LMX adapter: image.lm2:5662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5662) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a347f8338c5fb479).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColor4xvOES`](../../docs/core_catalog/bindings/image.lm2#L49324)

  **Call shape [`glColor4xvOES`](../../docs/core_catalog/bindings/image.lm2#L49324):**

  ```lm2
  image\gpu\sdl\glColor4xvOES(input_components)
  ```

  Source: [SDL_opengl_glext.h:5566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5566) · [LMX adapter: image.lm2:49314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49314) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b05076d5388ab5ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorFormatNV`](../../docs/core_catalog/bindings/image.lm2#L27778)

  **Call shape [`glColorFormatNV`](../../docs/core_catalog/bindings/image.lm2#L27778):**

  ```lm2
  image\gpu\sdl\glColorFormatNV(input_size input_type input_stride)
  ```

  Source: [SDL_opengl_glext.h:11920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11920) · [LMX adapter: image.lm2:27769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27769) · [gl.xml:9100](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9100)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_69c160029f0da13c).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorMask`](../../docs/core_catalog/bindings/image.lm2#L3790)

  **Call shape [`glColorMask`](../../docs/core_catalog/bindings/image.lm2#L3790):**

  ```lm2
  image\gpu\sdl\glColorMask(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl.h:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-795) · [LMX adapter: image.lm2:3775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3775) · [glColorMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glColorMask.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d48b7d750e180bb2).

  **Further reading:** [DevDocs: glColorMask](https://devdocs.io/opengl~4/glcolormask.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorMaskIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L31609)

  **Call shape [`glColorMaskIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L31609):**

  ```lm2
  image\gpu\sdl\glColorMaskIndexedEXT(input_index input_r input_g input_b input_a)
  ```

  Source: [SDL_opengl_glext.h:7617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7617) · [LMX adapter: image.lm2:31592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31592) · [glColorMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glColorMask.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3e85777bab0b4856).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorMaski`](../../docs/core_catalog/bindings/image.lm2#L31622)

  **Call shape [`glColorMaski`](../../docs/core_catalog/bindings/image.lm2#L31622):**

  ```lm2
  image\gpu\sdl\glColorMaski(input_index input_r input_g input_b input_a)
  ```

  Source: [SDL_opengl_glext.h:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1502) · [LMX adapter: image.lm2:31592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31592) · [glColorMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glColorMask.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fd69ac61eef30b65).

  **Further reading:** [DevDocs: glColorMaski](https://devdocs.io/opengl~4/glcolormask.xhtml#glColorMaski) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorMaskiEXT`](../../docs/core_catalog/bindings/image.lm2#L31643)

  **Call shape [`glColorMaskiEXT`](../../docs/core_catalog/bindings/image.lm2#L31643):**

  ```lm2
  image\gpu\sdl\glColorMaskiEXT(input_index input_r input_g input_b input_a)
  ```

  Source: [SDL_opengles2_gl2ext.h:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1370) · [LMX adapter: image.lm2:31626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31626) · [glColorMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glColorMask.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_15e8566269f9641f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorMaskiOES`](../../docs/core_catalog/bindings/image.lm2#L31656)

  **Call shape [`glColorMaskiOES`](../../docs/core_catalog/bindings/image.lm2#L31656):**

  ```lm2
  image\gpu\sdl\glColorMaskiOES(input_index input_r input_g input_b input_a)
  ```

  Source: [SDL_opengles2_gl2ext.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-324) · [LMX adapter: image.lm2:31626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31626) · [glColorMask.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glColorMask.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5846896d1c9d49a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorP3ui`](../../docs/core_catalog/bindings/image.lm2#L23801)

  **Call shape [`glColorP3ui`](../../docs/core_catalog/bindings/image.lm2#L23801):**

  ```lm2
  image\gpu\sdl\glColorP3ui(input_type input_color)
  ```

  Source: [SDL_opengl_glext.h:1920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1920) · [LMX adapter: image.lm2:23794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23794) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ec2138c19e8ccdca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorP3uiv`](../../docs/core_catalog/bindings/image.lm2#L27266)

  **Call shape [`glColorP3uiv`](../../docs/core_catalog/bindings/image.lm2#L27266):**

  ```lm2
  image\gpu\sdl\glColorP3uiv(input_type input_color)
  ```

  Source: [SDL_opengl_glext.h:1921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1921) · [LMX adapter: image.lm2:27259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27259) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b2f4493f5606b72).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorP4ui`](../../docs/core_catalog/bindings/image.lm2#L23807)

  **Call shape [`glColorP4ui`](../../docs/core_catalog/bindings/image.lm2#L23807):**

  ```lm2
  image\gpu\sdl\glColorP4ui(input_type input_color)
  ```

  Source: [SDL_opengl_glext.h:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1922) · [LMX adapter: image.lm2:23794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23794) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_447ddc4842a4f76a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorP4uiv`](../../docs/core_catalog/bindings/image.lm2#L27272)

  **Call shape [`glColorP4uiv`](../../docs/core_catalog/bindings/image.lm2#L27272):**

  ```lm2
  image\gpu\sdl\glColorP4uiv(input_type input_color)
  ```

  Source: [SDL_opengl_glext.h:1923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1923) · [LMX adapter: image.lm2:27259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-27259) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a7020cae7a960d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorSubTable`](../../docs/core_catalog/bindings/image.lm2#L22801)

  **Call shape [`glColorSubTable`](../../docs/core_catalog/bindings/image.lm2#L22801):**

  ```lm2
  image\gpu\sdl\glColorSubTable(input_target input_start input_count input_format input_type input_data)
  ```

  Source: [SDL_opengl.h:2378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2378) · [LMX adapter: image.lm2:22778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22778) · [glColorSubTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorSubTable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35485bdcbcd3297b).

  **Further reading:** [DevDocs: glColorSubTable](https://devdocs.io/opengl~2.1/glcolorsubtable.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorSubTableEXT`](../../docs/core_catalog/bindings/image.lm2#L22773)

  **Call shape [`glColorSubTableEXT`](../../docs/core_catalog/bindings/image.lm2#L22773):**

  ```lm2
  image\gpu\sdl\glColorSubTableEXT(input_target input_start input_count input_format input_type input_data)
  ```

  Source: [SDL_opengl_glext.h:6894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6894) · [LMX adapter: image.lm2:22750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22750) · [glColorSubTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorSubTable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_916f41e1630c8354).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorTable`](../../docs/core_catalog/bindings/image.lm2#L15852)

  GL_ARB_imaging

  **Call shape [`glColorTable`](../../docs/core_catalog/bindings/image.lm2#L15852):**

  ```lm2
  image\gpu\sdl\glColorTable(input_target input_internalformat input_width input_format input_type input_table)
  ```

  Source: [SDL_opengl.h:2291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2291) · [LMX adapter: image.lm2:15822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15822) · [SDL_opengl.h:2374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2374) · [LMX adapter: image.lm2:15822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15822)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3b9482d31bab161b).

  **Further reading:** [DevDocs: glColorTable](https://devdocs.io/opengl~2.1/glcolortable.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorTableEXT`](../../docs/core_catalog/bindings/image.lm2#L15720)

  **Call shape [`glColorTableEXT`](../../docs/core_catalog/bindings/image.lm2#L15720):**

  ```lm2
  image\gpu\sdl\glColorTableEXT(input_target input_internalFormat input_width input_format input_type input_table)
  ```

  Source: [SDL_opengl_glext.h:8215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8215) · [LMX adapter: image.lm2:15691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15691) · [glColorTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorTable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e7e835c181de833).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorTableParameterfv`](../../docs/core_catalog/bindings/image.lm2#L18008)

  **Call shape [`glColorTableParameterfv`](../../docs/core_catalog/bindings/image.lm2#L18008):**

  ```lm2
  image\gpu\sdl\glColorTableParameterfv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2386) · [LMX adapter: image.lm2:17997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17997) · [glColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorTableParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6b9452d44bb4399).

  **Further reading:** [DevDocs: glColorTableParameterfv](https://devdocs.io/opengl~2.1/glcolortableparameter.xml#glColorTableParameterfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorTableParameterfvSGI`](../../docs/core_catalog/bindings/image.lm2#L17959)

  **Call shape [`glColorTableParameterfvSGI`](../../docs/core_catalog/bindings/image.lm2#L17959):**

  ```lm2
  image\gpu\sdl\glColorTableParameterfvSGI(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:13006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13006) · [LMX adapter: image.lm2:17948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17948) · [glColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorTableParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_255e9f2f61191a81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorTableParameteriv`](../../docs/core_catalog/bindings/image.lm2#L18216)

  **Call shape [`glColorTableParameteriv`](../../docs/core_catalog/bindings/image.lm2#L18216):**

  ```lm2
  image\gpu\sdl\glColorTableParameteriv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2383) · [LMX adapter: image.lm2:18205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18205) · [glColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorTableParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c4ffa1d07ebdb257).

  **Further reading:** [DevDocs: glColorTableParameteriv](https://devdocs.io/opengl~2.1/glcolortableparameter.xml#glColorTableParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorTableParameterivSGI`](../../docs/core_catalog/bindings/image.lm2#L18137)

  **Call shape [`glColorTableParameterivSGI`](../../docs/core_catalog/bindings/image.lm2#L18137):**

  ```lm2
  image\gpu\sdl\glColorTableParameterivSGI(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:13007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13007) · [LMX adapter: image.lm2:18126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18126) · [glColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorTableParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bf55600f7bb681ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L15785)

  **Call shape [`glColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L15785):**

  ```lm2
  image\gpu\sdl\glColorTableSGI(input_target input_internalformat input_width input_format input_type input_table)
  ```

  Source: [SDL_opengl_glext.h:13005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13005) · [LMX adapter: image.lm2:15756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15756) · [glColorTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glColorTable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8b34b4cdfac6caa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyColorSubTable`](../../docs/core_catalog/bindings/image.lm2#L22745)

  **Call shape [`glCopyColorSubTable`](../../docs/core_catalog/bindings/image.lm2#L22745):**

  ```lm2
  image\gpu\sdl\glCopyColorSubTable(input_target input_start input_x input_y input_width)
  ```

  Source: [SDL_opengl.h:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2389) · [LMX adapter: image.lm2:22731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22731) · [glCopyColorSubTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyColorSubTable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb61109d9bc3d45a).

  **Further reading:** [DevDocs: glCopyColorSubTable](https://devdocs.io/opengl~2.1/glcopycolorsubtable.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyColorSubTableEXT`](../../docs/core_catalog/bindings/image.lm2#L22727)

  **Call shape [`glCopyColorSubTableEXT`](../../docs/core_catalog/bindings/image.lm2#L22727):**

  ```lm2
  image\gpu\sdl\glCopyColorSubTableEXT(input_target input_start input_x input_y input_width)
  ```

  Source: [SDL_opengl_glext.h:6895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6895) · [LMX adapter: image.lm2:22713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22713) · [glCopyColorSubTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyColorSubTable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f86a85faf001d4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyColorTable`](../../docs/core_catalog/bindings/image.lm2#L15352)

  **Call shape [`glCopyColorTable`](../../docs/core_catalog/bindings/image.lm2#L15352):**

  ```lm2
  image\gpu\sdl\glCopyColorTable(input_target input_internalformat input_x input_y input_width)
  ```

  Source: [SDL_opengl.h:2392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2392) · [LMX adapter: image.lm2:15330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15330) · [glCopyColorTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyColorTable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b23fb8f43c5d51b5).

  **Further reading:** [DevDocs: glCopyColorTable](https://devdocs.io/opengl~2.1/glcopycolortable.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L15311)

  **Call shape [`glCopyColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L15311):**

  ```lm2
  image\gpu\sdl\glCopyColorTableSGI(input_target input_internalformat input_x input_y input_width)
  ```

  Source: [SDL_opengl_glext.h:13008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13008) · [LMX adapter: image.lm2:15289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15289) · [glCopyColorTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCopyColorTable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55a2331d5418ab6e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetColorTable`](../../docs/core_catalog/bindings/image.lm2#L14288)

  **Call shape [`glGetColorTable`](../../docs/core_catalog/bindings/image.lm2#L14288):**

  ```lm2
  image\gpu\sdl\glGetColorTable(input_target input_format input_type input_table)
  ```

  Source: [SDL_opengl.h:2395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2395) · [LMX adapter: image.lm2:14271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14271) · [glGetColorTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetColorTable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_739db359eaee3d98).

  **Further reading:** [DevDocs: glGetColorTable](https://devdocs.io/opengl~2.1/glgetcolortable.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetColorTableEXT`](../../docs/core_catalog/bindings/image.lm2#L14042)

  **Call shape [`glGetColorTableEXT`](../../docs/core_catalog/bindings/image.lm2#L14042):**

  ```lm2
  image\gpu\sdl\glGetColorTableEXT(input_target input_format input_type input_data)
  ```

  Source: [SDL_opengl_glext.h:8216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8216) · [LMX adapter: image.lm2:14025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14025) · [glGetColorTable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetColorTable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d5c34a51eaa0735).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetColorTableParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17129)

  **Call shape [`glGetColorTableParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17129):**

  ```lm2
  image\gpu\sdl\glGetColorTableParameterfv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2398) · [LMX adapter: image.lm2:17115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17115) · [glGetColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetColorTableParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_290b4b8307f9235f).

  **Further reading:** [DevDocs: glGetColorTableParameterfv](https://devdocs.io/opengl~2.1/glgetcolortableparameter.xml#glGetColorTableParameterfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetColorTableParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17062)

  **Call shape [`glGetColorTableParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L17062):**

  ```lm2
  image\gpu\sdl\glGetColorTableParameterfvEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8218) · [LMX adapter: image.lm2:17048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17048) · [glGetColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetColorTableParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33cbebb5d45c3346).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetColorTableParameterfvSGI`](../../docs/core_catalog/bindings/image.lm2#L17069)

  **Call shape [`glGetColorTableParameterfvSGI`](../../docs/core_catalog/bindings/image.lm2#L17069):**

  ```lm2
  image\gpu\sdl\glGetColorTableParameterfvSGI(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:13010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13010) · [LMX adapter: image.lm2:17048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17048)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f76a759c430657e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetColorTableParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17523)

  **Call shape [`glGetColorTableParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17523):**

  ```lm2
  image\gpu\sdl\glGetColorTableParameteriv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2401) · [LMX adapter: image.lm2:17509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17509) · [glGetColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetColorTableParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_856f940f090c5b03).

  **Further reading:** [DevDocs: glGetColorTableParameteriv](https://devdocs.io/opengl~2.1/glgetcolortableparameter.xml#glGetColorTableParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetColorTableParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17362)

  **Call shape [`glGetColorTableParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17362):**

  ```lm2
  image\gpu\sdl\glGetColorTableParameterivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8217) · [LMX adapter: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17332) · [glGetColorTableParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetColorTableParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e86619355ad1366a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetColorTableParameterivSGI`](../../docs/core_catalog/bindings/image.lm2#L17369)

  **Call shape [`glGetColorTableParameterivSGI`](../../docs/core_catalog/bindings/image.lm2#L17369):**

  ```lm2
  image\gpu\sdl\glGetColorTableParameterivSGI(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:13011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13011) · [LMX adapter: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17332)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb9659d7fb6e163b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L14072)

  **Call shape [`glGetColorTableSGI`](../../docs/core_catalog/bindings/image.lm2#L14072):**

  ```lm2
  image\gpu\sdl\glGetColorTableSGI(input_target input_format input_type input_table)
  ```

  Source: [SDL_opengl_glext.h:13009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13009) · [LMX adapter: image.lm2:14061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14061) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a89feba70cf0baa7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnColorTable`](../../docs/core_catalog/bindings/image.lm2#L13659)

  **Call shape [`glGetnColorTable`](../../docs/core_catalog/bindings/image.lm2#L13659):**

  ```lm2
  image\gpu\sdl\glGetnColorTable(input_target input_format input_type input_bufSize input_table)
  ```

  Source: [SDL_opengl_glext.h:3133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3133) · [LMX adapter: image.lm2:13646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13646) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb4edcf2d5802d79).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnColorTableARB`](../../docs/core_catalog/bindings/image.lm2#L13668)

  **Call shape [`glGetnColorTableARB`](../../docs/core_catalog/bindings/image.lm2#L13668):**

  ```lm2
  image\gpu\sdl\glGetnColorTableARB(input_target input_format input_type input_bufSize input_table)
  ```

  Source: [SDL_opengl_glext.h:4274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4274) · [LMX adapter: image.lm2:13646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13646) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_30cc372977d03073).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3b`](../../docs/core_catalog/bindings/image.lm2#L3877)

  **Call shape [`glSecondaryColor3b`](../../docs/core_catalog/bindings/image.lm2#L3877):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3b(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-725) · [LMX adapter: image.lm2:3868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3868) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f4e2e3bb282099e).

  **Further reading:** [DevDocs: glSecondaryColor3b](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3b) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3bEXT`](../../docs/core_catalog/bindings/image.lm2#L3884)

  **Call shape [`glSecondaryColor3bEXT`](../../docs/core_catalog/bindings/image.lm2#L3884):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3bEXT(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:8357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8357) · [LMX adapter: image.lm2:3868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3868) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a81c3b78907925e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3bv`](../../docs/core_catalog/bindings/image.lm2#L49018)

  **Call shape [`glSecondaryColor3bv`](../../docs/core_catalog/bindings/image.lm2#L49018):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3bv(input_v)
  ```

  Source: [SDL_opengl_glext.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-726) · [LMX adapter: image.lm2:49008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49008) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cfca901391ee1849).

  **Further reading:** [DevDocs: glSecondaryColor3bv](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3bv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L49023)

  **Call shape [`glSecondaryColor3bvEXT`](../../docs/core_catalog/bindings/image.lm2#L49023):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3bvEXT(input_v)
  ```

  Source: [SDL_opengl_glext.h:8358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8358) · [LMX adapter: image.lm2:49008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-49008) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4482c518b271b595).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSecondaryColor3d`](../../docs/core_catalog/bindings/image.lm2#L4279)

  **Call shape [`glSecondaryColor3d`](../../docs/core_catalog/bindings/image.lm2#L4279):**

  ```lm2
  image\gpu\sdl\glSecondaryColor3d(input_red input_green input_blue)
  ```

  Source: [SDL_opengl_glext.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-727) · [LMX adapter: image.lm2:4270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4270) · [glSecondaryColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glSecondaryColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae54b1c1e36c8900).

  **Further reading:** [DevDocs: glSecondaryColor3d](https://devdocs.io/opengl~2.1/glsecondarycolor.xml#glSecondaryColor3d) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-raster-state-enable"></a>
### Enabling and querying modes

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `cap`, `target`, `array` | Selected GPU capability or client-array kind. |
| `index` | Buffer/slot index for an indexed capability. |

- [`image\gpu\glDisable`](../../docs/core_catalog/bindings/image.lm2#L4627)

  **Call shape [`glDisable`](../../docs/core_catalog/bindings/image.lm2#L4627):**

  ```lm2
  image\gpu\sdl\glDisable(input_cap)
  ```

  Source: [SDL_opengl.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-837) · [LMX adapter: image.lm2:4622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4622) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8c11df8e33a1999b).

  **Further reading:** [DevDocs: glDisable](https://devdocs.io/opengl~4/glenable.xhtml#glDisable) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableClientState`](../../docs/core_catalog/bindings/image.lm2#L4633)

  1.1

  **Call shape [`glDisableClientState`](../../docs/core_catalog/bindings/image.lm2#L4633):**

  ```lm2
  image\gpu\sdl\glDisableClientState(input_cap)
  ```

  Source: [SDL_opengl.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-844) · [LMX adapter: image.lm2:4622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4622) · [glEnableClientState.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEnableClientState.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f7dcff799067091).

  **Further reading:** [DevDocs: glDisableClientState](https://devdocs.io/opengl~2.1/glenableclientstate.xml#glDisableClientState) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableClientStateIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L23406)

  **Call shape [`glDisableClientStateIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L23406):**

  ```lm2
  image\gpu\sdl\glDisableClientStateIndexedEXT(input_array input_index)
  ```

  Source: [SDL_opengl_glext.h:7430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7430) · [LMX adapter: image.lm2:23399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23399) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8818f97b96998c9b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableClientStateiEXT`](../../docs/core_catalog/bindings/image.lm2#L23412)

  **Call shape [`glDisableClientStateiEXT`](../../docs/core_catalog/bindings/image.lm2#L23412):**

  ```lm2
  image\gpu\sdl\glDisableClientStateiEXT(input_array input_index)
  ```

  Source: [SDL_opengl_glext.h:7517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7517) · [LMX adapter: image.lm2:23399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23399) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c6c45f0a08ea7076).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L23629)

  **Call shape [`glDisableIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L23629):**

  ```lm2
  image\gpu\sdl\glDisableIndexedEXT(input_target input_index)
  ```

  Source: [SDL_opengl_glext.h:7435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7435) · [LMX adapter: image.lm2:23622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23622) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3ff46128f153412).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisablei`](../../docs/core_catalog/bindings/image.lm2#L23635)

  **Call shape [`glDisablei`](../../docs/core_catalog/bindings/image.lm2#L23635):**

  ```lm2
  image\gpu\sdl\glDisablei(input_target input_index)
  ```

  Source: [SDL_opengl_glext.h:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1506) · [LMX adapter: image.lm2:23622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23622) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b1aada61d9391d64).

  **Further reading:** [DevDocs: glDisablei](https://devdocs.io/opengl~4/glenable.xhtml#glDisablei) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableiEXT`](../../docs/core_catalog/bindings/image.lm2#L23687)

  **Call shape [`glDisableiEXT`](../../docs/core_catalog/bindings/image.lm2#L23687):**

  ```lm2
  image\gpu\sdl\glDisableiEXT(input_target input_index)
  ```

  Source: [SDL_opengles2_gl2ext.h:1365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1365) · [LMX adapter: image.lm2:23680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23680) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7420c61e36be5966).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableiNV`](../../docs/core_catalog/bindings/image.lm2#L23693)

  **Call shape [`glDisableiNV`](../../docs/core_catalog/bindings/image.lm2#L23693):**

  ```lm2
  image\gpu\sdl\glDisableiNV(input_target input_index)
  ```

  Source: [SDL_opengles2_gl2ext.h:3746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3746) · [LMX adapter: image.lm2:23680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23680) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_37df9e44dce1bcc3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDisableiOES`](../../docs/core_catalog/bindings/image.lm2#L23699)

  **Call shape [`glDisableiOES`](../../docs/core_catalog/bindings/image.lm2#L23699):**

  ```lm2
  image\gpu\sdl\glDisableiOES(input_target input_index)
  ```

  Source: [SDL_opengles2_gl2ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-319) · [LMX adapter: image.lm2:23680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23680) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b75ae896c9c99e46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnable`](../../docs/core_catalog/bindings/image.lm2#L4638)

  **Call shape [`glEnable`](../../docs/core_catalog/bindings/image.lm2#L4638):**

  ```lm2
  image\gpu\sdl\glEnable(input_cap)
  ```

  Source: [SDL_opengl.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-835) · [LMX adapter: image.lm2:4622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4622) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8df119f41fcb55a1).

  **Further reading:** [DevDocs: glEnable](https://devdocs.io/opengl~4/glenable.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableClientState`](../../docs/core_catalog/bindings/image.lm2#L4644)

  1.1

  **Call shape [`glEnableClientState`](../../docs/core_catalog/bindings/image.lm2#L4644):**

  ```lm2
  image\gpu\sdl\glEnableClientState(input_cap)
  ```

  <a id="worked-capi_dfc473768f2f64ea"></a>
  **LMX example · `glEnableClientState`**

  Call `glEnableClientState` only after a settings change.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glEnableClientState(cap)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  Source: [SDL_opengl.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-842) · [LMX adapter: image.lm2:4622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4622) · [glEnableClientState.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glEnableClientState.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dfc473768f2f64ea).

  **Further reading:** [DevDocs: glEnableClientState](https://devdocs.io/opengl~2.1/glenableclientstate.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableClientStateIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L23418)

  **Call shape [`glEnableClientStateIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L23418):**

  ```lm2
  image\gpu\sdl\glEnableClientStateIndexedEXT(input_array input_index)
  ```

  Source: [SDL_opengl_glext.h:7429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7429) · [LMX adapter: image.lm2:23399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23399) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_befad0a2b4298ffd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableClientStateiEXT`](../../docs/core_catalog/bindings/image.lm2#L23424)

  **Call shape [`glEnableClientStateiEXT`](../../docs/core_catalog/bindings/image.lm2#L23424):**

  ```lm2
  image\gpu\sdl\glEnableClientStateiEXT(input_array input_index)
  ```

  Source: [SDL_opengl_glext.h:7516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7516) · [LMX adapter: image.lm2:23399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23399) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c2ea3b12be7fbd41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L23641)

  **Call shape [`glEnableIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L23641):**

  ```lm2
  image\gpu\sdl\glEnableIndexedEXT(input_target input_index)
  ```

  Source: [SDL_opengl_glext.h:7434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7434) · [LMX adapter: image.lm2:23622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23622) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2e05aae3b765765f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnablei`](../../docs/core_catalog/bindings/image.lm2#L23647)

  **Call shape [`glEnablei`](../../docs/core_catalog/bindings/image.lm2#L23647):**

  ```lm2
  image\gpu\sdl\glEnablei(input_target input_index)
  ```

  Source: [SDL_opengl_glext.h:1505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1505) · [LMX adapter: image.lm2:23622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23622) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6535bcc7c1c552c5).

  **Further reading:** [DevDocs: glEnablei](https://devdocs.io/opengl~4/glenable.xhtml#glEnablei) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableiEXT`](../../docs/core_catalog/bindings/image.lm2#L23705)

  **Call shape [`glEnableiEXT`](../../docs/core_catalog/bindings/image.lm2#L23705):**

  ```lm2
  image\gpu\sdl\glEnableiEXT(input_target input_index)
  ```

  Source: [SDL_opengles2_gl2ext.h:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1364) · [LMX adapter: image.lm2:23680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23680) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5eb54f81ce19bfaa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableiNV`](../../docs/core_catalog/bindings/image.lm2#L23711)

  **Call shape [`glEnableiNV`](../../docs/core_catalog/bindings/image.lm2#L23711):**

  ```lm2
  image\gpu\sdl\glEnableiNV(input_target input_index)
  ```

  Source: [SDL_opengles2_gl2ext.h:3745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3745) · [LMX adapter: image.lm2:23680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23680) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f164902ac081713).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEnableiOES`](../../docs/core_catalog/bindings/image.lm2#L23717)

  **Call shape [`glEnableiOES`](../../docs/core_catalog/bindings/image.lm2#L23717):**

  ```lm2
  image\gpu\sdl\glEnableiOES(input_target input_index)
  ```

  Source: [SDL_opengles2_gl2ext.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-318) · [LMX adapter: image.lm2:23680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23680) · [glEnable.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glEnable.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54b4e9e96e123445).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsEnabled`](../../docs/core_catalog/bindings/image.lm2#L4618)

  **Call shape [`glIsEnabled`](../../docs/core_catalog/bindings/image.lm2#L4618):**

  ```lm2
  image\gpu\sdl\glIsEnabled(input_cap)
  ```

  Source: [SDL_opengl.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-839) · [LMX adapter: image.lm2:4613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4613) · [glIsEnabled.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsEnabled.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5438b9409dc0f5a6).

  **Further reading:** [DevDocs: glIsEnabled](https://devdocs.io/opengl~4/glisenabled.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsEnabledIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L23612)

  **Call shape [`glIsEnabledIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L23612):**

  ```lm2
  image\gpu\sdl\glIsEnabledIndexedEXT(input_target input_index)
  ```

  Source: [SDL_opengl_glext.h:7436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7436) · [LMX adapter: image.lm2:23605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23605) · [glIsEnabled.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsEnabled.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d411471754b078e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsEnabledi`](../../docs/core_catalog/bindings/image.lm2#L23618)

  **Call shape [`glIsEnabledi`](../../docs/core_catalog/bindings/image.lm2#L23618):**

  ```lm2
  image\gpu\sdl\glIsEnabledi(input_target input_index)
  ```

  Source: [SDL_opengl_glext.h:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1507) · [LMX adapter: image.lm2:23605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23605) · [glIsEnabled.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsEnabled.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_58bd219cda15f690).

  **Further reading:** [DevDocs: glIsEnabledi](https://devdocs.io/opengl~4/glisenabled.xhtml#glIsEnabledi) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsEnablediEXT`](../../docs/core_catalog/bindings/image.lm2#L23664)

  **Call shape [`glIsEnablediEXT`](../../docs/core_catalog/bindings/image.lm2#L23664):**

  ```lm2
  image\gpu\sdl\glIsEnablediEXT(input_target input_index)
  ```

  Source: [SDL_opengles2_gl2ext.h:1371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1371) · [LMX adapter: image.lm2:23657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23657) · [glIsEnabled.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsEnabled.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a0a8027b93bf880).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsEnablediNV`](../../docs/core_catalog/bindings/image.lm2#L23670)

  **Call shape [`glIsEnablediNV`](../../docs/core_catalog/bindings/image.lm2#L23670):**

  ```lm2
  image\gpu\sdl\glIsEnablediNV(input_target input_index)
  ```

  Source: [SDL_opengles2_gl2ext.h:3747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3747) · [LMX adapter: image.lm2:23657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23657) · [glIsEnabled.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsEnabled.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe55765309b662df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsEnablediOES`](../../docs/core_catalog/bindings/image.lm2#L23676)

  **Call shape [`glIsEnablediOES`](../../docs/core_catalog/bindings/image.lm2#L23676):**

  ```lm2
  image\gpu\sdl\glIsEnablediOES(input_target input_index)
  ```

  Source: [SDL_opengles2_gl2ext.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-325) · [LMX adapter: image.lm2:23657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23657) · [glIsEnabled.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsEnabled.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d693d7b59291f913).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-raster-state-logic"></a>
### Logic operations and implementation hints

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `opcode` | Logic operation combining source color with destination contents. |
| `target`, `mode` | Driver-hint category and preferred quality/speed mode. |

- [`image\gpu\glHint`](../../docs/core_catalog/bindings/image.lm2#L5322)

  **Call shape [`glHint`](../../docs/core_catalog/bindings/image.lm2#L5322):**

  ```lm2
  image\gpu\sdl\glHint(input_target input_mode)
  ```

  Source: [SDL_opengl.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-876) · [LMX adapter: image.lm2:5313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5313) · [glHint.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glHint.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d12abf6198d0b42a).

  **Further reading:** [DevDocs: glHint](https://devdocs.io/opengl~4/glhint.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glHintPGI`](../../docs/core_catalog/bindings/image.lm2#L19309)

  **Call shape [`glHintPGI`](../../docs/core_catalog/bindings/image.lm2#L19309):**

  ```lm2
  image\gpu\sdl\glHintPGI(input_target input_mode)
  ```

  Source: [SDL_opengl_glext.h:12315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12315) · [LMX adapter: image.lm2:19302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19302) · [gl.xml:16576](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16576)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff1613ec7bb6ae69).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLogicOp`](../../docs/core_catalog/bindings/image.lm2#L5019)

  **Call shape [`glLogicOp`](../../docs/core_catalog/bindings/image.lm2#L5019):**

  ```lm2
  image\gpu\sdl\glLogicOp(input_opcode)
  ```

  <a id="worked-capi_89f391518e0b091d"></a>
  **LMX example · `glLogicOp`**

  Count calls to `glLogicOp` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glLogicOp(opcode)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-801) · [LMX adapter: image.lm2:5011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5011) · [glLogicOp.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glLogicOp.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_89f391518e0b091d).

  **Further reading:** [DevDocs: glLogicOp](https://devdocs.io/opengl~4/gllogicop.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-raster-state-extra-color"></a>
### Color and write masks

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `c` | Clear value for an indexed-color buffer. |

- [`image\gpu\glClearIndex`](../../docs/core_catalog/bindings/image.lm2#L5967)

  Miscellaneous

  **Call shape [`glClearIndex`](../../docs/core_catalog/bindings/image.lm2#L5967):**

  ```lm2
  image\gpu\sdl\glClearIndex(input_c)
  ```

  <a id="worked-capi_ce0b300749791127"></a>
  **LMX example · `glClearIndex`**

  Call `glClearIndex` only after a settings change.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glClearIndex(c)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  Source: [SDL_opengl.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-782) · [LMX adapter: image.lm2:5961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5961) · [SDL_opengl.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-787) · [LMX adapter: image.lm2:5961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5961)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce0b300749791127).

  **Further reading:** [DevDocs: glClearIndex](https://devdocs.io/opengl~2.1/glclearindex.xml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
