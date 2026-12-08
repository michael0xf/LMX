# Framebuffers and render targets

Framebuffers and render targets — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L56595) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2707) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\BeginGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L46065)

  Begins a render pass on a command buffer.

  **Result:** a render pass handle.

  **Call shape [`SDL_BeginGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L46065):**

  ```lm2
  image\gpu\sdl\BeginGPURenderPass(input_command_buffer input_color_target_infos input_num_color_targets input_depth_stencil_target_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_gpu.c:1784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1784)

  Source: [SDL_gpu.c:1782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/gpu/SDL_gpu.c#L1782) · [SDL_gpu.h:3251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3251)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb2725d3f8435997).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_BeginGPURenderPass](https://wiki.libsdl.org/SDL3/SDL_BeginGPURenderPass) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\EndGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L49108)

  Ends the given render pass.

  **Call shape [`SDL_EndGPURenderPass`](../../docs/core_catalog/bindings/image.lm2#L49108):**

  ```lm2
  image\gpu\sdl\EndGPURenderPass(input_render_pass)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_gpu.c:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2433)

  Source: [SDL_gpu.h:3651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3651) · [SDL_gpu.h:3661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L3661)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9de3cdba1bbe747e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_EndGPURenderPass](https://wiki.libsdl.org/SDL3/SDL_EndGPURenderPass) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L49223)

  Get the current render target.

  **Result:** the current render target or NULL for the default render target.

  **Call shape [`SDL_GetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L49223):**

  ```lm2
  image\gpu\sdl\GetRenderTarget(input_renderer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_render.c:2832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2832)

  Source: [SDL_render.h:1514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L1514) · [SDL_render.h:1529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L1529)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d82169afd5d03a4b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRenderTarget](https://wiki.libsdl.org/SDL3/SDL_GetRenderTarget) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L47389)

  Set a texture as the current rendering target.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetRenderTarget`](../../docs/core_catalog/bindings/image.lm2#L47389):**

  ```lm2
  image\gpu\sdl\SetRenderTarget(input_renderer input_texture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_render.c:2776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2776)

  Source: [SDL_render.h:1487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L1487) · [SDL_render.h:1512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L1512)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_deab1c7bf09c9096).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetRenderTarget](https://wiki.libsdl.org/SDL3/SDL_SetRenderTarget) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glApplyFramebufferAttachmentCMAAINTEL`](../../docs/core_catalog/bindings/image.lm2#L48584)

  **Call shape [`glApplyFramebufferAttachmentCMAAINTEL`](../../docs/core_catalog/bindings/image.lm2#L48584):**

  ```lm2
  image\gpu\sdl\glApplyFramebufferAttachmentCMAAINTEL()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:9574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9574)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_15e5e6b92e77abd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L23968)

  **Call shape [`glBindFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L23968):**

  ```lm2
  image\gpu\sdl\glBindFramebuffer(input_target input_framebuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1567) · [glBindFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d410ff438b9f0b2).

  **Further reading:** [DevDocs: glBindFramebuffer](https://devdocs.io/opengl~4/glbindframebuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L23974)

  **Call shape [`glBindFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L23974):**

  ```lm2
  image\gpu\sdl\glBindFramebufferEXT(input_target input_framebuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7783) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d91064ebe619ae00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L24161)

  **Call shape [`glBindRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L24161):**

  ```lm2
  image\gpu\sdl\glBindRenderbuffer(input_target input_renderbuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1561) · [glBindRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindRenderbuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dfb31b79733a37ce).

  **Further reading:** [DevDocs: glBindRenderbuffer](https://devdocs.io/opengl~4/glbindrenderbuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L24167)

  **Call shape [`glBindRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L24167):**

  ```lm2
  image\gpu\sdl\glBindRenderbufferEXT(input_target input_renderbuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7777) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e37919db508bf8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L30915)

  **Call shape [`glCreateRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L30915):**

  ```lm2
  image\gpu\sdl\glCreateRenderbuffers(input_n input_renderbuffers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3057) · [glCreateRenderbuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateRenderbuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61e1148682aa8049).

  **Further reading:** [DevDocs: glCreateRenderbuffers](https://devdocs.io/opengl~4/glcreaterenderbuffers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L31348)

  **Call shape [`glDeleteRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L31348):**

  ```lm2
  image\gpu\sdl\glDeleteRenderbuffers(input_n input_renderbuffers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1562) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a8c86fb9fb45894).

  **Further reading:** [DevDocs: glDeleteRenderbuffers](https://devdocs.io/opengl~4/gldeleterenderbuffers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L31354)

  **Call shape [`glDeleteRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L31354):**

  ```lm2
  image\gpu\sdl\glDeleteRenderbuffersEXT(input_n input_renderbuffers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7778) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a285cccb48e9b768).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEGLImageTargetRenderbufferStorageOES`](../../docs/core_catalog/bindings/image.lm2#L13794)

  **Call shape [`glEGLImageTargetRenderbufferStorageOES`](../../docs/core_catalog/bindings/image.lm2#L13794):**

  ```lm2
  image\gpu\sdl\glEGLImageTargetRenderbufferStorageOES(input_target input_image)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L244) · [gl.xml:11707](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11707)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11daae99cf22dae7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtGetRenderbuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L45907)

  **Call shape [`glExtGetRenderbuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L45907):**

  ```lm2
  image\gpu\sdl\glExtGetRenderbuffersQCOM(input_renderbuffers input_maxRenderbuffers input_numRenderbuffers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3860) · [gl.xml:12063](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12063)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a370732a1cccf40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L14263)

  **Call shape [`glFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L14263):**

  ```lm2
  image\gpu\sdl\glFramebufferRenderbuffer(input_target input_attachment input_renderbuffertarget input_renderbuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1574) · [glFramebufferRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferRenderbuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb7a16abd73db056).

  **Further reading:** [DevDocs: glFramebufferRenderbuffer](https://devdocs.io/opengl~4/glframebufferrenderbuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L14272)

  **Call shape [`glFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L14272):**

  ```lm2
  image\gpu\sdl\glFramebufferRenderbufferEXT(input_target input_attachment input_renderbuffertarget input_renderbuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7790) · [glFramebufferRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferRenderbuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f7645fef67e635d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L30921)

  **Call shape [`glGenRenderbuffers`](../../docs/core_catalog/bindings/image.lm2#L30921):**

  ```lm2
  image\gpu\sdl\glGenRenderbuffers(input_n input_renderbuffers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1563) · [glGenRenderbuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenRenderbuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab76b35e3537b92b).

  **Further reading:** [DevDocs: glGenRenderbuffers](https://devdocs.io/opengl~4/glgenrenderbuffers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30927)

  **Call shape [`glGenRenderbuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30927):**

  ```lm2
  image\gpu\sdl\glGenRenderbuffersEXT(input_n input_renderbuffers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7779) · [glGenRenderbuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenRenderbuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a6a784dfea33f57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L36096)

  **Call shape [`glGetNamedRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L36096):**

  ```lm2
  image\gpu\sdl\glGetNamedRenderbufferParameteriv(input_renderbuffer input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3060) · [glGetRenderbufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetRenderbufferParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_06c1e56c8f69a7a5).

  **Further reading:** [DevDocs: glGetNamedRenderbufferParameteriv](https://devdocs.io/opengl~4/glgetrenderbufferparameter.xhtml#glGetNamedRenderbufferParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L36103)

  **Call shape [`glGetNamedRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L36103):**

  ```lm2
  image\gpu\sdl\glGetNamedRenderbufferParameterivEXT(input_renderbuffer input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7531) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2376ec75da21ba18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17888)

  **Call shape [`glGetRenderbufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17888):**

  ```lm2
  image\gpu\sdl\glGetRenderbufferParameteriv(input_target input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1565) · [glGetRenderbufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetRenderbufferParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9dc0d4376e58fff8).

  **Further reading:** [DevDocs: glGetRenderbufferParameteriv](https://devdocs.io/opengl~4/glgetrenderbufferparameter.xhtml#glGetRenderbufferParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17896)

  **Call shape [`glGetRenderbufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L17896):**

  ```lm2
  image\gpu\sdl\glGetRenderbufferParameterivEXT(input_target input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7781) · [glGetRenderbufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetRenderbufferParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_feb5d18af20bddde).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L9334)

  **Call shape [`glIsRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L9334):**

  ```lm2
  image\gpu\sdl\glIsRenderbuffer(input_renderbuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1560) · [glIsRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsRenderbuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa0dbb3d948562b3).

  **Further reading:** [DevDocs: glIsRenderbuffer](https://devdocs.io/opengl~4/glisrenderbuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L9339)

  **Call shape [`glIsRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L9339):**

  ```lm2
  image\gpu\sdl\glIsRenderbufferEXT(input_renderbuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7776) · [glIsRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsRenderbuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_454134f2d5cf9138).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L16713)

  **Call shape [`glMultiTexRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L16713):**

  ```lm2
  image\gpu\sdl\glMultiTexRenderbufferEXT(input_texunit input_target input_renderbuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7551) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3074d3ee1d53c075).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L33071)

  **Call shape [`glNamedFramebufferRenderbuffer`](../../docs/core_catalog/bindings/image.lm2#L33071):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferRenderbuffer(input_framebuffer input_attachment input_renderbuffertarget input_renderbuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3040) · [glFramebufferRenderbuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferRenderbuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67891de8bd60849c).

  **Further reading:** [DevDocs: glNamedFramebufferRenderbuffer](https://devdocs.io/opengl~4/glframebufferrenderbuffer.xhtml#glNamedFramebufferRenderbuffer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L33079)

  **Call shape [`glNamedFramebufferRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L33079):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferRenderbufferEXT(input_framebuffer input_attachment input_renderbuffertarget input_renderbuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7538) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_453b54ddd9663c97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L34507)

  **Call shape [`glNamedRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L34507):**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorage(input_renderbuffer input_internalformat input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3058) · [glRenderbufferStorage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_23f028ba61f256f4).

  **Further reading:** [DevDocs: glNamedRenderbufferStorage](https://devdocs.io/opengl~4/glrenderbufferstorage.xhtml#glNamedRenderbufferStorage) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L34515)

  **Call shape [`glNamedRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L34515):**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorageEXT(input_renderbuffer input_internalformat input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7530) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_74a05c04367e4f76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L41060)

  **Call shape [`glNamedRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L41060):**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorageMultisample(input_renderbuffer input_samples input_internalformat input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3059) · [glRenderbufferStorageMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorageMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c1cd5b7a90cfc27).

  **Further reading:** [DevDocs: glNamedRenderbufferStorageMultisample](https://devdocs.io/opengl~4/glrenderbufferstoragemultisample.xhtml#glNamedRenderbufferStorageMultisample) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L41341)

  **Call shape [`glNamedRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L41341):**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorageMultisampleAdvancedAMD(input_renderbuffer input_samples input_storageSamples input_internalformat input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5756) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b8cf164f3fd41b4b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedRenderbufferStorageMultisampleCoverageEXT`](../../docs/core_catalog/bindings/image.lm2#L41322)

  **Call shape [`glNamedRenderbufferStorageMultisampleCoverageEXT`](../../docs/core_catalog/bindings/image.lm2#L41322):**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorageMultisampleCoverageEXT(input_renderbuffer input_coverageSamples input_colorSamples input_internalformat input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7533) · [gl.xml:19661](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19661)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b777fff750bfe05e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L41069)

  **Call shape [`glNamedRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L41069):**

  ```lm2
  image\gpu\sdl\glNamedRenderbufferStorageMultisampleEXT(input_renderbuffer input_samples input_internalformat input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7532) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c5d5bcc8c0bfd66).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L16318)

  **Call shape [`glRenderbufferStorage`](../../docs/core_catalog/bindings/image.lm2#L16318):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorage(input_target input_internalformat input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1564) · [glRenderbufferStorage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5dcd404eb1a53d4c).

  **Further reading:** [DevDocs: glRenderbufferStorage](https://devdocs.io/opengl~4/glrenderbufferstorage.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L16327)

  **Call shape [`glRenderbufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L16327):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageEXT(input_target input_internalformat input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7780) · [glRenderbufferStorage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorage.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a84dd07fdb67cade).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L22466)

  **Call shape [`glRenderbufferStorageMultisample`](../../docs/core_catalog/bindings/image.lm2#L22466):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisample(input_target input_samples input_internalformat input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1578) · [glRenderbufferStorageMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorageMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_349940d74f475a93).

  **Further reading:** [DevDocs: glRenderbufferStorageMultisample](https://devdocs.io/opengl~4/glrenderbufferstoragemultisample.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisampleANGLE`](../../docs/core_catalog/bindings/image.lm2#L22493)

  **Call shape [`glRenderbufferStorageMultisampleANGLE`](../../docs/core_catalog/bindings/image.lm2#L22493):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleANGLE(input_target input_samples input_internalformat input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L884) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_83c3db36d6f669c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisampleAPPLE`](../../docs/core_catalog/bindings/image.lm2#L22502)

  **Call shape [`glRenderbufferStorageMultisampleAPPLE`](../../docs/core_catalog/bindings/image.lm2#L22502):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleAPPLE(input_target input_samples input_internalformat input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L973) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f95e4535f09dffd2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L23265)

  **Call shape [`glRenderbufferStorageMultisampleAdvancedAMD`](../../docs/core_catalog/bindings/image.lm2#L23265):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleAdvancedAMD(input_target input_samples input_storageSamples input_internalformat input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5755) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8e052a62bccc126a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L23246)

  **Call shape [`glRenderbufferStorageMultisampleCoverageNV`](../../docs/core_catalog/bindings/image.lm2#L23246):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleCoverageNV(input_target input_coverageSamples input_colorSamples input_internalformat input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10400) · [gl.xml:22565](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22565)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0039ba9b09bc1bf1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L22476)

  **Call shape [`glRenderbufferStorageMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L22476):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleEXT(input_target input_samples input_internalformat input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7695) · [glRenderbufferStorageMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorageMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d1a19a632fe5c26).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L22511)

  **Call shape [`glRenderbufferStorageMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L22511):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleIMG(input_target input_samples input_internalformat input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:2419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2419) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bc2c6704b9f4044c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderbufferStorageMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L22521)

  **Call shape [`glRenderbufferStorageMultisampleNV`](../../docs/core_catalog/bindings/image.lm2#L22521):**

  ```lm2
  image\gpu\sdl\glRenderbufferStorageMultisampleNV(input_target input_samples input_internalformat input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:2919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2919) · [glRenderbufferStorageMultisample.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glRenderbufferStorageMultisample.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d46056b5675678fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTexRenderbufferNV`](../../docs/core_catalog/bindings/image.lm2#L24173)

  **Call shape [`glTexRenderbufferNV`](../../docs/core_catalog/bindings/image.lm2#L24173):**

  ```lm2
  image\gpu\sdl\glTexRenderbufferNV(input_target input_renderbuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10255) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4d611e9bba1b6bed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L34705)

  **Call shape [`glTextureRenderbufferEXT`](../../docs/core_catalog/bindings/image.lm2#L34705):**

  ```lm2
  image\gpu\sdl\glTextureRenderbufferEXT(input_texture input_target input_renderbuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7550) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f0e58fef7eac1821).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sfb_render`](../../docs/core_catalog/bindings/image.lm2#L60282)

  draw framebuffer content with default shader (must be called inside a sokol-gfx render pass)

  **Call shape [`sfb_render`](../../docs/core_catalog/bindings/image.lm2#L60282):**

  ```lm2
  image\gpu\sokol\sfb_render(input_fb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_framebuffer.h:5708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5708)

  Source: [sokol_framebuffer.h:544](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L544) · [sokol_framebuffer.h:545](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L545)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_28e1fb3c968a5a5c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfb_render_ex`](../../docs/core_catalog/bindings/image.lm2#L58465)

  draw framebuffer content with injected shader (must be called inside a sokol-gfx render pass)

  **Call shape [`sfb_render_ex`](../../docs/core_catalog/bindings/image.lm2#L58465):**

  ```lm2
  image\gpu\sokol\sfb_render_ex(input_fb input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_framebuffer.h:5714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5714)

  Source: [sokol_framebuffer.h:546](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L546) · [sokol_framebuffer.h:547](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L547)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_bfc15723a39ef88a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_begin_pass`](../../docs/core_catalog/bindings/image.lm2#L59814)

  render and compute functions

  **Call shape [`sg_begin_pass`](../../docs/core_catalog/bindings/image.lm2#L59814):**

  ```lm2
  image\gpu\sokol\sg_begin_pass(input_pass)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_gfx.h:29521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29521)

  Source: [sokol_gfx.h:6310](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6310) · [sokol_gfx.h:6311](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6311)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_083a7f9f856384e9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_begin_pass](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6311)

- [`image\gpu\sg_end_pass`](../../docs/core_catalog/bindings/image.lm2#L59453)

  **Call shape [`sg_end_pass`](../../docs/core_catalog/bindings/image.lm2#L59453):**

  ```lm2
  image\gpu\sokol\sg_end_pass()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gfx.h:29843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29843)

  Source: [sokol_gfx.h:6324](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6324)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5820b1e798b883c5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_end_pass](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6324)

- [`image\gpu\sg_wgpu_render_pass_encoder`](../../docs/core_catalog/bindings/image.lm2#L58888)

  WebGPU: return WGPURenderPassEncoder of current pass (returns 0 when outside pass or in a compute pass)

  **Call shape [`sg_wgpu_render_pass_encoder`](../../docs/core_catalog/bindings/image.lm2#L58888):**

  ```lm2
  image\gpu\sokol\sg_wgpu_render_pass_encoder()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gfx.h:30834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30834)

  Source: [sokol_gfx.h:6588](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6588) · [sokol_gfx.h:6589](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6589)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a400a586145299da).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_wgpu_render_pass_encoder](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6589)

<a id="family-framebuffers-lifetime"></a>
### Creation and release

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `fb`, `framebuffers`, `n`, `desc` | Framebuffer or ID array and count; desc describes attached images. Creation fills IDs, deletion reads them. |

- [`image\gpu\glCreateFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L30756)

  **Call shape [`glCreateFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L30756):**

  ```lm2
  image\gpu\sdl\glCreateFramebuffers(input_n input_framebuffers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3039) · [glCreateFramebuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateFramebuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e1b073e7cfad99bf).

  **Further reading:** [DevDocs: glCreateFramebuffers](https://devdocs.io/opengl~4/glcreateframebuffers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L31218)

  **Call shape [`glDeleteFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L31218):**

  ```lm2
  image\gpu\sdl\glDeleteFramebuffers(input_n input_framebuffers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1568) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa3a0354b6b87513).

  **Further reading:** [DevDocs: glDeleteFramebuffers](https://devdocs.io/opengl~4/gldeleteframebuffers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L31224)

  **Call shape [`glDeleteFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L31224):**

  ```lm2
  image\gpu\sdl\glDeleteFramebuffersEXT(input_n input_framebuffers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7784) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e07e743ddd14a871).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L30762)

  **Call shape [`glGenFramebuffers`](../../docs/core_catalog/bindings/image.lm2#L30762):**

  ```lm2
  image\gpu\sdl\glGenFramebuffers(input_n input_framebuffers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1569) · [glGenFramebuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenFramebuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_68cacafd18f74040).

  **Further reading:** [DevDocs: glGenFramebuffers](https://devdocs.io/opengl~4/glgenframebuffers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30768)

  **Call shape [`glGenFramebuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L30768):**

  ```lm2
  image\gpu\sdl\glGenFramebuffersEXT(input_n input_framebuffers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7785) · [glGenFramebuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenFramebuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d5323b29b8d33f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\sfb_destroy_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L60276)

  destroy framebuffer object

  **Call shape [`sfb_destroy_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L60276):**

  ```lm2
  image\gpu\sokol\sfb_destroy_framebuffer(input_fb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_framebuffer.h:5539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5539)

  Source: [sokol_framebuffer.h:538](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L538) · [sokol_framebuffer.h:539](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L539)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_14f001ecf379b527).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfb_make_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L59697)

  create a framebuffer object

  **Call shape [`sfb_make_framebuffer`](../../docs/core_catalog/bindings/image.lm2#L59697):**

  ```lm2
  image\gpu\sokol\sfb_make_framebuffer(input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_framebuffer.h:5526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5526)

  Source: [sokol_framebuffer.h:536](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L536) · [sokol_framebuffer.h:537](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L537)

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

- [`image\gpu\glFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L41024)

  **Call shape [`glFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L41024):**

  ```lm2
  image\gpu\sdl\glFramebufferPixelLocalStorageSizeEXT(input_target input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1998) · [gl.xml:12488](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12488)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0aedcf9b03effc25).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L16792)

  **Call shape [`glFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L16792):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture(input_target input_attachment input_texture input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1783) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3826ee458a136488).

  **Further reading:** [DevDocs: glFramebufferTexture](https://devdocs.io/opengl~4/glframebuffertexture.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture1D`](../../docs/core_catalog/bindings/image.lm2#L14308)

  **Call shape [`glFramebufferTexture1D`](../../docs/core_catalog/bindings/image.lm2#L14308):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture1D(input_target input_attachment input_textarget input_texture input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1571) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ecc6fcfa79913b08).

  **Further reading:** [DevDocs: glFramebufferTexture1D](https://devdocs.io/opengl~4/glframebuffertexture.xhtml#glFramebufferTexture1D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14320)

  **Call shape [`glFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14320):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture1DEXT(input_target input_attachment input_textarget input_texture input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7787) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6cf31bc7a4587823).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture2D`](../../docs/core_catalog/bindings/image.lm2#L14332)

  **Call shape [`glFramebufferTexture2D`](../../docs/core_catalog/bindings/image.lm2#L14332):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture2D(input_target input_attachment input_textarget input_texture input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1572) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e250a6fea8d5bcef).

  **Further reading:** [DevDocs: glFramebufferTexture2D](https://devdocs.io/opengl~4/glframebuffertexture.xhtml#glFramebufferTexture2D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture2DDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L14421)

  **Call shape [`glFramebufferTexture2DDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L14421):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture2DDownsampleIMG(input_target input_attachment input_textarget input_texture input_level input_xscale input_yscale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:2405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2405) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77d276355b9f8b21).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14344)

  **Call shape [`glFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14344):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture2DEXT(input_target input_attachment input_textarget input_texture input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7788) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e57a11504a1729e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L14441)

  **Call shape [`glFramebufferTexture2DMultisampleEXT`](../../docs/core_catalog/bindings/image.lm2#L14441):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture2DMultisampleEXT(input_target input_attachment input_textarget input_texture input_level input_samples)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1651) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cc157224accddf4e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture2DMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L14451)

  **Call shape [`glFramebufferTexture2DMultisampleIMG`](../../docs/core_catalog/bindings/image.lm2#L14451):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture2DMultisampleIMG(input_target input_attachment input_textarget input_texture input_level input_samples)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:2420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2420) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5898e0194d2ff3dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture3D`](../../docs/core_catalog/bindings/image.lm2#L14367)

  **Call shape [`glFramebufferTexture3D`](../../docs/core_catalog/bindings/image.lm2#L14367):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture3D(input_target input_attachment input_textarget input_texture input_level input_zoffset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1573) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_99b61d961615e5b5).

  **Further reading:** [DevDocs: glFramebufferTexture3D](https://devdocs.io/opengl~4/glframebuffertexture.xhtml#glFramebufferTexture3D) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L14380)

  **Call shape [`glFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L14380):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture3DEXT(input_target input_attachment input_textarget input_texture input_level input_zoffset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7789) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_faad4380b694fb31).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTexture3DOES`](../../docs/core_catalog/bindings/image.lm2#L14399)

  **Call shape [`glFramebufferTexture3DOES`](../../docs/core_catalog/bindings/image.lm2#L14399):**

  ```lm2
  image\gpu\sdl\glFramebufferTexture3DOES(input_target input_attachment input_textarget input_texture input_level input_zoffset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L593) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e0b15a83a52a457).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureARB`](../../docs/core_catalog/bindings/image.lm2#L16801)

  **Call shape [`glFramebufferTextureARB`](../../docs/core_catalog/bindings/image.lm2#L16801):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureARB(input_target input_attachment input_texture input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3652) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80ea5709b4ee424f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L16810)

  **Call shape [`glFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L16810):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureEXT(input_target input_attachment input_texture input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10414) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ac122339fda5983).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureFaceARB`](../../docs/core_catalog/bindings/image.lm2#L16844)

  **Call shape [`glFramebufferTextureFaceARB`](../../docs/core_catalog/bindings/image.lm2#L16844):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureFaceARB(input_target input_attachment input_texture input_level input_face)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3654) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb0442e797962152).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L16853)

  **Call shape [`glFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L16853):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureFaceEXT(input_target input_attachment input_texture input_level input_face)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10415) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_317c120d1a27c914).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L16871)

  **Call shape [`glFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L16871):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureLayer(input_target input_attachment input_texture input_level input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1579) · [glFramebufferTextureLayer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTextureLayer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95eaa78787891861).

  **Further reading:** [DevDocs: glFramebufferTextureLayer](https://devdocs.io/opengl~4/glframebuffertexturelayer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureLayerARB`](../../docs/core_catalog/bindings/image.lm2#L16880)

  **Call shape [`glFramebufferTextureLayerARB`](../../docs/core_catalog/bindings/image.lm2#L16880):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureLayerARB(input_target input_attachment input_texture input_level input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3653) · [glFramebufferTextureLayer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTextureLayer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_726750e701884316).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureLayerDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L16911)

  **Call shape [`glFramebufferTextureLayerDownsampleIMG`](../../docs/core_catalog/bindings/image.lm2#L16911):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureLayerDownsampleIMG(input_target input_attachment input_texture input_level input_layer input_xscale input_yscale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:2406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2406) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d6ca449ac9ba50c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L16889)

  **Call shape [`glFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L16889):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureLayerEXT(input_target input_attachment input_texture input_level input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8663) · [glFramebufferTextureLayer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTextureLayer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5cfd2d5337ef2dd7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureMultisampleMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L16953)

  **Call shape [`glFramebufferTextureMultisampleMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L16953):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureMultisampleMultiviewOVR(input_target input_attachment input_texture input_level input_samples input_baseViewIndex input_numViews)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3795) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cb043b6b89af7e5a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L16931)

  **Call shape [`glFramebufferTextureMultiviewOVR`](../../docs/core_catalog/bindings/image.lm2#L16931):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureMultiviewOVR(input_target input_attachment input_texture input_level input_baseViewIndex input_numViews)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12283) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_51d1ae792b7b78dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferTextureOES`](../../docs/core_catalog/bindings/image.lm2#L16826)

  **Call shape [`glFramebufferTextureOES`](../../docs/core_catalog/bindings/image.lm2#L16826):**

  ```lm2
  image\gpu\sdl\glFramebufferTextureOES(input_target input_attachment input_texture input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L396) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d550ba00b464756).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L14605)

  **Call shape [`glGetFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L14605):**

  ```lm2
  image\gpu\sdl\glGetFramebufferAttachmentParameteriv(input_target input_attachment input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1575) · [glGetFramebufferAttachmentParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetFramebufferAttachmentParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e923888abf3539aa).

  **Further reading:** [DevDocs: glGetFramebufferAttachmentParameteriv](https://devdocs.io/opengl~4/glgetframebufferattachmentparameter.xhtml#glGetFramebufferAttachmentParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L14614)

  **Call shape [`glGetFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L14614):**

  ```lm2
  image\gpu\sdl\glGetFramebufferAttachmentParameterivEXT(input_target input_attachment input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7791) · [glGetFramebufferAttachmentParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetFramebufferAttachmentParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f356f767cc5905c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L9429)

  **Call shape [`glGetFramebufferPixelLocalStorageSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L9429):**

  ```lm2
  image\gpu\sdl\glGetFramebufferPixelLocalStorageSizeEXT(input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1999) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7575af0b4711a8d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L33210)

  **Call shape [`glGetNamedFramebufferAttachmentParameteriv`](../../docs/core_catalog/bindings/image.lm2#L33210):**

  ```lm2
  image\gpu\sdl\glGetNamedFramebufferAttachmentParameteriv(input_framebuffer input_attachment input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3056) · [glGetFramebufferAttachmentParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetFramebufferAttachmentParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a5b258eddae45763).

  **Further reading:** [DevDocs: glGetNamedFramebufferAttachmentParameteriv](https://devdocs.io/opengl~4/glgetframebufferattachmentparameter.xhtml#glGetNamedFramebufferAttachmentParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L33218)

  **Call shape [`glGetNamedFramebufferAttachmentParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L33218):**

  ```lm2
  image\gpu\sdl\glGetNamedFramebufferAttachmentParameterivEXT(input_framebuffer input_attachment input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7539) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19d6ca7be758b23b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L34861)

  **Call shape [`glNamedFramebufferTexture`](../../docs/core_catalog/bindings/image.lm2#L34861):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTexture(input_framebuffer input_attachment input_texture input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3042) · [glFramebufferTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTexture.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b838611eb4b6ce3d).

  **Further reading:** [DevDocs: glNamedFramebufferTexture](https://devdocs.io/opengl~4/glframebuffertexture.xhtml#glNamedFramebufferTexture) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33112)

  **Call shape [`glNamedFramebufferTexture1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33112):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTexture1DEXT(input_framebuffer input_attachment input_textarget input_texture input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7535) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_daa7a58492b56c2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33121)

  **Call shape [`glNamedFramebufferTexture2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33121):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTexture2DEXT(input_framebuffer input_attachment input_textarget input_texture input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7536) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6201677da73c7661).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L33141)

  **Call shape [`glNamedFramebufferTexture3DEXT`](../../docs/core_catalog/bindings/image.lm2#L33141):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTexture3DEXT(input_framebuffer input_attachment input_textarget input_texture input_level input_zoffset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7537) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f47f2d1c28e5000).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L34869)

  **Call shape [`glNamedFramebufferTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L34869):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTextureEXT(input_framebuffer input_attachment input_texture input_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7547) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_18ea8661c3c1d2af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L34887)

  **Call shape [`glNamedFramebufferTextureFaceEXT`](../../docs/core_catalog/bindings/image.lm2#L34887):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTextureFaceEXT(input_framebuffer input_attachment input_texture input_level input_face)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7549) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a4309377ce62db64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L34905)

  **Call shape [`glNamedFramebufferTextureLayer`](../../docs/core_catalog/bindings/image.lm2#L34905):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTextureLayer(input_framebuffer input_attachment input_texture input_level input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3043) · [glFramebufferTextureLayer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferTextureLayer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d509ba196b2757f5).

  **Further reading:** [DevDocs: glNamedFramebufferTextureLayer](https://devdocs.io/opengl~4/glframebuffertexturelayer.xhtml#glNamedFramebufferTextureLayer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L34914)

  **Call shape [`glNamedFramebufferTextureLayerEXT`](../../docs/core_catalog/bindings/image.lm2#L34914):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferTextureLayerEXT(input_framebuffer input_attachment input_texture input_level input_layer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7548) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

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

- [`image\gpu\glBlitFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L28687)

  **Call shape [`glBlitFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L28687):**

  ```lm2
  image\gpu\sdl\glBlitFramebuffer(input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1577) · [glBlitFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlitFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6437362a866cf4b5).

  **Further reading:** [DevDocs: glBlitFramebuffer](https://devdocs.io/opengl~4/glblitframebuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlitFramebufferANGLE`](../../docs/core_catalog/bindings/image.lm2#L28734)

  **Call shape [`glBlitFramebufferANGLE`](../../docs/core_catalog/bindings/image.lm2#L28734):**

  ```lm2
  image\gpu\sdl\glBlitFramebufferANGLE(input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L873) · [gl.xml:8207](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8207)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6bddaac11276d021).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlitFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L28707)

  **Call shape [`glBlitFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L28707):**

  ```lm2
  image\gpu\sdl\glBlitFramebufferEXT(input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7684) · [glBlitFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlitFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_52edab2bddc0e578).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L28754)

  **Call shape [`glBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L28754):**

  ```lm2
  image\gpu\sdl\glBlitFramebufferNV(input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:2888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2888) · [glBlitFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlitFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df3f682bb50e900a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlitNamedFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L43539)

  **Call shape [`glBlitNamedFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L43539):**

  ```lm2
  image\gpu\sdl\glBlitNamedFramebuffer(input_readFramebuffer input_drawFramebuffer input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3053) · [glBlitFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlitFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e272eae3adc496f).

  **Further reading:** [DevDocs: glBlitNamedFramebuffer](https://devdocs.io/opengl~4/glblitframebuffer.xhtml#glBlitNamedFramebuffer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearNamedFramebufferfi`](../../docs/core_catalog/bindings/image.lm2#L33774)

  **Call shape [`glClearNamedFramebufferfi`](../../docs/core_catalog/bindings/image.lm2#L33774):**

  ```lm2
  image\gpu\sdl\glClearNamedFramebufferfi(input_framebuffer input_buffer input_drawbuffer input_depth input_stencil)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3052) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9f1a15e0aa44920).

  **Further reading:** [DevDocs: glClearNamedFramebufferfi](https://devdocs.io/opengl~4/glclearbuffer.xhtml#glClearNamedFramebufferfi) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearNamedFramebufferfv`](../../docs/core_catalog/bindings/image.lm2#L34283)

  **Call shape [`glClearNamedFramebufferfv`](../../docs/core_catalog/bindings/image.lm2#L34283):**

  ```lm2
  image\gpu\sdl\glClearNamedFramebufferfv(input_framebuffer input_buffer input_drawbuffer input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3051) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84090ab20f515197).

  **Further reading:** [DevDocs: glClearNamedFramebufferfv](https://devdocs.io/opengl~4/glclearbuffer.xhtml#glClearNamedFramebufferfv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearNamedFramebufferiv`](../../docs/core_catalog/bindings/image.lm2#L34299)

  **Call shape [`glClearNamedFramebufferiv`](../../docs/core_catalog/bindings/image.lm2#L34299):**

  ```lm2
  image\gpu\sdl\glClearNamedFramebufferiv(input_framebuffer input_buffer input_drawbuffer input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3049) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c88cc57da3cb373d).

  **Further reading:** [DevDocs: glClearNamedFramebufferiv](https://devdocs.io/opengl~4/glclearbuffer.xhtml#glClearNamedFramebufferiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearNamedFramebufferuiv`](../../docs/core_catalog/bindings/image.lm2#L34315)

  **Call shape [`glClearNamedFramebufferuiv`](../../docs/core_catalog/bindings/image.lm2#L34315):**

  ```lm2
  image\gpu\sdl\glClearNamedFramebufferuiv(input_framebuffer input_buffer input_drawbuffer input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3050) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2dfd50e1389106be).

  **Further reading:** [DevDocs: glClearNamedFramebufferuiv](https://devdocs.io/opengl~4/glclearbuffer.xhtml#glClearNamedFramebufferuiv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDiscardFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L23534)

  **Call shape [`glDiscardFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L23534):**

  ```lm2
  image\gpu\sdl\glDiscardFramebufferEXT(input_target input_numAttachments input_attachments)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1270) · [gl.xml:11159](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11159)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c51cc7fa06892cb0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInvalidateFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L23521)

  **Call shape [`glInvalidateFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L23521):**

  ```lm2
  image\gpu\sdl\glInvalidateFramebuffer(input_target input_numAttachments input_attachments)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2781) · [glInvalidateFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f4936adecbb1d5b).

  **Further reading:** [DevDocs: glInvalidateFramebuffer](https://devdocs.io/opengl~4/glinvalidateframebuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInvalidateNamedFramebufferData`](../../docs/core_catalog/bindings/image.lm2#L41830)

  **Call shape [`glInvalidateNamedFramebufferData`](../../docs/core_catalog/bindings/image.lm2#L41830):**

  ```lm2
  image\gpu\sdl\glInvalidateNamedFramebufferData(input_framebuffer input_numAttachments input_attachments)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3047) · [glInvalidateFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e8d0c285c80c430).

  **Further reading:** [DevDocs: glInvalidateNamedFramebufferData](https://devdocs.io/opengl~4/glinvalidateframebuffer.xhtml#glInvalidateNamedFramebufferData) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInvalidateNamedFramebufferSubData`](../../docs/core_catalog/bindings/image.lm2#L41852)

  **Call shape [`glInvalidateNamedFramebufferSubData`](../../docs/core_catalog/bindings/image.lm2#L41852):**

  ```lm2
  image\gpu\sdl\glInvalidateNamedFramebufferSubData(input_framebuffer input_numAttachments input_attachments input_x input_y input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3048) · [glInvalidateSubFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateSubFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_691422a392dd75e2).

  **Further reading:** [DevDocs: glInvalidateNamedFramebufferSubData](https://devdocs.io/opengl~4/glinvalidatesubframebuffer.xhtml#glInvalidateNamedFramebufferSubData) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInvalidateSubFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L23556)

  **Call shape [`glInvalidateSubFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L23556):**

  ```lm2
  image\gpu\sdl\glInvalidateSubFramebuffer(input_target input_numAttachments input_attachments input_x input_y input_width input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2782) · [glInvalidateSubFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateSubFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e20bc738e083fe04).

  **Further reading:** [DevDocs: glInvalidateSubFramebuffer](https://devdocs.io/opengl~4/glinvalidatesubframebuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L43570)

  **Call shape [`glMulticastBlitFramebufferNV`](../../docs/core_catalog/bindings/image.lm2#L43570):**

  ```lm2
  image\gpu\sdl\glMulticastBlitFramebufferNV(input_srcGpu input_dstGpu input_srcX0 input_srcY0 input_srcX1 input_srcY1 input_dstX0 input_dstY0 input_dstX1 input_dstY1 input_mask input_filter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10451) · [gl.xml:19180](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19180)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24271bf5f5a444ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClear`](../../docs/core_catalog/bindings/image.lm2#L3774)

  **Call shape [`glClear`](../../docs/core_catalog/bindings/image.lm2#L3774):**

  ```lm2
  image\gpu\sdl\glClear(input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L791) · [glClear.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClear.xml)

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

- [`image\gpu\glCheckFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L5427)

  **Call shape [`glCheckFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L5427):**

  ```lm2
  image\gpu\sdl\glCheckFramebufferStatus(input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1570) · [glCheckFramebufferStatus.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCheckFramebufferStatus.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f26ac26ea7d3a7ec).

  **Further reading:** [DevDocs: glCheckFramebufferStatus](https://devdocs.io/opengl~4/glcheckframebufferstatus.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCheckFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L5433)

  **Call shape [`glCheckFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L5433):**

  ```lm2
  image\gpu\sdl\glCheckFramebufferStatusEXT(input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7786) · [glCheckFramebufferStatus.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCheckFramebufferStatus.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cbb464985aa3cade).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCheckNamedFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L32451)

  **Call shape [`glCheckNamedFramebufferStatus`](../../docs/core_catalog/bindings/image.lm2#L32451):**

  ```lm2
  image\gpu\sdl\glCheckNamedFramebufferStatus(input_framebuffer input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3054) · [glCheckFramebufferStatus.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCheckFramebufferStatus.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ae876df4820a6c5).

  **Further reading:** [DevDocs: glCheckNamedFramebufferStatus](https://devdocs.io/opengl~4/glcheckframebufferstatus.xhtml#glCheckNamedFramebufferStatus) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCheckNamedFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L32457)

  **Call shape [`glCheckNamedFramebufferStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L32457):**

  ```lm2
  image\gpu\sdl\glCheckNamedFramebufferStatusEXT(input_framebuffer input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7534) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_999313e5d669c2ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtGetFramebuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L45881)

  **Call shape [`glExtGetFramebuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L45881):**

  ```lm2
  image\gpu\sdl\glExtGetFramebuffersQCOM(input_framebuffers input_maxFramebuffers input_numFramebuffers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3861) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_34196e9df991ab4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L17060)

  **Call shape [`glGetFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L17060):**

  ```lm2
  image\gpu\sdl\glGetFramebufferParameterfvAMD(input_target input_pname input_numsamples input_pixelindex input_size input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5773) · [gl.xml:13776](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13776)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f40a9557d309d9cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17811)

  **Call shape [`glGetFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17811):**

  ```lm2
  image\gpu\sdl\glGetFramebufferParameteriv(input_target input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2775) · [glGetFramebufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetFramebufferParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fed1e87bcedb93e6).

  **Further reading:** [DevDocs: glGetFramebufferParameteriv](https://devdocs.io/opengl~4/glgetframebufferparameter.xhtml#glGetFramebufferParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L35830)

  **Call shape [`glGetFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L35830):**

  ```lm2
  image\gpu\sdl\glGetFramebufferParameterivEXT(input_framebuffer input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7545) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_82b00225c8e61512).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFramebufferParameterivMESA`](../../docs/core_catalog/bindings/image.lm2#L17818)

  **Call shape [`glGetFramebufferParameterivMESA`](../../docs/core_catalog/bindings/image.lm2#L17818):**

  ```lm2
  image\gpu\sdl\glGetFramebufferParameterivMESA(input_target input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9681) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c6b148841715bfd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L35132)

  **Call shape [`glGetNamedFramebufferParameterfvAMD`](../../docs/core_catalog/bindings/image.lm2#L35132):**

  ```lm2
  image\gpu\sdl\glGetNamedFramebufferParameterfvAMD(input_framebuffer input_pname input_numsamples input_pixelindex input_size input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5774) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_089bec03530768b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L35817)

  **Call shape [`glGetNamedFramebufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L35817):**

  ```lm2
  image\gpu\sdl\glGetNamedFramebufferParameteriv(input_framebuffer input_pname input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3055) · [glGetFramebufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetFramebufferParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_44d4f70dcda31aa6).

  **Further reading:** [DevDocs: glGetNamedFramebufferParameteriv](https://devdocs.io/opengl~4/glgetframebufferparameter.xhtml#glGetNamedFramebufferParameteriv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetNamedFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L35837)

  **Call shape [`glGetNamedFramebufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L35837):**

  ```lm2
  image\gpu\sdl\glGetNamedFramebufferParameterivEXT(input_framebuffer input_pname input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7577) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff3dadc468f6bfa2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L8604)

  **Call shape [`glIsFramebuffer`](../../docs/core_catalog/bindings/image.lm2#L8604):**

  ```lm2
  image\gpu\sdl\glIsFramebuffer(input_framebuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1566) · [glIsFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca938d2ed3402a52).

  **Further reading:** [DevDocs: glIsFramebuffer](https://devdocs.io/opengl~4/glisframebuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L8609)

  **Call shape [`glIsFramebufferEXT`](../../docs/core_catalog/bindings/image.lm2#L8609):**

  ```lm2
  image\gpu\sdl\glIsFramebufferEXT(input_framebuffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7782) · [glIsFramebuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsFramebuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_258598cc8052d152).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glResolveMultisampleFramebufferAPPLE`](../../docs/core_catalog/bindings/image.lm2#L48859)

  **Call shape [`glResolveMultisampleFramebufferAPPLE`](../../docs/core_catalog/bindings/image.lm2#L48859):**

  ```lm2
  image\gpu\sdl\glResolveMultisampleFramebufferAPPLE()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengles2_gl2ext.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L974)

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

- [`image\gpu\glFramebufferDrawBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32421)

  **Call shape [`glFramebufferDrawBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32421):**

  ```lm2
  image\gpu\sdl\glFramebufferDrawBufferEXT(input_framebuffer input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7542) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3182beffdc801336).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L41809)

  **Call shape [`glFramebufferDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L41809):**

  ```lm2
  image\gpu\sdl\glFramebufferDrawBuffersEXT(input_framebuffer input_n input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7543) · [gl.xml:12451](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12451)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e4b61ad25b600104).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferReadBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32427)

  **Call shape [`glFramebufferReadBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L32427):**

  ```lm2
  image\gpu\sdl\glFramebufferReadBufferEXT(input_framebuffer input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7544) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_06c2389d94413078).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L32410)

  **Call shape [`glNamedFramebufferDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L32410):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferDrawBuffer(input_framebuffer input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3044) · [glDrawBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce4de7392485b800).

  **Further reading:** [DevDocs: glNamedFramebufferDrawBuffer](https://devdocs.io/opengl~4/gldrawbuffer.xhtml#glNamedFramebufferDrawBuffer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L41817)

  **Call shape [`glNamedFramebufferDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L41817):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferDrawBuffers(input_framebuffer input_n input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3045) · [glDrawBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_279f374a86da918c).

  **Further reading:** [DevDocs: glNamedFramebufferDrawBuffers](https://devdocs.io/opengl~4/gldrawbuffers.xhtml#glNamedFramebufferDrawBuffers) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L32439)

  **Call shape [`glNamedFramebufferReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L32439):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferReadBuffer(input_framebuffer input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3046) · [glReadBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_37910ce850dae511).

  **Further reading:** [DevDocs: glNamedFramebufferReadBuffer](https://devdocs.io/opengl~4/glreadbuffer.xhtml#glNamedFramebufferReadBuffer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L5035)

  **Call shape [`glDrawBuffer`](../../docs/core_catalog/bindings/image.lm2#L5035):**

  ```lm2
  image\gpu\sdl\glDrawBuffer(input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L831) · [glDrawBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_13de91a395fb1122).

  **Further reading:** [DevDocs: glDrawBuffer](https://devdocs.io/opengl~4/gldrawbuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L31031)

  **Call shape [`glDrawBuffers`](../../docs/core_catalog/bindings/image.lm2#L31031):**

  ```lm2
  image\gpu\sdl\glDrawBuffers(input_n input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1041) · [glDrawBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e775df1950ba7079).

  **Further reading:** [DevDocs: glDrawBuffers](https://devdocs.io/opengl~4/gldrawbuffers.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L31038)

  **Call shape [`glDrawBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L31038):**

  ```lm2
  image\gpu\sdl\glDrawBuffersARB(input_n input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3421) · [glDrawBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ed70a8b26752d18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawBuffersATI`](../../docs/core_catalog/bindings/image.lm2#L31045)

  **Call shape [`glDrawBuffersATI`](../../docs/core_catalog/bindings/image.lm2#L31045):**

  ```lm2
  image\gpu\sdl\glDrawBuffersATI(input_n input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6342) · [glDrawBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a8f6ef4de71c498e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L31057)

  **Call shape [`glDrawBuffersEXT`](../../docs/core_catalog/bindings/image.lm2#L31057):**

  ```lm2
  image\gpu\sdl\glDrawBuffersEXT(input_n input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1349) · [glDrawBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawBuffers.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a64f9d0272b82bea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawBuffersIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L30094)

  **Call shape [`glDrawBuffersIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L30094):**

  ```lm2
  image\gpu\sdl\glDrawBuffersIndexedEXT(input_n input_location input_indices)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1671) · [gl.xml:11290](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11290)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b241c3ed9dca7b96).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawBuffersNV`](../../docs/core_catalog/bindings/image.lm2#L31063)

  **Call shape [`glDrawBuffersNV`](../../docs/core_catalog/bindings/image.lm2#L31063):**

  ```lm2
  image\gpu\sdl\glDrawBuffersNV(input_n input_bufs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:2794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L2794) · [gl.xml:11296](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11296)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_236d6b96d54ae3e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L5055)

  **Call shape [`glReadBuffer`](../../docs/core_catalog/bindings/image.lm2#L5055):**

  ```lm2
  image\gpu\sdl\glReadBuffer(input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl.h:833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L833) · [glReadBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glReadBuffer.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b44cbc102276776d).

  **Further reading:** [DevDocs: glReadBuffer](https://devdocs.io/opengl~4/glreadbuffer.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReadBufferIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L19703)

  **Call shape [`glReadBufferIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L19703):**

  ```lm2
  image\gpu\sdl\glReadBufferIndexedEXT(input_src input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1670) · [gl.xml:22346](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22346)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b184d8aaa308abe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReadBufferNV`](../../docs/core_catalog/bindings/image.lm2#L5071)

  **Call shape [`glReadBufferNV`](../../docs/core_catalog/bindings/image.lm2#L5071):**

  ```lm2
  image\gpu\sdl\glReadBufferNV(input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3539) · [gl.xml:22351](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22351)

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

- [`image\gpu\glFramebufferFoveationConfigQCOM`](../../docs/core_catalog/bindings/image.lm2#L44175)

  **Call shape [`glFramebufferFoveationConfigQCOM`](../../docs/core_catalog/bindings/image.lm2#L44175):**

  ```lm2
  image\gpu\sdl\glFramebufferFoveationConfigQCOM(input_framebuffer input_numLayers input_focalPointsPerLayer input_requestedFeatures input_providedFeatures)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3898) · [gl.xml:12463](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12463)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a5e128e5793bcab5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L43995)

  **Call shape [`glFramebufferFoveationParametersQCOM`](../../docs/core_catalog/bindings/image.lm2#L43995):**

  ```lm2
  image\gpu\sdl\glFramebufferFoveationParametersQCOM(input_framebuffer input_layer input_focalPoint input_focalX input_focalY input_gainX input_gainY input_foveaArea)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:3899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3899) · [gl.xml:12471](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12471)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2094848dcec659fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L15230)

  **Call shape [`glFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L15230):**

  ```lm2
  image\gpu\sdl\glFramebufferParameteri(input_target input_pname input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2774) · [glFramebufferParameteri.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferParameteri.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90680d3989b4a9b6).

  **Further reading:** [DevDocs: glFramebufferParameteri](https://devdocs.io/opengl~4/glframebufferparameteri.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferParameteriMESA`](../../docs/core_catalog/bindings/image.lm2#L15237)

  **Call shape [`glFramebufferParameteriMESA`](../../docs/core_catalog/bindings/image.lm2#L15237):**

  ```lm2
  image\gpu\sdl\glFramebufferParameteriMESA(input_target input_pname input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9680) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e0872f26015be91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L24841)

  **Call shape [`glFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L24841):**

  ```lm2
  image\gpu\sdl\glFramebufferSampleLocationsfvARB(input_target input_start input_count input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4300) · [gl.xml:12522](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12522)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e600877fee6cf0f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L24849)

  **Call shape [`glFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L24849):**

  ```lm2
  image\gpu\sdl\glFramebufferSampleLocationsfvNV(input_target input_start input_count input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11331) · [gl.xml:12529](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12529)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_96525ac64ebe77df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L25592)

  **Call shape [`glFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L25592):**

  ```lm2
  image\gpu\sdl\glFramebufferSamplePositionsfvAMD(input_target input_numsamples input_pixelindex input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5771) · [gl.xml:12536](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12536)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_66e67eec9cc59abf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L44139)

  **Call shape [`glMulticastFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L44139):**

  ```lm2
  image\gpu\sdl\glMulticastFramebufferSampleLocationsfvNV(input_gpu input_framebuffer input_start input_count input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10452) · [gl.xml:19233](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19233)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41fa525dde5377cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L33436)

  **Call shape [`glNamedFramebufferParameteri`](../../docs/core_catalog/bindings/image.lm2#L33436):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferParameteri(input_framebuffer input_pname input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3041) · [glFramebufferParameteri.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFramebufferParameteri.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_06754e2b7740f89b).

  **Further reading:** [DevDocs: glNamedFramebufferParameteri](https://devdocs.io/opengl~4/glframebufferparameteri.xhtml#glNamedFramebufferParameteri) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L33443)

  **Call shape [`glNamedFramebufferParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L33443):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferParameteriEXT(input_framebuffer input_pname input_param)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7576) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f1367e4e21117c88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L43854)

  **Call shape [`glNamedFramebufferSampleLocationsfvARB`](../../docs/core_catalog/bindings/image.lm2#L43854):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferSampleLocationsfvARB(input_framebuffer input_start input_count input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:4301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4301) · [gl.xml:19433](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19433)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e6c4874ab1cc9e49).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L43862)

  **Call shape [`glNamedFramebufferSampleLocationsfvNV`](../../docs/core_catalog/bindings/image.lm2#L43862):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferSampleLocationsfvNV(input_framebuffer input_start input_count input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11332) · [gl.xml:19440](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19440)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e53390c638d86075).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNamedFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L44252)

  **Call shape [`glNamedFramebufferSamplePositionsfvAMD`](../../docs/core_catalog/bindings/image.lm2#L44252):**

  ```lm2
  image\gpu\sdl\glNamedFramebufferSamplePositionsfvAMD(input_framebuffer input_numsamples input_pixelindex input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:5772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5772) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f757266491fe0bc5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-framebuffers-managed"></a>
### Framebuffer setup and resizing

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `fb`, `desc` | Framebuffer and its attachment/state description. |

- [`image\gpu\sfb_resize`](../../docs/core_catalog/bindings/image.lm2#L58478)

  resize internal images (no-op if resize isn't needed), return true when images had to be re-created

  **Call shape [`sfb_resize`](../../docs/core_catalog/bindings/image.lm2#L58478):**

  ```lm2
  image\gpu\sokol\sfb_resize(input_fb input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_framebuffer.h:5612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5612)

  Source: [sokol_framebuffer.h:540](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L540) · [sokol_framebuffer.h:541](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L541)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_52e8da7ad0fd667e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfb_setup`](../../docs/core_catalog/bindings/image.lm2#L59686)

  setup sokol-framebuffer

  **Call shape [`sfb_setup`](../../docs/core_catalog/bindings/image.lm2#L59686):**

  ```lm2
  image\gpu\sokol\sfb_setup(input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_framebuffer.h:5506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5506)

  Source: [sokol_framebuffer.h:531](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L531) · [sokol_framebuffer.h:532](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L532)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_11c4cd32053f073a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfb_shutdown`](../../docs/core_catalog/bindings/image.lm2#L59420)

  shutdown sokol-framebuffer

  **Call shape [`sfb_shutdown`](../../docs/core_catalog/bindings/image.lm2#L59420):**

  ```lm2
  image\gpu\sokol\sfb_shutdown()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_framebuffer.h:5517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5517)

  Source: [sokol_framebuffer.h:533](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L533) · [sokol_framebuffer.h:534](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L534)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_277e5712b3f60aaa).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sfb_update`](../../docs/core_catalog/bindings/image.lm2#L58490)

  update framebuffer and/or color palette content (must be called outside any sokol-gfx pass)

  **Call shape [`sfb_update`](../../docs/core_catalog/bindings/image.lm2#L58490):**

  ```lm2
  image\gpu\sokol\sfb_update(input_fb input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_framebuffer.h:5648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=en#line-5648)

  Source: [sokol_framebuffer.h:542](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L542) · [sokol_framebuffer.h:543](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L543)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_54a5499b232860c8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
