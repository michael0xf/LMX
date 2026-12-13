# Framebuffers and render targets

Framebuffers and render targets — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L56224) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2633) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-framebuffers"></a>
## Framebuffers and render targets

A framebuffer selects the destinations for color, depth and stencil. Attach images or renderbuffers, check completeness and begin rendering. The result can then be presented, copied or sampled as a texture.

For example, one pass renders a scene into a texture and a second pass samples that image. The first pass’s target and the second pass’s input must identify the matching resource.

<a id="family-framebuffers-pass"></a>
### Beginning a pass and choosing a target

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `framebuffer`, `fb`, `renderbuffer`, `renderbuffers`, `target`, `renderbuffertarget` | Framebuffer or renderbuffer. target selects the current binding; named variants take an object directly. |
| `renderer`, `command_buffer`, `render_pass`, `pass`, `desc` | Renderer/command buffer and description of the render pass to begin. |
| `color_target_infos`, `num_color_targets`, `depth_stencil_target_info` | Color-target array and count, plus a separate depth/stencil-target description. |
| `texture`, `image`, `attachment`, `texunit` | Image/texture, framebuffer attachment point and texture unit. |
| `width`, `height`, `internalformat`, `samples`, `colorSamples`, `coverageSamples`, `storageSamples` | Dimensions and storage format; sample parameters specify color, coverage or storage sample counts. |
| `n`, `maxRenderbuffers`, `numRenderbuffers`, `pname`, `params` | Object count/list capacity and returned count, or selected renderbuffer property. |

- [`image\gpu\BeginGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L45663)

  Begins a render pass on a command buffer.

  **Result:** a render pass handle.

  **Call shape [`SDL_BeginGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L45663):**

  ```lm2
  image\gpu\sdl\BeginGPURenderPass(input_command_buffer input_color_target_infos input_num_color_targets input_depth_stencil_target_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A render pass consists of a set of texture subresources (or depth slices in
  the 3D texture case) which will be rendered to during the render pass,
  along with corresponding clear values and load/store operations. All
  operations related to graphics pipelines must take place inside of a render
  pass. A default viewport and scissor state are automatically set when this
  is called. You cannot begin another render pass, or begin a compute pass or
  copy pass until you have ended the render pass.

  Using SDL_GPU_LOADOP_LOAD before any contents have been written to the
  texture subresource will result in undefined behavior. SDL_GPU_LOADOP_CLEAR
  will set the contents of the texture subresource to a single value before
  any rendering is performed. It's fine to do an empty render pass using
  SDL_GPU_STOREOP_STORE to clear a texture, but in general it's better to
  think of clearing not as an independent operation but as something that's
  done as the beginning of a render pass.

  Render Pass

  since: This function is available since SDL 3.2.0.

  sa: SDL_EndGPURenderPass

  </details>

  **C implementation:** [SDL_gpu.c:1784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1784)

  Source: [SDL_gpu.c:1782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1782) · [SDL_gpu.h:3251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3251) · [LMX adapter: image.lm2:45648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45648)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb2725d3f8435997).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_BeginGPURenderPass](https://wiki.libsdl.org/SDL3/SDL_BeginGPURenderPass) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\EndGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L48707)

  Ends the given render pass.

  **Call shape [`SDL_EndGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L48707):**

  ```lm2
  image\gpu\sdl\EndGPURenderPass(input_render_pass)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  All bound graphics state on the render pass command buffer is unset. The
  render pass handle is now invalid.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2433)

  Source: [SDL_gpu.h:3651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3651) · [LMX adapter: image.lm2:48702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48702) · [SDL_gpu.h:3661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3661) · [LMX adapter: image.lm2:48702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48702)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9de3cdba1bbe747e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_EndGPURenderPass](https://wiki.libsdl.org/SDL3/SDL_EndGPURenderPass) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L48822)

  Get the current render target.

  **Result:** the current render target or NULL for the default render target.

  **Call shape [`SDL_GetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L48822):**

  ```lm2
  image\gpu\sdl\GetRenderTarget(input_renderer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The default render target is the window for which the renderer was created,
  and is reported a NULL here.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetRenderTarget

  </details>

  **C implementation:** [SDL_render.c:2832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2832)

  Source: [SDL_render.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1514) · [LMX adapter: image.lm2:48815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48815) · [SDL_render.h:1529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1529) · [LMX adapter: image.lm2:48815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48815)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d82169afd5d03a4b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRenderTarget](https://wiki.libsdl.org/SDL3/SDL_GetRenderTarget) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L46987)

  Set a texture as the current rendering target.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L46987):**

  ```lm2
  image\gpu\sdl\SetRenderTarget(input_renderer input_texture)
  ```

  <a id="worked-capi_deab1c7bf09c9096"></a>
  **LMX example · `SDL_SetRenderTarget`**

  Record the answer from `SetRenderTarget` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\SetRenderTarget(renderer texture)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  The default render target is the window for which the renderer was created.
  To stop rendering to a texture and render to the window again, call this
  function with a NULL `texture`.

  Viewport, cliprect, scale, and logical presentation are unique to each
  render target. Get and set functions for these states apply to the current
  render target set by this function, and those states persist on each target
  when the current render target changes.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetRenderTarget

  </details>

  **C implementation:** [SDL_render.c:2776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2776)

  Source: [SDL_render.h:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1487) · [LMX adapter: image.lm2:46977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46977) · [SDL_render.h:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1512) · [LMX adapter: image.lm2:46977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46977)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_deab1c7bf09c9096).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetRenderTarget](https://wiki.libsdl.org/SDL3/SDL_SetRenderTarget) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glApplyFramebufferAttachmentCMAAINTEL`](../../docs/core_catalog/bindings/image.lm2#L48183)

  **Call shape [`glApplyFramebufferAttachmentCMAAINTEL`](../../docs/core_catalog/bindings/image.lm2#L48183):**

  ```lm2
  image\gpu\sdl\glApplyFramebufferAttachmentCMAAINTEL()
  ```

  Source: [SDL_opengl_glext.h:9574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9574) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_15e5e6b92e77abd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L23546)

  **Call shape [`glBindFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L23546):**

  ```lm2
  image\gpu\sdl\glBindFramebuffer(input_target input_framebuffer)
  ```

  Source: [SDL_opengl_glext.h:1567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1567) · [LMX adapter: image.lm2:23539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23539) · [glBindFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d410ff438b9f0b2).

  **Further reading:** [DevDocs: glBindFramebuffer](https://devdocs.io/opengl~4/glbindframebuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L23552)

  **Call shape [`glBindFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L23552):**

  ```lm2
  image\gpu\sdl\glBindFramebufferEXT(input_target input_framebuffer)
  ```

  Source: [SDL_opengl_glext.h:7783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7783) · [LMX adapter: image.lm2:23539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23539) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d91064ebe619ae00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L23739)

  **Call shape [`glBindRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L23739):**

  ```lm2
  image\gpu\sdl\glBindRenderbuffer(input_target input_renderbuffer)
  ```

  Source: [SDL_opengl_glext.h:1561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1561) · [LMX adapter: image.lm2:23732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23732) · [glBindRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindRenderbuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dfb31b79733a37ce).

  **Further reading:** [DevDocs: glBindRenderbuffer](https://devdocs.io/opengl~4/glbindrenderbuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L23745)

  **Call shape [`glBindRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L23745):**

  ```lm2
  image\gpu\sdl\glBindRenderbufferEXT(input_target input_renderbuffer)
  ```

  Source: [SDL_opengl_glext.h:7777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7777) · [LMX adapter: image.lm2:23732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23732) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e37919db508bf8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L30501)

  **Call shape [`glCreateRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L30501):**

  ```lm2
  image\gpu\sdl\glCreateRenderbuffers(input_n input_renderbuffers)
  ```

  Source: [SDL_opengl_glext.h:3057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3057) · [LMX adapter: image.lm2:30494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30494) · [glCreateRenderbuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateRenderbuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61e1148682aa8049).

  **Further reading:** [DevDocs: glCreateRenderbuffers](https://devdocs.io/opengl~4/glcreaterenderbuffers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L30934)

  **Call shape [`glDeleteRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L30934):**

  ```lm2
  image\gpu\sdl\glDeleteRenderbuffers(input_n input_renderbuffers)
  ```

  Source: [SDL_opengl_glext.h:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1562) · [LMX adapter: image.lm2:30927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30927) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a8c86fb9fb45894).

  **Further reading:** [DevDocs: glDeleteRenderbuffers](https://devdocs.io/opengl~4/gldeleterenderbuffers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30940)

  **Call shape [`glDeleteRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30940):**

  ```lm2
  image\gpu\sdl\glDeleteRenderbuffersEXT(input_n input_renderbuffers)
  ```

  Source: [SDL_opengl_glext.h:7778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7778) · [LMX adapter: image.lm2:30927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30927) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a285cccb48e9b768).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEGLImageTargetRenderbufferStorageOES`](../../docs/core_catalog/bindings/image.lm2#L13363)

  **Call shape [`glEGLImageTargetRenderbufferStorageOES`](../../docs/core_catalog/bindings/image.lm2#L13363):**

  ```lm2
  image\gpu\sdl\glEGLImageTargetRenderbufferStorageOES(input_target input_image)
  ```

  Source: [SDL_opengles2_gl2ext.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-244) · [LMX adapter: image.lm2:13356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13356) · [gl.xml:11707](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11707)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11daae99cf22dae7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtGetRenderbuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L45505)

  **Call shape [`glExtGetRenderbuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L45505):**

  ```lm2
  image\gpu\sdl\glExtGetRenderbuffersQCOM(input_renderbuffers input_maxRenderbuffers input_numRenderbuffers)
  ```

  Source: [SDL_opengles2_gl2ext.h:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3860) · [LMX adapter: image.lm2:45496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45496) · [gl.xml:12063](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12063)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a370732a1cccf40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L13832)

  **Call shape [`glFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L13832):**

  ```lm2
  image\gpu\sdl\glFramebufferRenderbuffer(input_target input_attachment input_renderbuffertarget input_renderbuffer)
  ```

  Source: [SDL_opengl_glext.h:1574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1574) · [LMX adapter: image.lm2:13820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13820) · [glFramebufferRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferRenderbuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb7a16abd73db056).

  **Further reading:** [DevDocs: glFramebufferRenderbuffer](https://devdocs.io/opengl~4/glframebufferrenderbuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L13841)

  **Call shape [`glFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L13841):**

  ```lm2
  image\gpu\sdl\glFramebufferRenderbufferEXT(input_target input_attachment input_renderbuffertarget input_renderbuffer)
  ```

  Source: [SDL_opengl_glext.h:7790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7790) · [LMX adapter: image.lm2:13820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13820) · [glFramebufferRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferRenderbuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7645fef67e635d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L30507)

  **Call shape [`glGenRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L30507):**

  ```lm2
  image\gpu\sdl\glGenRenderbuffers(input_n input_renderbuffers)
  ```

  Source: [SDL_opengl_glext.h:1563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1563) · [LMX adapter: image.lm2:30494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30494) · [glGenRenderbuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenRenderbuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab76b35e3537b92b).

  **Further reading:** [DevDocs: glGenRenderbuffers](https://devdocs.io/opengl~4/glgenrenderbuffers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30513)

  **Call shape [`glGenRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30513):**

  ```lm2
  image\gpu\sdl\glGenRenderbuffersEXT(input_n input_renderbuffers)
  ```

  Source: [SDL_opengl_glext.h:7779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7779) · [LMX adapter: image.lm2:30494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30494) · [glGenRenderbuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenRenderbuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a6a784dfea33f57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L35688)

  **Call shape [`glGetNamedRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L35688):**

  ```lm2
  image\gpu\sdl\glGetNamedRenderbufferParameteriv(input_renderbuffer input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3060) · [LMX adapter: image.lm2:35679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35679) · [glGetRenderbufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetRenderbufferParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_06c1e56c8f69a7a5).

  **Further reading:** [DevDocs: glGetNamedRenderbufferParameteriv](https://devdocs.io/opengl~4/glgetrenderbufferparameter.xhtml#glGetNamedRenderbufferParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L35695)

  **Call shape [`glGetNamedRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L35695):**

  ```lm2
  image\gpu\sdl\glGetNamedRenderbufferParameterivEXT(input_renderbuffer input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7531) · [LMX adapter: image.lm2:35679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35679) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2376ec75da21ba18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17461)

  **Call shape [`glGetRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17461):**

  ```lm2
  image\gpu\sdl\glGetRenderbufferParameteriv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1565) · [LMX adapter: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17332) · [glGetRenderbufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetRenderbufferParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9dc0d4376e58fff8).

  **Further reading:** [DevDocs: glGetRenderbufferParameteriv](https://devdocs.io/opengl~4/glgetrenderbufferparameter.xhtml#glGetRenderbufferParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17469)

  **Call shape [`glGetRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17469):**

  ```lm2
  image\gpu\sdl\glGetRenderbufferParameterivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7781) · [LMX adapter: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17332) · [glGetRenderbufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetRenderbufferParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_feb5d18af20bddde).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L9260)

  **Call shape [`glIsRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L9260):**

  ```lm2
  image\gpu\sdl\glIsRenderbuffer(input_renderbuffer)
  ```

  Source: [SDL_opengl_glext.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1560) · [LMX adapter: image.lm2:9255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9255) · [glIsRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsRenderbuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa0dbb3d948562b3).

  **Further reading:** [DevDocs: glIsRenderbuffer](https://devdocs.io/opengl~4/glisrenderbuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L9265)

  **Call shape [`glIsRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L9265):**

  ```lm2
  image\gpu\sdl\glIsRenderbufferEXT(input_renderbuffer)
  ```

  Source: [SDL_opengl_glext.h:7776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7776) · [LMX adapter: image.lm2:9255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9255) · [glIsRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsRenderbuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_454134f2d5cf9138).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L16284)

  **Call shape [`glMultiTexRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L16284):**

  ```lm2
  image\gpu\sdl\glMultiTexRenderbufferEXT(input_texunit input_target input_renderbuffer)
  ```

  Source: [SDL_opengl_glext.h:7551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7551) · [LMX adapter: image.lm2:16275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16275) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3074d3ee1d53c075).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L32657)

  **Call shape [`glNamedFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L32657):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferRenderbuffer(input_framebuffer input_attachment input_renderbuffertarget input_renderbuffer)
  ```

  Source: [SDL_opengl_glext.h:3040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3040) · [LMX adapter: image.lm2:32645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32645) · [glFramebufferRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferRenderbuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67891de8bd60849c).

  **Further reading:** [DevDocs: glNamedFramebufferRenderbuffer](https://devdocs.io/opengl~4/glframebufferrenderbuffer.xhtml#glNamedFramebufferRenderbuffer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32665)

  **Call shape [`glNamedFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32665):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferRenderbufferEXT(input_framebuffer input_attachment input_renderbuffertarget input_renderbuffer)
  ```

  Source: [SDL_opengl_glext.h:7538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7538) · [LMX adapter: image.lm2:32645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32645) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_453b54ddd9663c97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L34097)

  **Call shape [`glNamedRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L34097):**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorage(input_renderbuffer input_internalformat input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:3058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3058) · [LMX adapter: image.lm2:34086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34086) · [glRenderbufferStorage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23f028ba61f256f4).

  **Further reading:** [DevDocs: glNamedRenderbufferStorage](https://devdocs.io/opengl~4/glrenderbufferstorage.xhtml#glNamedRenderbufferStorage) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L34105)

  **Call shape [`glNamedRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L34105):**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorageEXT(input_renderbuffer input_internalformat input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:7530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7530) · [LMX adapter: image.lm2:34086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34086) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_74a05c04367e4f76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L40653)

  **Call shape [`glNamedRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L40653):**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorageMultisample(input_renderbuffer input_samples input_internalformat input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:3059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3059) · [LMX adapter: image.lm2:40639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40639) · [glRenderbufferStorageMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorageMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c1cd5b7a90cfc27).

  **Further reading:** [DevDocs: glNamedRenderbufferStorageMultisample](https://devdocs.io/opengl~4/glrenderbufferstoragemultisample.xhtml#glNamedRenderbufferStorageMultisample) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L40936)

  **Call shape [`glNamedRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L40936):**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorageMultisampleAdvancedAMD(input_renderbuffer input_samples input_storageSamples input_internalformat input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:5756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5756) · [LMX adapter: image.lm2:40921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40921) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b8cf164f3fd41b4b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedRenderbufferStorageMultisampleCoverageEXT`](../../docs/core_catalog/bindings/image.lm2#L40917)

  **Call shape [`glNamedRenderbufferStorageMultisampleCoverageEXT`](../../docs/core_catalog/bindings/image.lm2#L40917):**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorageMultisampleCoverageEXT(input_renderbuffer input_coverageSamples input_colorSamples input_internalformat input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:7533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7533) · [LMX adapter: image.lm2:40902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40902) · [gl.xml:19661](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19661)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b777fff750bfe05e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L40662)

  **Call shape [`glNamedRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L40662):**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorageMultisampleEXT(input_renderbuffer input_samples input_internalformat input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:7532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7532) · [LMX adapter: image.lm2:40639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40639) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c5d5bcc8c0bfd66).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L15889)

  **Call shape [`glRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L15889):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorage(input_target input_internalformat input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:1564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1564) · [LMX adapter: image.lm2:15877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15877) · [glRenderbufferStorage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5dcd404eb1a53d4c).

  **Further reading:** [DevDocs: glRenderbufferStorage](https://devdocs.io/opengl~4/glrenderbufferstorage.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L15898)

  **Call shape [`glRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L15898):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageEXT(input_target input_internalformat input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:7780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7780) · [LMX adapter: image.lm2:15877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15877) · [glRenderbufferStorage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a84dd07fdb67cade).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L22039)

  **Call shape [`glRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L22039):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisample(input_target input_samples input_internalformat input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1578) · [LMX adapter: image.lm2:22025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22025) · [glRenderbufferStorageMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorageMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_349940d74f475a93).

  **Further reading:** [DevDocs: glRenderbufferStorageMultisample](https://devdocs.io/opengl~4/glrenderbufferstoragemultisample.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisampleANGLE`](../../docs/core_catalog/bindings/image.lm2#L22066)

  **Call shape [`glRenderbufferStorageMultisampleANGLE`](../../docs/core_catalog/bindings/image.lm2#L22066):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleANGLE(input_target input_samples input_internalformat input_width input_height)
  ```

  Source: [SDL_opengles2_gl2ext.h:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-884) · [LMX adapter: image.lm2:22053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22053) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_83c3db36d6f669c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisampleAPPLE`](../../docs/core_catalog/bindings/image.lm2#L22075)

  **Call shape [`glRenderbufferStorageMultisampleAPPLE`](../../docs/core_catalog/bindings/image.lm2#L22075):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleAPPLE(input_target input_samples input_internalformat input_width input_height)
  ```

  Source: [SDL_opengles2_gl2ext.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-973) · [LMX adapter: image.lm2:22053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22053) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f95e4535f09dffd2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L22840)

  **Call shape [`glRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L22840):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleAdvancedAMD(input_target input_samples input_storageSamples input_internalformat input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:5755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5755) · [LMX adapter: image.lm2:22825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22825) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8e052a62bccc126a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L22821)

  **Call shape [`glRenderbufferStorageMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L22821):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleCoverageNV(input_target input_coverageSamples input_colorSamples input_internalformat input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:10400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10400) · [LMX adapter: image.lm2:22806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22806) · [gl.xml:22565](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22565)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0039ba9b09bc1bf1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L22049)

  **Call shape [`glRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L22049):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleEXT(input_target input_samples input_internalformat input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:7695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7695) · [LMX adapter: image.lm2:22025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22025) · [glRenderbufferStorageMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorageMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d1a19a632fe5c26).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L22084)

  **Call shape [`glRenderbufferStorageMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L22084):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleIMG(input_target input_samples input_internalformat input_width input_height)
  ```

  Source: [SDL_opengles2_gl2ext.h:2419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2419) · [LMX adapter: image.lm2:22053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22053) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc2c6704b9f4044c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L22094)

  **Call shape [`glRenderbufferStorageMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L22094):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleNV(input_target input_samples input_internalformat input_width input_height)
  ```

  Source: [SDL_opengles2_gl2ext.h:2919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2919) · [LMX adapter: image.lm2:22053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22053) · [glRenderbufferStorageMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorageMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d46056b5675678fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexRenderbufferNV`](../../docs/core_catalog/bindings/image.lm2#L23751)

  **Call shape [`glTexRenderbufferNV`](../../docs/core_catalog/bindings/image.lm2#L23751):**

  ```lm2
  image\gpu\sdl\glTexRenderbufferNV(input_target input_renderbuffer)
  ```

  Source: [SDL_opengl_glext.h:10255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10255) · [LMX adapter: image.lm2:23732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23732) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4d611e9bba1b6bed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L34297)

  **Call shape [`glTextureRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L34297):**

  ```lm2
  image\gpu\sdl\glTextureRenderbufferEXT(input_texture input_target input_renderbuffer)
  ```

  Source: [SDL_opengl_glext.h:7550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7550) · [LMX adapter: image.lm2:34288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34288) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f0e58fef7eac1821).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sfb_render`](../../docs/core_catalog/bindings/image.lm2#L59589)

  draw framebuffer content with default shader (must be called inside a sokol-gfx render pass)

  **Call shape [`sfb_render`](../../docs/core_catalog/bindings/image.lm2#L59589):**

  ```lm2
  image\gpu\sokol\sfb_render(input_fb)
  ```

  **Implementation in header:** [sokol_framebuffer.h:5708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5708) · [LMX adapter: image.lm2:59578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59578)

  Source: [sokol_framebuffer.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-544) · [LMX adapter: image.lm2:59578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59578) · [sokol_framebuffer.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-545) · [LMX adapter: image.lm2:59578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59578)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_28e1fb3c968a5a5c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfb_render_ex`](../../docs/core_catalog/bindings/image.lm2#L57671)

  draw framebuffer content with injected shader (must be called inside a sokol-gfx render pass)

  **Call shape [`sfb_render_ex`](../../docs/core_catalog/bindings/image.lm2#L57671):**

  ```lm2
  image\gpu\sokol\sfb_render_ex(input_fb input_desc)
  ```

  **Implementation in header:** [sokol_framebuffer.h:5714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5714) · [LMX adapter: image.lm2:57663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57663)

  Source: [sokol_framebuffer.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-546) · [LMX adapter: image.lm2:57663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57663) · [sokol_framebuffer.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-547) · [LMX adapter: image.lm2:57663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57663)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_bfc15723a39ef88a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_begin_pass`](../../docs/core_catalog/bindings/image.lm2#L59027)

  render and compute functions

  **Call shape [`sg_begin_pass`](../../docs/core_catalog/bindings/image.lm2#L59027):**

  ```lm2
  image\gpu\sokol\sg_begin_pass(input_pass)
  ```

  **Implementation in header:** [sokol_gfx.h:29521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29521) · [LMX adapter: image.lm2:59022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59022)

  Source: [sokol_gfx.h:6310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6310) · [LMX adapter: image.lm2:59022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59022) · [sokol_gfx.h:6311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6311) · [LMX adapter: image.lm2:59022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59022)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_083a7f9f856384e9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6311 (sokol: sg_begin_pass)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6311) · [LMX adapter: image.lm2:59022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59022)

- [`image\gpu\sg_end_pass`](../../docs/core_catalog/bindings/image.lm2#L58659)

  **Call shape [`sg_end_pass`](../../docs/core_catalog/bindings/image.lm2#L58659):**

  ```lm2
  image\gpu\sokol\sg_end_pass()
  ```

  **Implementation in header:** [sokol_gfx.h:29843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29843) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_gfx.h:6324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6324) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5820b1e798b883c5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6324 (sokol: sg_end_pass)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6324) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

- [`image\gpu\sg_wgpu_render_pass_encoder`](../../docs/core_catalog/bindings/image.lm2#L58094)

  WebGPU: return WGPURenderPassEncoder of current pass (returns 0 when outside pass or in a compute pass)

  **Call shape [`sg_wgpu_render_pass_encoder`](../../docs/core_catalog/bindings/image.lm2#L58094):**

  ```lm2
  image\gpu\sokol\sg_wgpu_render_pass_encoder()
  ```

  **Implementation in header:** [sokol_gfx.h:30834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30834) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  Source: [sokol_gfx.h:6588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6588) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968) · [sokol_gfx.h:6589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6589) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a400a586145299da).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6589 (sokol: sg_wgpu_render_pass_encoder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6589) · [LMX adapter: image.lm2:57968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57968)

<a id="family-framebuffers-lifetime"></a>
### Creation and release

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `fb`, `framebuffers`, `n`, `desc` | Framebuffer or ID array and count; desc describes attached images. Creation fills IDs, deletion reads them. |

- [`image\gpu\glCreateFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L30342)

  **Call shape [`glCreateFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L30342):**

  ```lm2
  image\gpu\sdl\glCreateFramebuffers(input_n input_framebuffers)
  ```

  Source: [SDL_opengl_glext.h:3039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3039) · [LMX adapter: image.lm2:30335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30335) · [glCreateFramebuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateFramebuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1b073e7cfad99bf).

  **Further reading:** [DevDocs: glCreateFramebuffers](https://devdocs.io/opengl~4/glcreateframebuffers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L30804)

  **Call shape [`glDeleteFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L30804):**

  ```lm2
  image\gpu\sdl\glDeleteFramebuffers(input_n input_framebuffers)
  ```

  Source: [SDL_opengl_glext.h:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1568) · [LMX adapter: image.lm2:30797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30797) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa3a0354b6b87513).

  **Further reading:** [DevDocs: glDeleteFramebuffers](https://devdocs.io/opengl~4/gldeleteframebuffers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30810)

  **Call shape [`glDeleteFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30810):**

  ```lm2
  image\gpu\sdl\glDeleteFramebuffersEXT(input_n input_framebuffers)
  ```

  Source: [SDL_opengl_glext.h:7784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7784) · [LMX adapter: image.lm2:30797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30797) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e07e743ddd14a871).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L30348)

  **Call shape [`glGenFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L30348):**

  ```lm2
  image\gpu\sdl\glGenFramebuffers(input_n input_framebuffers)
  ```

  Source: [SDL_opengl_glext.h:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1569) · [LMX adapter: image.lm2:30335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30335) · [glGenFramebuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenFramebuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_68cacafd18f74040).

  **Further reading:** [DevDocs: glGenFramebuffers](https://devdocs.io/opengl~4/glgenframebuffers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30354)

  **Call shape [`glGenFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30354):**

  ```lm2
  image\gpu\sdl\glGenFramebuffersEXT(input_n input_framebuffers)
  ```

  Source: [SDL_opengl_glext.h:7785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7785) · [LMX adapter: image.lm2:30335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30335) · [glGenFramebuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenFramebuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d5323b29b8d33f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sfb_destroy_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L59583)

  destroy framebuffer object

  **Call shape [`sfb_destroy_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L59583):**

  ```lm2
  image\gpu\sokol\sfb_destroy_framebuffer(input_fb)
  ```

  **Implementation in header:** [sokol_framebuffer.h:5539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5539) · [LMX adapter: image.lm2:59578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59578)

  Source: [sokol_framebuffer.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-538) · [LMX adapter: image.lm2:59578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59578) · [sokol_framebuffer.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-539) · [LMX adapter: image.lm2:59578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-59578)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_14f001ecf379b527).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfb_make_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L58905)

  create a framebuffer object

  **Call shape [`sfb_make_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L58905):**

  ```lm2
  image\gpu\sokol\sfb_make_framebuffer(input_desc)
  ```

  <a id="worked-capi_4bb429fb25b09e58"></a>
  **LMX example · `sfb_make_framebuffer`**

  Collect the inputs of `sfb_make_framebuffer` in one method description.

  ```lm2
  ReadSfbMakeFramebuffer:
      const: @image\gpu\sokol\sfb_framebuffer_desc: desc
      return: image\gpu\sokol\sfb_framebuffer
      run:
          return: image\gpu\sokol\sfb_make_framebuffer(desc)
  ```

  Calling `run` yields a `sfb_framebuffer` value that another method of the same input type can receive.

  **Implementation in header:** [sokol_framebuffer.h:5526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5526) · [LMX adapter: image.lm2:58899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58899)

  Source: [sokol_framebuffer.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-536) · [LMX adapter: image.lm2:58899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58899) · [sokol_framebuffer.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-537) · [LMX adapter: image.lm2:58899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58899)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4bb429fb25b09e58).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

<a id="family-framebuffers-attachments"></a>
### Attachments and storage

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `framebuffer`, `target` | Framebuffer or renderbuffer. target selects the current binding; named variants take an object directly. |
| `attachment`, `texture`, `textarget`, `level`, `layer`, `face`, `zoffset` | Attachment point, texture, mip level and image layer/face. |
| `baseViewIndex`, `numViews`, `samples` | First multiview layer, view count and multisample count. |
| `pname`, `params`, `size`, `xscale`, `yscale` | Selected attachment property, output data and per-axis resolution scale. |

- [`image\gpu\glFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L40617)

  **Call shape [`glFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L40617):**

  ```lm2
  image\gpu\sdl\glFramebufferPixelLocalStorageSizeEXT(input_target input_size)
  ```

  Source: [SDL_opengles2_gl2ext.h:1998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1998) · [LMX adapter: image.lm2:40610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40610) · [gl.xml:12488](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12488)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0aedcf9b03effc25).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L16363)

  **Call shape [`glFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L16363):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture(input_target input_attachment input_texture input_level)
  ```

  Source: [SDL_opengl_glext.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1783) · [LMX adapter: image.lm2:16351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16351) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3826ee458a136488).

  **Further reading:** [DevDocs: glFramebufferTexture](https://devdocs.io/opengl~4/glframebuffertexture.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture1D`](../../docs/core_catalog/bindings/image.lm2#L13877)

  **Call shape [`glFramebufferTexture1D`](../../docs/core_catalog/bindings/image.lm2#L13877):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture1D(input_target input_attachment input_textarget input_texture input_level)
  ```

  Source: [SDL_opengl_glext.h:1571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1571) · [LMX adapter: image.lm2:13861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13861) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ecc6fcfa79913b08).

  **Further reading:** [DevDocs: glFramebufferTexture1D](https://devdocs.io/opengl~4/glframebuffertexture.xhtml#glFramebufferTexture1D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L13889)

  **Call shape [`glFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L13889):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture1DEXT(input_target input_attachment input_textarget input_texture input_level)
  ```

  Source: [SDL_opengl_glext.h:7787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7787) · [LMX adapter: image.lm2:13861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13861) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6cf31bc7a4587823).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture2D`](../../docs/core_catalog/bindings/image.lm2#L13901)

  **Call shape [`glFramebufferTexture2D`](../../docs/core_catalog/bindings/image.lm2#L13901):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture2D(input_target input_attachment input_textarget input_texture input_level)
  ```

  Source: [SDL_opengl_glext.h:1572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1572) · [LMX adapter: image.lm2:13861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13861) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e250a6fea8d5bcef).

  **Further reading:** [DevDocs: glFramebufferTexture2D](https://devdocs.io/opengl~4/glframebuffertexture.xhtml#glFramebufferTexture2D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture2DDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L13990)

  **Call shape [`glFramebufferTexture2DDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L13990):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture2DDownsampleIMG(input_target input_attachment input_textarget input_texture input_level input_xscale input_yscale)
  ```

  Source: [SDL_opengles2_gl2ext.h:2405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2405) · [LMX adapter: image.lm2:13973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13973) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77d276355b9f8b21).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L13913)

  **Call shape [`glFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L13913):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture2DEXT(input_target input_attachment input_textarget input_texture input_level)
  ```

  Source: [SDL_opengl_glext.h:7788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7788) · [LMX adapter: image.lm2:13861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13861) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e57a11504a1729e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L14010)

  **Call shape [`glFramebufferTexture2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L14010):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture2DMultisampleEXT(input_target input_attachment input_textarget input_texture input_level input_samples)
  ```

  Source: [SDL_opengles2_gl2ext.h:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1651) · [LMX adapter: image.lm2:13995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13995) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cc157224accddf4e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture2DMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L14020)

  **Call shape [`glFramebufferTexture2DMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L14020):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture2DMultisampleIMG(input_target input_attachment input_textarget input_texture input_level input_samples)
  ```

  Source: [SDL_opengles2_gl2ext.h:2420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2420) · [LMX adapter: image.lm2:13995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13995) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5898e0194d2ff3dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture3D`](../../docs/core_catalog/bindings/image.lm2#L13936)

  **Call shape [`glFramebufferTexture3D`](../../docs/core_catalog/bindings/image.lm2#L13936):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture3D(input_target input_attachment input_textarget input_texture input_level input_zoffset)
  ```

  Source: [SDL_opengl_glext.h:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1573) · [LMX adapter: image.lm2:13918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13918) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_99b61d961615e5b5).

  **Further reading:** [DevDocs: glFramebufferTexture3D](https://devdocs.io/opengl~4/glframebuffertexture.xhtml#glFramebufferTexture3D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L13949)

  **Call shape [`glFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L13949):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture3DEXT(input_target input_attachment input_textarget input_texture input_level input_zoffset)
  ```

  Source: [SDL_opengl_glext.h:7789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7789) · [LMX adapter: image.lm2:13918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13918) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_faad4380b694fb31).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture3DOES`](../../docs/core_catalog/bindings/image.lm2#L13968)

  **Call shape [`glFramebufferTexture3DOES`](../../docs/core_catalog/bindings/image.lm2#L13968):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture3DOES(input_target input_attachment input_textarget input_texture input_level input_zoffset)
  ```

  Source: [SDL_opengles2_gl2ext.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-593) · [LMX adapter: image.lm2:13953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13953) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e0b15a83a52a457).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureARB`](../../docs/core_catalog/bindings/image.lm2#L16372)

  **Call shape [`glFramebufferTextureARB`](../../docs/core_catalog/bindings/image.lm2#L16372):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureARB(input_target input_attachment input_texture input_level)
  ```

  Source: [SDL_opengl_glext.h:3652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3652) · [LMX adapter: image.lm2:16351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16351) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80ea5709b4ee424f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L16381)

  **Call shape [`glFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L16381):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureEXT(input_target input_attachment input_texture input_level)
  ```

  Source: [SDL_opengl_glext.h:10414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10414) · [LMX adapter: image.lm2:16351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16351) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ac122339fda5983).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureFaceARB`](../../docs/core_catalog/bindings/image.lm2#L16415)

  **Call shape [`glFramebufferTextureFaceARB`](../../docs/core_catalog/bindings/image.lm2#L16415):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureFaceARB(input_target input_attachment input_texture input_level input_face)
  ```

  Source: [SDL_opengl_glext.h:3654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3654) · [LMX adapter: image.lm2:16402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16402) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb0442e797962152).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L16424)

  **Call shape [`glFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L16424):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureFaceEXT(input_target input_attachment input_texture input_level input_face)
  ```

  Source: [SDL_opengl_glext.h:10415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10415) · [LMX adapter: image.lm2:16402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16402) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_317c120d1a27c914).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L16442)

  **Call shape [`glFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L16442):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureLayer(input_target input_attachment input_texture input_level input_layer)
  ```

  Source: [SDL_opengl_glext.h:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1579) · [LMX adapter: image.lm2:16429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16429) · [glFramebufferTextureLayer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTextureLayer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95eaa78787891861).

  **Further reading:** [DevDocs: glFramebufferTextureLayer](https://devdocs.io/opengl~4/glframebuffertexturelayer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureLayerARB`](../../docs/core_catalog/bindings/image.lm2#L16451)

  **Call shape [`glFramebufferTextureLayerARB`](../../docs/core_catalog/bindings/image.lm2#L16451):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureLayerARB(input_target input_attachment input_texture input_level input_layer)
  ```

  Source: [SDL_opengl_glext.h:3653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3653) · [LMX adapter: image.lm2:16429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16429) · [glFramebufferTextureLayer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTextureLayer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_726750e701884316).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureLayerDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L16482)

  **Call shape [`glFramebufferTextureLayerDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L16482):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureLayerDownsampleIMG(input_target input_attachment input_texture input_level input_layer input_xscale input_yscale)
  ```

  Source: [SDL_opengles2_gl2ext.h:2406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2406) · [LMX adapter: image.lm2:16465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16465) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d6ca449ac9ba50c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L16460)

  **Call shape [`glFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L16460):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureLayerEXT(input_target input_attachment input_texture input_level input_layer)
  ```

  Source: [SDL_opengl_glext.h:8663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8663) · [LMX adapter: image.lm2:16429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16429) · [glFramebufferTextureLayer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTextureLayer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5cfd2d5337ef2dd7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureMultisampleMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L16524)

  **Call shape [`glFramebufferTextureMultisampleMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L16524):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureMultisampleMultiviewOVR(input_target input_attachment input_texture input_level input_samples input_baseViewIndex input_numViews)
  ```

  Source: [SDL_opengles2_gl2ext.h:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3795) · [LMX adapter: image.lm2:16507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16507) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb043b6b89af7e5a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L16502)

  **Call shape [`glFramebufferTextureMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L16502):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureMultiviewOVR(input_target input_attachment input_texture input_level input_baseViewIndex input_numViews)
  ```

  Source: [SDL_opengl_glext.h:12283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12283) · [LMX adapter: image.lm2:16487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16487) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_51d1ae792b7b78dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureOES`](../../docs/core_catalog/bindings/image.lm2#L16397)

  **Call shape [`glFramebufferTextureOES`](../../docs/core_catalog/bindings/image.lm2#L16397):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureOES(input_target input_attachment input_texture input_level)
  ```

  Source: [SDL_opengles2_gl2ext.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-396) · [LMX adapter: image.lm2:16385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16385) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d550ba00b464756).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L14174)

  **Call shape [`glGetFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L14174):**

  ```lm2
  image\gpu\sdl\glGetFramebufferAttachmentParameteriv(input_target input_attachment input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:1575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1575) · [LMX adapter: image.lm2:14162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14162) · [glGetFramebufferAttachmentParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetFramebufferAttachmentParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e923888abf3539aa).

  **Further reading:** [DevDocs: glGetFramebufferAttachmentParameteriv](https://devdocs.io/opengl~4/glgetframebufferattachmentparameter.xhtml#glGetFramebufferAttachmentParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L14183)

  **Call shape [`glGetFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L14183):**

  ```lm2
  image\gpu\sdl\glGetFramebufferAttachmentParameterivEXT(input_target input_attachment input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7791) · [LMX adapter: image.lm2:14162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14162) · [glGetFramebufferAttachmentParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetFramebufferAttachmentParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f356f767cc5905c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L9355)

  **Call shape [`glGetFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L9355):**

  ```lm2
  image\gpu\sdl\glGetFramebufferPixelLocalStorageSizeEXT(input_target)
  ```

  <a id="worked-capi_7575af0b4711a8d3"></a>
  **LMX example · `glGetFramebufferPixelLocalStorageSizeEXT`**

  Collect the inputs of `glGetFramebufferPixelLocalStorageSizeEXT` in one method description.

  ```lm2
  ReadGlGetFramebufferPixelLocalStorageSizeEXT:
      image\gpu\sdl\GLuint: target
      return: image\gpu\sdl\GL_APICALL_GLsizei_GL_APIENTRY
      run:
          return: image\gpu\sdl\glGetFramebufferPixelLocalStorageSizeEXT(target)
  ```

  Calling `run` yields a `GL_APICALL_GLsizei_GL_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengles2_gl2ext.h:1999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1999) · [LMX adapter: image.lm2:9350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9350) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7575af0b4711a8d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L32796)

  **Call shape [`glGetNamedFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L32796):**

  ```lm2
  image\gpu\sdl\glGetNamedFramebufferAttachmentParameteriv(input_framebuffer input_attachment input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:3056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3056) · [LMX adapter: image.lm2:32784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32784) · [glGetFramebufferAttachmentParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetFramebufferAttachmentParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a5b258eddae45763).

  **Further reading:** [DevDocs: glGetNamedFramebufferAttachmentParameteriv](https://devdocs.io/opengl~4/glgetframebufferattachmentparameter.xhtml#glGetNamedFramebufferAttachmentParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L32804)

  **Call shape [`glGetNamedFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L32804):**

  ```lm2
  image\gpu\sdl\glGetNamedFramebufferAttachmentParameterivEXT(input_framebuffer input_attachment input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7539) · [LMX adapter: image.lm2:32784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32784) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19d6ca7be758b23b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L34453)

  **Call shape [`glNamedFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L34453):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTexture(input_framebuffer input_attachment input_texture input_level)
  ```

  Source: [SDL_opengl_glext.h:3042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3042) · [LMX adapter: image.lm2:34442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34442) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b838611eb4b6ce3d).

  **Further reading:** [DevDocs: glNamedFramebufferTexture](https://devdocs.io/opengl~4/glframebuffertexture.xhtml#glNamedFramebufferTexture) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L32698)

  **Call shape [`glNamedFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L32698):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTexture1DEXT(input_framebuffer input_attachment input_textarget input_texture input_level)
  ```

  Source: [SDL_opengl_glext.h:7535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7535) · [LMX adapter: image.lm2:32685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32685) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_daa7a58492b56c2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L32707)

  **Call shape [`glNamedFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L32707):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTexture2DEXT(input_framebuffer input_attachment input_textarget input_texture input_level)
  ```

  Source: [SDL_opengl_glext.h:7536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7536) · [LMX adapter: image.lm2:32685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32685) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6201677da73c7661).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L32727)

  **Call shape [`glNamedFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L32727):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTexture3DEXT(input_framebuffer input_attachment input_textarget input_texture input_level input_zoffset)
  ```

  Source: [SDL_opengl_glext.h:7537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7537) · [LMX adapter: image.lm2:32712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32712) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f47f2d1c28e5000).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L34461)

  **Call shape [`glNamedFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L34461):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTextureEXT(input_framebuffer input_attachment input_texture input_level)
  ```

  Source: [SDL_opengl_glext.h:7547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7547) · [LMX adapter: image.lm2:34442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34442) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_18ea8661c3c1d2af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L34479)

  **Call shape [`glNamedFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L34479):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTextureFaceEXT(input_framebuffer input_attachment input_texture input_level input_face)
  ```

  Source: [SDL_opengl_glext.h:7549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7549) · [LMX adapter: image.lm2:34466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34466) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a4309377ce62db64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L34497)

  **Call shape [`glNamedFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L34497):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTextureLayer(input_framebuffer input_attachment input_texture input_level input_layer)
  ```

  Source: [SDL_opengl_glext.h:3043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3043) · [LMX adapter: image.lm2:34484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34484) · [glFramebufferTextureLayer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTextureLayer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d509ba196b2757f5).

  **Further reading:** [DevDocs: glNamedFramebufferTextureLayer](https://devdocs.io/opengl~4/glframebuffertexturelayer.xhtml#glNamedFramebufferTextureLayer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L34506)

  **Call shape [`glNamedFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L34506):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTextureLayerEXT(input_framebuffer input_attachment input_texture input_level input_layer)
  ```

  Source: [SDL_opengl_glext.h:7548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7548) · [LMX adapter: image.lm2:34484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34484) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd30b5d1f0a3fd78).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-framebuffers-copy"></a>
### Copying and clearing

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `framebuffer`, `target` | Framebuffer or renderbuffer. target selects the current binding; named variants take an object directly. |
| `readFramebuffer`, `drawFramebuffer`, `srcGpu`, `dstGpu` | Source and destination framebuffers; GPU IDs for cross-device copies. |
| `srcX0`, `srcY0`, `srcX1`, `srcY1`, `dstX0`, `dstY0`, `dstX1`, `dstY1`, `x`, `y`, `width`, `height` | Source/destination rectangles, or the region whose contents may be discarded. |
| `mask`, `filter` | Color/depth/stencil mask and blit scaling filter. |
| `buffer`, `drawbuffer`, `value`, `depth`, `stencil` | Selected color/auxiliary buffer and clear values. |
| `attachments`, `numAttachments` | Attachments to invalidate and their count. |

- [`image\gpu\glBlitFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L28272)

  **Call shape [`glBlitFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L28272):**

  ```lm2
  image\gpu\sdl\glBlitFramebuffer(input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Source: [SDL_opengl_glext.h:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1577) · [LMX adapter: image.lm2:28243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28243) · [glBlitFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlitFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6437362a866cf4b5).

  **Further reading:** [DevDocs: glBlitFramebuffer](https://devdocs.io/opengl~4/glblitframebuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlitFramebufferANGLE`](../../docs/core_catalog/bindings/image.lm2#L28319)

  **Call shape [`glBlitFramebufferANGLE`](../../docs/core_catalog/bindings/image.lm2#L28319):**

  ```lm2
  image\gpu\sdl\glBlitFramebufferANGLE(input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Source: [SDL_opengles2_gl2ext.h:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-873) · [LMX adapter: image.lm2:28296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28296) · [gl.xml:8207](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8207)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6bddaac11276d021).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlitFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L28292)

  **Call shape [`glBlitFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L28292):**

  ```lm2
  image\gpu\sdl\glBlitFramebufferEXT(input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Source: [SDL_opengl_glext.h:7684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7684) · [LMX adapter: image.lm2:28243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28243) · [glBlitFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlitFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_52edab2bddc0e578).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L28339)

  **Call shape [`glBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L28339):**

  ```lm2
  image\gpu\sdl\glBlitFramebufferNV(input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Source: [SDL_opengles2_gl2ext.h:2888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2888) · [LMX adapter: image.lm2:28296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28296) · [glBlitFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlitFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df3f682bb50e900a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlitNamedFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L43134)

  **Call shape [`glBlitNamedFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L43134):**

  ```lm2
  image\gpu\sdl\glBlitNamedFramebuffer(input_readFramebuffer input_drawFramebuffer input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Source: [SDL_opengl_glext.h:3053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3053) · [LMX adapter: image.lm2:43101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43101) · [glBlitFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlitFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e272eae3adc496f).

  **Further reading:** [DevDocs: glBlitNamedFramebuffer](https://devdocs.io/opengl~4/glblitframebuffer.xhtml#glBlitNamedFramebuffer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearNamedFramebufferfi`](../../docs/core_catalog/bindings/image.lm2#L33360)

  **Call shape [`glClearNamedFramebufferfi`](../../docs/core_catalog/bindings/image.lm2#L33360):**

  ```lm2
  image\gpu\sdl\glClearNamedFramebufferfi(input_framebuffer input_buffer input_drawbuffer input_depth input_stencil)
  ```

  Source: [SDL_opengl_glext.h:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3052) · [LMX adapter: image.lm2:33347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33347) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9f1a15e0aa44920).

  **Further reading:** [DevDocs: glClearNamedFramebufferfi](https://devdocs.io/opengl~4/glclearbuffer.xhtml#glClearNamedFramebufferfi) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearNamedFramebufferfv`](../../docs/core_catalog/bindings/image.lm2#L33869)

  **Call shape [`glClearNamedFramebufferfv`](../../docs/core_catalog/bindings/image.lm2#L33869):**

  ```lm2
  image\gpu\sdl\glClearNamedFramebufferfv(input_framebuffer input_buffer input_drawbuffer input_value)
  ```

  Source: [SDL_opengl_glext.h:3051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3051) · [LMX adapter: image.lm2:33858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33858) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84090ab20f515197).

  **Further reading:** [DevDocs: glClearNamedFramebufferfv](https://devdocs.io/opengl~4/glclearbuffer.xhtml#glClearNamedFramebufferfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearNamedFramebufferiv`](../../docs/core_catalog/bindings/image.lm2#L33885)

  **Call shape [`glClearNamedFramebufferiv`](../../docs/core_catalog/bindings/image.lm2#L33885):**

  ```lm2
  image\gpu\sdl\glClearNamedFramebufferiv(input_framebuffer input_buffer input_drawbuffer input_value)
  ```

  Source: [SDL_opengl_glext.h:3049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3049) · [LMX adapter: image.lm2:33874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33874) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c88cc57da3cb373d).

  **Further reading:** [DevDocs: glClearNamedFramebufferiv](https://devdocs.io/opengl~4/glclearbuffer.xhtml#glClearNamedFramebufferiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearNamedFramebufferuiv`](../../docs/core_catalog/bindings/image.lm2#L33901)

  **Call shape [`glClearNamedFramebufferuiv`](../../docs/core_catalog/bindings/image.lm2#L33901):**

  ```lm2
  image\gpu\sdl\glClearNamedFramebufferuiv(input_framebuffer input_buffer input_drawbuffer input_value)
  ```

  Source: [SDL_opengl_glext.h:3050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3050) · [LMX adapter: image.lm2:33890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33890) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2dfd50e1389106be).

  **Further reading:** [DevDocs: glClearNamedFramebufferuiv](https://devdocs.io/opengl~4/glclearbuffer.xhtml#glClearNamedFramebufferuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDiscardFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L23111)

  **Call shape [`glDiscardFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L23111):**

  ```lm2
  image\gpu\sdl\glDiscardFramebufferEXT(input_target input_numAttachments input_attachments)
  ```

  Source: [SDL_opengles2_gl2ext.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1270) · [LMX adapter: image.lm2:23102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23102) · [gl.xml:11159](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11159)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c51cc7fa06892cb0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInvalidateFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L23098)

  **Call shape [`glInvalidateFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L23098):**

  ```lm2
  image\gpu\sdl\glInvalidateFramebuffer(input_target input_numAttachments input_attachments)
  ```

  Source: [SDL_opengl_glext.h:2781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2781) · [LMX adapter: image.lm2:23089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23089) · [glInvalidateFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f4936adecbb1d5b).

  **Further reading:** [DevDocs: glInvalidateFramebuffer](https://devdocs.io/opengl~4/glinvalidateframebuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInvalidateNamedFramebufferData`](../../docs/core_catalog/bindings/image.lm2#L41425)

  **Call shape [`glInvalidateNamedFramebufferData`](../../docs/core_catalog/bindings/image.lm2#L41425):**

  ```lm2
  image\gpu\sdl\glInvalidateNamedFramebufferData(input_framebuffer input_numAttachments input_attachments)
  ```

  Source: [SDL_opengl_glext.h:3047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3047) · [LMX adapter: image.lm2:41416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41416) · [glInvalidateFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e8d0c285c80c430).

  **Further reading:** [DevDocs: glInvalidateNamedFramebufferData](https://devdocs.io/opengl~4/glinvalidateframebuffer.xhtml#glInvalidateNamedFramebufferData) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInvalidateNamedFramebufferSubData`](../../docs/core_catalog/bindings/image.lm2#L41447)

  **Call shape [`glInvalidateNamedFramebufferSubData`](../../docs/core_catalog/bindings/image.lm2#L41447):**

  ```lm2
  image\gpu\sdl\glInvalidateNamedFramebufferSubData(input_framebuffer input_numAttachments input_attachments input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:3048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3048) · [LMX adapter: image.lm2:41430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41430) · [glInvalidateSubFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateSubFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_691422a392dd75e2).

  **Further reading:** [DevDocs: glInvalidateNamedFramebufferSubData](https://devdocs.io/opengl~4/glinvalidatesubframebuffer.xhtml#glInvalidateNamedFramebufferSubData) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInvalidateSubFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L23133)

  **Call shape [`glInvalidateSubFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L23133):**

  ```lm2
  image\gpu\sdl\glInvalidateSubFramebuffer(input_target input_numAttachments input_attachments input_x input_y input_width input_height)
  ```

  Source: [SDL_opengl_glext.h:2782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2782) · [LMX adapter: image.lm2:23116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23116) · [glInvalidateSubFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateSubFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e20bc738e083fe04).

  **Further reading:** [DevDocs: glInvalidateSubFramebuffer](https://devdocs.io/opengl~4/glinvalidatesubframebuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L43165)

  **Call shape [`glMulticastBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L43165):**

  ```lm2
  image\gpu\sdl\glMulticastBlitFramebufferNV(input_srcGpu input_dstGpu input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Source: [SDL_opengl_glext.h:10451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10451) · [LMX adapter: image.lm2:43138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43138) · [gl.xml:19180](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19180)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24271bf5f5a444ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClear`](../../docs/core_catalog/bindings/image.lm2#L3700)

  **Call shape [`glClear`](../../docs/core_catalog/bindings/image.lm2#L3700):**

  ```lm2
  image\gpu\sdl\glClear(input_mask)
  ```

  <a id="worked-capi_86d23852989ac87d"></a>
  **LMX example · `glClear`**

  Call `glClear` only after a settings change.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glClear(mask)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  Source: [SDL_opengl.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-791) · [LMX adapter: image.lm2:3694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3694) · [glClear.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClear.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86d23852989ac87d).

  **Further reading:** [DevDocs: glClear](https://devdocs.io/opengl~4/glclear.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-framebuffers-query"></a>
### Completeness and properties

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `framebuffer`, `target` | Framebuffer or renderbuffer. target selects the current binding; named variants take an object directly. |
| `pname`, `param`, `params`, `values` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `framebuffers`, `maxFramebuffers`, `numFramebuffers` | Framebuffer output array, capacity and returned object count. |
| `numsamples`, `pixelindex`, `size` | Sample count, pixel index and output sample-position array size. |

- [`image\gpu\glCheckFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L5353)

  **Call shape [`glCheckFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L5353):**

  ```lm2
  image\gpu\sdl\glCheckFramebufferStatus(input_target)
  ```

  <a id="worked-capi_f26ac26ea7d3a7ec"></a>
  **LMX example · `glCheckFramebufferStatus`**

  Collect the inputs of `glCheckFramebufferStatus` in one method description.

  ```lm2
  ReadGlCheckFramebufferStatus:
      image\gpu\sdl\GLenum: target
      return: image\gpu\sdl\GLAPI_GLenum_APIENTRY
      run:
          return: image\gpu\sdl\glCheckFramebufferStatus(target)
  ```

  Calling `run` yields a `GLAPI_GLenum_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl_glext.h:1570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1570) · [LMX adapter: image.lm2:5347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5347) · [glCheckFramebufferStatus.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCheckFramebufferStatus.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f26ac26ea7d3a7ec).

  **Further reading:** [DevDocs: glCheckFramebufferStatus](https://devdocs.io/opengl~4/glcheckframebufferstatus.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCheckFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L5359)

  **Call shape [`glCheckFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L5359):**

  ```lm2
  image\gpu\sdl\glCheckFramebufferStatusEXT(input_target)
  ```

  Source: [SDL_opengl_glext.h:7786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7786) · [LMX adapter: image.lm2:5347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5347) · [glCheckFramebufferStatus.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCheckFramebufferStatus.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cbb464985aa3cade).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCheckNamedFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L32037)

  **Call shape [`glCheckNamedFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L32037):**

  ```lm2
  image\gpu\sdl\glCheckNamedFramebufferStatus(input_framebuffer input_target)
  ```

  Source: [SDL_opengl_glext.h:3054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3054) · [LMX adapter: image.lm2:32029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32029) · [glCheckFramebufferStatus.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCheckFramebufferStatus.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ae876df4820a6c5).

  **Further reading:** [DevDocs: glCheckNamedFramebufferStatus](https://devdocs.io/opengl~4/glcheckframebufferstatus.xhtml#glCheckNamedFramebufferStatus) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCheckNamedFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L32043)

  **Call shape [`glCheckNamedFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L32043):**

  ```lm2
  image\gpu\sdl\glCheckNamedFramebufferStatusEXT(input_framebuffer input_target)
  ```

  Source: [SDL_opengl_glext.h:7534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7534) · [LMX adapter: image.lm2:32029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32029) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_999313e5d669c2ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtGetFramebuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L45479)

  **Call shape [`glExtGetFramebuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L45479):**

  ```lm2
  image\gpu\sdl\glExtGetFramebuffersQCOM(input_framebuffers input_maxFramebuffers input_numFramebuffers)
  ```

  Source: [SDL_opengles2_gl2ext.h:3861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3861) · [LMX adapter: image.lm2:45470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45470) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_34196e9df991ab4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L16631)

  **Call shape [`glGetFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L16631):**

  ```lm2
  image\gpu\sdl\glGetFramebufferParameterfvAMD(input_target input_pname input_numsamples input_pixelindex input_size input_values)
  ```

  Source: [SDL_opengl_glext.h:5773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5773) · [LMX adapter: image.lm2:16616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16616) · [gl.xml:13776](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13776)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f40a9557d309d9cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17384)

  **Call shape [`glGetFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17384):**

  ```lm2
  image\gpu\sdl\glGetFramebufferParameteriv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2775) · [LMX adapter: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17332) · [glGetFramebufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetFramebufferParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fed1e87bcedb93e6).

  **Further reading:** [DevDocs: glGetFramebufferParameteriv](https://devdocs.io/opengl~4/glgetframebufferparameter.xhtml#glGetFramebufferParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L35422)

  **Call shape [`glGetFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L35422):**

  ```lm2
  image\gpu\sdl\glGetFramebufferParameterivEXT(input_framebuffer input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7545) · [LMX adapter: image.lm2:35413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35413) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_82b00225c8e61512).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFramebufferParameterivMESA`](../../docs/core_catalog/bindings/image.lm2#L17391)

  **Call shape [`glGetFramebufferParameterivMESA`](../../docs/core_catalog/bindings/image.lm2#L17391):**

  ```lm2
  image\gpu\sdl\glGetFramebufferParameterivMESA(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:9681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9681) · [LMX adapter: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-17332) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c6b148841715bfd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L34724)

  **Call shape [`glGetNamedFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L34724):**

  ```lm2
  image\gpu\sdl\glGetNamedFramebufferParameterfvAMD(input_framebuffer input_pname input_numsamples input_pixelindex input_size input_values)
  ```

  Source: [SDL_opengl_glext.h:5774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5774) · [LMX adapter: image.lm2:34709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34709) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_089bec03530768b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L35409)

  **Call shape [`glGetNamedFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L35409):**

  ```lm2
  image\gpu\sdl\glGetNamedFramebufferParameteriv(input_framebuffer input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:3055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3055) · [LMX adapter: image.lm2:35400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35400) · [glGetFramebufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetFramebufferParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_44d4f70dcda31aa6).

  **Further reading:** [DevDocs: glGetNamedFramebufferParameteriv](https://devdocs.io/opengl~4/glgetframebufferparameter.xhtml#glGetNamedFramebufferParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L35429)

  **Call shape [`glGetNamedFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L35429):**

  ```lm2
  image\gpu\sdl\glGetNamedFramebufferParameterivEXT(input_framebuffer input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7577) · [LMX adapter: image.lm2:35413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35413) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff3dadc468f6bfa2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L8530)

  **Call shape [`glIsFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L8530):**

  ```lm2
  image\gpu\sdl\glIsFramebuffer(input_framebuffer)
  ```

  Source: [SDL_opengl_glext.h:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1566) · [LMX adapter: image.lm2:8525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8525) · [glIsFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca938d2ed3402a52).

  **Further reading:** [DevDocs: glIsFramebuffer](https://devdocs.io/opengl~4/glisframebuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L8535)

  **Call shape [`glIsFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L8535):**

  ```lm2
  image\gpu\sdl\glIsFramebufferEXT(input_framebuffer)
  ```

  Source: [SDL_opengl_glext.h:7782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7782) · [LMX adapter: image.lm2:8525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8525) · [glIsFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_258598cc8052d152).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResolveMultisampleFramebufferAPPLE`](../../docs/core_catalog/bindings/image.lm2#L48458)

  **Call shape [`glResolveMultisampleFramebufferAPPLE`](../../docs/core_catalog/bindings/image.lm2#L48458):**

  ```lm2
  image\gpu\sdl\glResolveMultisampleFramebufferAPPLE()
  ```

  Source: [SDL_opengles2_gl2ext.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-974) · [LMX adapter: image.lm2:48443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48443)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_38e9237b79d7b6ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-framebuffers-destination"></a>
### Read and draw buffers

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `framebuffer` | Framebuffer or renderbuffer. target selects the current binding; named variants take an object directly. |
| `buf`, `bufs`, `n`, `src`, `mode` | Selected read buffer, or draw-buffer array and count. |
| `index`, `indices`, `location` | Target indices and corresponding shader output locations. |

- [`image\gpu\glFramebufferDrawBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32007)

  **Call shape [`glFramebufferDrawBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32007):**

  ```lm2
  image\gpu\sdl\glFramebufferDrawBufferEXT(input_framebuffer input_mode)
  ```

  Source: [SDL_opengl_glext.h:7542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7542) · [LMX adapter: image.lm2:32000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32000) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3182beffdc801336).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L41404)

  **Call shape [`glFramebufferDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L41404):**

  ```lm2
  image\gpu\sdl\glFramebufferDrawBuffersEXT(input_framebuffer input_n input_bufs)
  ```

  Source: [SDL_opengl_glext.h:7543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7543) · [LMX adapter: image.lm2:41395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41395) · [gl.xml:12451](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12451)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e4b61ad25b600104).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferReadBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32013)

  **Call shape [`glFramebufferReadBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32013):**

  ```lm2
  image\gpu\sdl\glFramebufferReadBufferEXT(input_framebuffer input_mode)
  ```

  Source: [SDL_opengl_glext.h:7544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7544) · [LMX adapter: image.lm2:32000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32000) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_06c2389d94413078).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L31996)

  **Call shape [`glNamedFramebufferDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L31996):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferDrawBuffer(input_framebuffer input_buf)
  ```

  Source: [SDL_opengl_glext.h:3044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3044) · [LMX adapter: image.lm2:31984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31984) · [glDrawBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce4de7392485b800).

  **Further reading:** [DevDocs: glNamedFramebufferDrawBuffer](https://devdocs.io/opengl~4/gldrawbuffer.xhtml#glNamedFramebufferDrawBuffer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L41412)

  **Call shape [`glNamedFramebufferDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L41412):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferDrawBuffers(input_framebuffer input_n input_bufs)
  ```

  Source: [SDL_opengl_glext.h:3045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3045) · [LMX adapter: image.lm2:41395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41395) · [glDrawBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_279f374a86da918c).

  **Further reading:** [DevDocs: glNamedFramebufferDrawBuffers](https://devdocs.io/opengl~4/gldrawbuffers.xhtml#glNamedFramebufferDrawBuffers) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L32025)

  **Call shape [`glNamedFramebufferReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L32025):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferReadBuffer(input_framebuffer input_src)
  ```

  Source: [SDL_opengl_glext.h:3046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3046) · [LMX adapter: image.lm2:32017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32017) · [glReadBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_37910ce850dae511).

  **Further reading:** [DevDocs: glNamedFramebufferReadBuffer](https://devdocs.io/opengl~4/glreadbuffer.xhtml#glNamedFramebufferReadBuffer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L4961)

  **Call shape [`glDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L4961):**

  ```lm2
  image\gpu\sdl\glDrawBuffer(input_mode)
  ```

  <a id="worked-capi_13de91a395fb1122"></a>
  **LMX example · `glDrawBuffer`**

  Count calls to `glDrawBuffer` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glDrawBuffer(mode)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-831) · [LMX adapter: image.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4932) · [glDrawBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_13de91a395fb1122).

  **Further reading:** [DevDocs: glDrawBuffer](https://devdocs.io/opengl~4/gldrawbuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L30617)

  **Call shape [`glDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L30617):**

  ```lm2
  image\gpu\sdl\glDrawBuffers(input_n input_bufs)
  ```

  Source: [SDL_opengl_glext.h:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1041) · [LMX adapter: image.lm2:30609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30609) · [glDrawBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e775df1950ba7079).

  **Further reading:** [DevDocs: glDrawBuffers](https://devdocs.io/opengl~4/gldrawbuffers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L30624)

  **Call shape [`glDrawBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L30624):**

  ```lm2
  image\gpu\sdl\glDrawBuffersARB(input_n input_bufs)
  ```

  Source: [SDL_opengl_glext.h:3421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3421) · [LMX adapter: image.lm2:30609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30609) · [glDrawBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ed70a8b26752d18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawBuffersATI`](../../docs/core_catalog/bindings/image.lm2#L30631)

  **Call shape [`glDrawBuffersATI`](../../docs/core_catalog/bindings/image.lm2#L30631):**

  ```lm2
  image\gpu\sdl\glDrawBuffersATI(input_n input_bufs)
  ```

  Source: [SDL_opengl_glext.h:6342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6342) · [LMX adapter: image.lm2:30609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30609) · [glDrawBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a8f6ef4de71c498e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30643)

  **Call shape [`glDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30643):**

  ```lm2
  image\gpu\sdl\glDrawBuffersEXT(input_n input_bufs)
  ```

  Source: [SDL_opengles2_gl2ext.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1349) · [LMX adapter: image.lm2:30635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30635) · [glDrawBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a64f9d0272b82bea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawBuffersIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L29679)

  **Call shape [`glDrawBuffersIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L29679):**

  ```lm2
  image\gpu\sdl\glDrawBuffersIndexedEXT(input_n input_location input_indices)
  ```

  Source: [SDL_opengles2_gl2ext.h:1671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1671) · [LMX adapter: image.lm2:29670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29670) · [gl.xml:11290](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b241c3ed9dca7b96).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawBuffersNV`](../../docs/core_catalog/bindings/image.lm2#L30649)

  **Call shape [`glDrawBuffersNV`](../../docs/core_catalog/bindings/image.lm2#L30649):**

  ```lm2
  image\gpu\sdl\glDrawBuffersNV(input_n input_bufs)
  ```

  Source: [SDL_opengles2_gl2ext.h:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2794) · [LMX adapter: image.lm2:30635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30635) · [gl.xml:11296](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11296)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_236d6b96d54ae3e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L4981)

  **Call shape [`glReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L4981):**

  ```lm2
  image\gpu\sdl\glReadBuffer(input_mode)
  ```

  Source: [SDL_opengl.h:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-833) · [LMX adapter: image.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4932) · [glReadBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b44cbc102276776d).

  **Further reading:** [DevDocs: glReadBuffer](https://devdocs.io/opengl~4/glreadbuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReadBufferIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L19276)

  **Call shape [`glReadBufferIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L19276):**

  ```lm2
  image\gpu\sdl\glReadBufferIndexedEXT(input_src input_index)
  ```

  Source: [SDL_opengles2_gl2ext.h:1670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1670) · [LMX adapter: image.lm2:19269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19269) · [gl.xml:22346](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22346)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b184d8aaa308abe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReadBufferNV`](../../docs/core_catalog/bindings/image.lm2#L4997)

  **Call shape [`glReadBufferNV`](../../docs/core_catalog/bindings/image.lm2#L4997):**

  ```lm2
  image\gpu\sdl\glReadBufferNV(input_mode)
  ```

  Source: [SDL_opengles2_gl2ext.h:3539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3539) · [LMX adapter: image.lm2:4992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4992) · [gl.xml:22351](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22351)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d20b5e9513fdea60).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-framebuffers-parameters"></a>
### Framebuffer parameters and sample locations

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `framebuffer`, `target` | Framebuffer or renderbuffer. target selects the current binding; named variants take an object directly. |
| `pname`, `param`, `values` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `count`, `start`, `numsamples`, `pixelindex`, `v`, `gpu` | Sample-position count/range start, pixel/GPU index and coordinate array. |
| `numLayers`, `layer`, `focalPointsPerLayer`, `focalPoint`, `focalX`, `focalY`, `gainX`, `gainY`, `foveaArea` | Foveated-rendering layers/focal points: point count, coordinates, gain and high-detail area. |
| `requestedFeatures`, `providedFeatures` | Requested and actually available foveated-rendering flags. |

- [`image\gpu\glFramebufferFoveationConfigQCOM`](../../docs/core_catalog/bindings/image.lm2#L43770)

  **Call shape [`glFramebufferFoveationConfigQCOM`](../../docs/core_catalog/bindings/image.lm2#L43770):**

  ```lm2
  image\gpu\sdl\glFramebufferFoveationConfigQCOM(input_framebuffer input_numLayers input_focalPointsPerLayer input_requestedFeatures input_providedFeatures)
  ```

  Source: [SDL_opengles2_gl2ext.h:3898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3898) · [LMX adapter: image.lm2:43757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43757) · [gl.xml:12463](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12463)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a5e128e5793bcab5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L43590)

  **Call shape [`glFramebufferFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L43590):**

  ```lm2
  image\gpu\sdl\glFramebufferFoveationParametersQCOM(input_framebuffer input_layer input_focalPoint input_focalX input_focalY input_gainX input_gainY input_foveaArea)
  ```

  Source: [SDL_opengles2_gl2ext.h:3899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3899) · [LMX adapter: image.lm2:43571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43571) · [gl.xml:12471](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12471)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2094848dcec659fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L14800)

  **Call shape [`glFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L14800):**

  ```lm2
  image\gpu\sdl\glFramebufferParameteri(input_target input_pname input_param)
  ```

  <a id="worked-capi_90680d3989b4a9b6"></a>
  **LMX example · `glFramebufferParameteri`**

  Count calls to `glFramebufferParameteri` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glFramebufferParameteri(target pname param)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:2774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2774) · [LMX adapter: image.lm2:14784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14784) · [glFramebufferParameteri.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferParameteri.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90680d3989b4a9b6).

  **Further reading:** [DevDocs: glFramebufferParameteri](https://devdocs.io/opengl~4/glframebufferparameteri.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferParameteriMESA`](../../docs/core_catalog/bindings/image.lm2#L14807)

  **Call shape [`glFramebufferParameteriMESA`](../../docs/core_catalog/bindings/image.lm2#L14807):**

  ```lm2
  image\gpu\sdl\glFramebufferParameteriMESA(input_target input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:9680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9680) · [LMX adapter: image.lm2:14784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-14784) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e0872f26015be91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L24421)

  **Call shape [`glFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L24421):**

  ```lm2
  image\gpu\sdl\glFramebufferSampleLocationsfvARB(input_target input_start input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:4300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4300) · [LMX adapter: image.lm2:24410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24410) · [gl.xml:12522](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12522)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e600877fee6cf0f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L24429)

  **Call shape [`glFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L24429):**

  ```lm2
  image\gpu\sdl\glFramebufferSampleLocationsfvNV(input_target input_start input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:11331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11331) · [LMX adapter: image.lm2:24410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24410) · [gl.xml:12529](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12529)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_96525ac64ebe77df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L25172)

  **Call shape [`glFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L25172):**

  ```lm2
  image\gpu\sdl\glFramebufferSamplePositionsfvAMD(input_target input_numsamples input_pixelindex input_values)
  ```

  Source: [SDL_opengl_glext.h:5771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5771) · [LMX adapter: image.lm2:25161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25161) · [gl.xml:12536](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12536)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_66e67eec9cc59abf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L43734)

  **Call shape [`glMulticastFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L43734):**

  ```lm2
  image\gpu\sdl\glMulticastFramebufferSampleLocationsfvNV(input_gpu input_framebuffer input_start input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:10452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10452) · [LMX adapter: image.lm2:43721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43721) · [gl.xml:19233](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19233)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41fa525dde5377cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L33022)

  **Call shape [`glNamedFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L33022):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferParameteri(input_framebuffer input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:3041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3041) · [LMX adapter: image.lm2:33013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33013) · [glFramebufferParameteri.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferParameteri.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_06754e2b7740f89b).

  **Further reading:** [DevDocs: glNamedFramebufferParameteri](https://devdocs.io/opengl~4/glframebufferparameteri.xhtml#glNamedFramebufferParameteri) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L33029)

  **Call shape [`glNamedFramebufferParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L33029):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferParameteriEXT(input_framebuffer input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:7576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7576) · [LMX adapter: image.lm2:33013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33013) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f1367e4e21117c88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L43449)

  **Call shape [`glNamedFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L43449):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferSampleLocationsfvARB(input_framebuffer input_start input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:4301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4301) · [LMX adapter: image.lm2:43438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43438) · [gl.xml:19433](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19433)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e6c4874ab1cc9e49).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L43457)

  **Call shape [`glNamedFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L43457):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferSampleLocationsfvNV(input_framebuffer input_start input_count input_v)
  ```

  Source: [SDL_opengl_glext.h:11332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11332) · [LMX adapter: image.lm2:43438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43438) · [gl.xml:19440](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19440)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e53390c638d86075).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L43847)

  **Call shape [`glNamedFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L43847):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferSamplePositionsfvAMD(input_framebuffer input_numsamples input_pixelindex input_values)
  ```

  Source: [SDL_opengl_glext.h:5772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5772) · [LMX adapter: image.lm2:43836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43836) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f757266491fe0bc5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-framebuffers-managed"></a>
### Framebuffer setup and resizing

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `fb`, `desc` | Framebuffer and its attachment/state description. |

- [`image\gpu\sfb_resize`](../../docs/core_catalog/bindings/image.lm2#L57684)

  resize internal images (no-op if resize isn't needed), return true when images had to be re-created

  **Call shape [`sfb_resize`](../../docs/core_catalog/bindings/image.lm2#L57684):**

  ```lm2
  image\gpu\sokol\sfb_resize(input_fb input_desc)
  ```

  <a id="worked-capi_52e8da7ad0fd667e"></a>
  **LMX example · `sfb_resize`**

  Record the answer from `sfb_resize` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sokol\sfb_resize(fb desc)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [sokol_framebuffer.h:5612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5612) · [LMX adapter: image.lm2:57676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57676)

  Source: [sokol_framebuffer.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-540) · [LMX adapter: image.lm2:57676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57676) · [sokol_framebuffer.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-541) · [LMX adapter: image.lm2:57676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57676)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_52e8da7ad0fd667e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfb_setup`](../../docs/core_catalog/bindings/image.lm2#L58894)

  setup sokol-framebuffer

  **Call shape [`sfb_setup`](../../docs/core_catalog/bindings/image.lm2#L58894):**

  ```lm2
  image\gpu\sokol\sfb_setup(input_desc)
  ```

  **Implementation in header:** [sokol_framebuffer.h:5506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5506) · [LMX adapter: image.lm2:58889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58889)

  Source: [sokol_framebuffer.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-531) · [LMX adapter: image.lm2:58889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58889) · [sokol_framebuffer.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-532) · [LMX adapter: image.lm2:58889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58889)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_11c4cd32053f073a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfb_shutdown`](../../docs/core_catalog/bindings/image.lm2#L58626)

  shutdown sokol-framebuffer

  **Call shape [`sfb_shutdown`](../../docs/core_catalog/bindings/image.lm2#L58626):**

  ```lm2
  image\gpu\sokol\sfb_shutdown()
  ```

  **Implementation in header:** [sokol_framebuffer.h:5517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5517) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  Source: [sokol_framebuffer.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-533) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557) · [sokol_framebuffer.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-534) · [LMX adapter: image.lm2:58557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-58557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_277e5712b3f60aaa).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfb_update`](../../docs/core_catalog/bindings/image.lm2#L57696)

  update framebuffer and/or color palette content (must be called outside any sokol-gfx pass)

  **Call shape [`sfb_update`](../../docs/core_catalog/bindings/image.lm2#L57696):**

  ```lm2
  image\gpu\sokol\sfb_update(input_fb input_desc)
  ```

  **Implementation in header:** [sokol_framebuffer.h:5648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5648) · [LMX adapter: image.lm2:57689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57689)

  Source: [sokol_framebuffer.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-542) · [LMX adapter: image.lm2:57689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57689) · [sokol_framebuffer.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-543) · [LMX adapter: image.lm2:57689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57689)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_54a5499b232860c8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
