# Drawing and dispatch — 1

Drawing and dispatch — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image.gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54035) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2584) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-drawing"></a>
## Drawing and dispatch

A draw command uses prepared vertices, programs, resources and state. Indexed forms read vertex order from a separate buffer; indirect forms read command parameters from memory. Dispatch launches compute workgroups.

This ordinary LMX method computes group count when groupSize > 0. For 1000 items and groups of 64, it gives 16 groups; the shader processes only indices below count.

```lmx
DispatchSize:
    size_t:
        count := 1000, groupSize := 64
    return: size_t
    groups:
        full :size_t (count / groupSize)
        if: count % groupSize != 0
            return: full + 1
        return: full
```

<a id="family-drawing-pipeline"></a>
### Pipeline preparation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device`, `renderer`, `window` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `pip`, `graphics_pipeline`, `compute_pipeline` | Graphics or compute pipeline. |
| `createinfo`, `state` | Pipeline creation description and state. |
| `cb`, `render_pass`, `compute_pass` | Context/command buffer or pass in which the pipeline becomes current. |
| `surface`, `blendMode`, `srcColorFactor`, `dstColorFactor`, `colorOperation`, `srcAlphaFactor`, `dstAlphaFactor`, `alphaOperation` | Surface/blend mode, source/destination factors and separate color/alpha operations. |

- [`image.gpu\BindGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L43667)

  Binds a compute pipeline on a command buffer for use in compute dispatch.

  **Call shape [`SDL_BindGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L43667):**

  ```lm2
  image.gpu\sdl\BindGPUComputePipeline(input_compute_pass input_compute_pipeline)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2550)

  Source: [SDL_gpu.h:3710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3710) · [LMX adapter: image.lm2:43660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43660) · [SDL_gpu.h:3718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3718) · [LMX adapter: image.lm2:43660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43660)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a329bca2e240315c).

  <a id="reading-method-capi_a329bca2e240315c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\BindGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L44387)

  Binds a graphics pipeline on a render pass to be used in rendering.

  **Call shape [`SDL_BindGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L44387):**

  ```lm2
  image.gpu\sdl\BindGPUGraphicsPipeline(input_render_pass input_graphics_pipeline)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A graphics pipeline must be bound before making any draw calls.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:1915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1915)

  Source: [SDL_gpu.h:3290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3290) · [LMX adapter: image.lm2:44380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44380) · [SDL_gpu.h:3300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3300) · [LMX adapter: image.lm2:44380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44380)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dafcf23fd0edd8a5).

  <a id="reading-method-capi_dafcf23fd0edd8a5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\ComposeCustomBlendMode`](../../docs/core_catalog/bindings/image.lm2#L43097)

  Compose a custom blend mode for renderers.

  **Result:** an SDL_BlendMode that represents the chosen factors and
  operations.

  **Call shape [`SDL_ComposeCustomBlendMode`](../../docs/core_catalog/bindings/image.lm2#L43097):**

  ```lm2
  image.gpu\sdl\ComposeCustomBlendMode(input_srcColorFactor input_dstColorFactor input_colorOperation input_srcAlphaFactor input_dstAlphaFactor input_alphaOperation)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The functions SDL_SetRenderDrawBlendMode and SDL_SetTextureBlendMode accept
  the SDL_BlendMode returned by this function if the renderer supports it.

  A blend mode controls how the pixels from a drawing operation (source) get
  combined with the pixels from the render target (destination). First, the
  components of the source and destination pixels get multiplied with their
  blend factors. Then, the blend operation takes the two products and
  calculates the result that will get stored in the render target.

  Expressed in pseudocode, it would look like this:

  ```c
  dstRGB = colorOperation(srcRGB * srcColorFactor, dstRGB * dstColorFactor);
  dstA = alphaOperation(srcA * srcAlphaFactor, dstA * dstAlphaFactor);
  ```

  Where the functions `colorOperation(src, dst)` and `alphaOperation(src,
  dst)` can return one of the following:

  - `src + dst`
  - `src - dst`
  - `dst - src`
  - `min(src, dst)`
  - `max(src, dst)`

  The red, green, and blue components are always multiplied with the first,
  second, and third components of the SDL_BlendFactor, respectively. The
  fourth component is not used.

  The alpha component is always multiplied with the fourth component of the
  SDL_BlendFactor. The other components are not used in the alpha
  calculation.

  Support for these blend modes varies for each renderer. To check if a
  specific SDL_BlendMode is supported, create a renderer and pass it to
  either SDL_SetRenderDrawBlendMode or SDL_SetTextureBlendMode. They will
  return with an error if the blend mode is not supported.

  This list describes the support of custom blend modes for each renderer.
  All renderers support the four blend modes listed in the SDL_BlendMode
  enumeration.

  - **direct3d**: Supports all operations with all factors. However, some
  factors produce unexpected results with `SDL_BLENDOPERATION_MINIMUM` and
  `SDL_BLENDOPERATION_MAXIMUM`.
  - **direct3d11**: Same as Direct3D 9.
  - **opengl**: Supports the `SDL_BLENDOPERATION_ADD` operation with all
  factors. OpenGL versions 1.1, 1.2, and 1.3 do not work correctly here.
  - **opengles2**: Supports the `SDL_BLENDOPERATION_ADD`,
  `SDL_BLENDOPERATION_SUBTRACT`, `SDL_BLENDOPERATION_REV_SUBTRACT`
  operations with all factors.
  - **psp**: No custom blend mode support.
  - **software**: No custom blend mode support.

  Some renderers do not provide an alpha component for the default render
  target. The `SDL_BLENDFACTOR_DST_ALPHA` and
  `SDL_BLENDFACTOR_ONE_MINUS_DST_ALPHA` factors do not have an effect in this
  case.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetRenderDrawBlendMode
  sa: SDL_GetRenderDrawBlendMode
  sa: SDL_SetTextureBlendMode
  sa: SDL_GetTextureBlendMode

  </details>

  **C implementation:** [SDL_render.c:5819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-5819)

  Source: [SDL_blendmode.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_blendmode.h&lang=en#line-102) · [LMX adapter: image.lm2:43077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43077) · [SDL_blendmode.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_blendmode.h&lang=en#line-189) · [LMX adapter: image.lm2:43077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43077)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_31d7a6304a957cc9).

  <a id="reading-method-capi_31d7a6304a957cc9"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`image.gpu\CreateGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L44130)

  Creates a pipeline object to be used in a compute workflow.

  **Result:** a compute pipeline object on success, or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L44130):**

  ```lm2
  image.gpu\sdl\CreateGPUComputePipeline(input_device input_createinfo)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Shader resource bindings must be authored to follow a particular order
  depending on the shader format.

  For SPIR-V shaders, use the following resource sets:

  - 0: Sampled textures, followed by read-only storage textures, followed by
  read-only storage buffers
  - 1: Read-write storage textures, followed by read-write storage buffers
  - 2: Uniform buffers

  For DXBC and DXIL shaders, use the following register order:

  - (t[n], space0): Sampled textures, followed by read-only storage textures,
  followed by read-only storage buffers
  - (u[n], space1): Read-write storage textures, followed by read-write
  storage buffers
  - (b[n], space2): Uniform buffers

  For MSL/metallib, use the following order:

  - [[buffer]]: Uniform buffers, followed by read-only storage buffers,
  followed by read-write storage buffers
  - [[texture]]: Sampled textures, followed by read-only storage textures,
  followed by read-write storage textures

  There are optional properties that can be provided through `props`. These
  are the supported properties:

  - `SDL_PROP_GPU_COMPUTEPIPELINE_CREATE_NAME_STRING`: a name that can be
  displayed in debugging tools.

  State Creation

  since: This function is available since SDL 3.2.0.

  sa: SDL_BindGPUComputePipeline
  sa: SDL_ReleaseGPUComputePipeline

  </details>

  **C implementation:** [SDL_gpu.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-967)

  Source: [SDL_gpu.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-965) · [SDL_gpu.h:2600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2600) · [LMX adapter: image.lm2:44120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44120)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98931cfc2fb697bc).

  <a id="reading-method-capi_98931cfc2fb697bc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\CreateGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L44145)

  Creates a pipeline object to be used in a graphics workflow.

  **Result:** a graphics pipeline object on success, or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L44145):**

  ```lm2
  image.gpu\sdl\CreateGPUGraphicsPipeline(input_device input_createinfo)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  There are optional properties that can be provided through `props`. These
  are the supported properties:

  - `SDL_PROP_GPU_GRAPHICSPIPELINE_CREATE_NAME_STRING`: a name that can be
  displayed in debugging tools.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateGPUShader
  sa: SDL_BindGPUGraphicsPipeline
  sa: SDL_ReleaseGPUGraphicsPipeline

  </details>

  **C implementation:** [SDL_gpu.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1030)

  Source: [SDL_gpu.h:2651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2651) · [LMX adapter: image.lm2:44135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44135) · [SDL_gpu.h:2672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-2672) · [LMX adapter: image.lm2:44135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44135)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_01e880068bbc22fc).

  <a id="reading-method-capi_01e880068bbc22fc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\CreateGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L45172)

  Create custom GPU render state.

  **Result:** a custom GPU render state or NULL on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_CreateGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L45172):**

  ```lm2
  image.gpu\sdl\CreateGPURenderState(input_renderer input_createinfo)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should be called on the thread that created the
  renderer.

  since: This function is available since SDL 3.4.0.

  sa: SDL_SetGPURenderStateFragmentUniforms
  sa: SDL_SetGPURenderState
  sa: SDL_DestroyGPURenderState

  </details>

  **C implementation:** [SDL_render.c:6088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-6088)

  Source: [SDL_render.h:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2957) · [LMX adapter: image.lm2:45163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45163) · [SDL_render.h:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2974) · [LMX adapter: image.lm2:45163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45163)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_797faf7c0e7fcfe3).

  <a id="reading-method-capi_797faf7c0e7fcfe3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\CreateGPURenderer`](../../docs/core_catalog/bindings/image.lm2#L44040)

  Create a 2D GPU rendering context.

  **Result:** a valid rendering context or NULL if there was an error; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateGPURenderer`](../../docs/core_catalog/bindings/image.lm2#L44040):**

  ```lm2
  image.gpu\sdl\CreateGPURenderer(input_device input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The GPU device to use is passed in as a parameter. If this is NULL, then a
  device will be created normally and can be retrieved using
  SDL_GetGPURendererDevice().

  The window to use is passed in as a parameter. If this is NULL, then this
  will become an offscreen renderer. In that case, you should call
  SDL_SetRenderTarget() to setup rendering to a texture, and then call
  SDL_RenderPresent() normally to complete drawing a frame.

  threadsafety: If this function is called with a valid GPU device, it should
  be called on the thread that created the device. If this
  function is called with a valid window, it should be called
  on the thread that created the window.

  since: This function is available since SDL 3.4.0.

  sa: SDL_CreateRendererWithProperties
  sa: SDL_GetGPURendererDevice
  sa: SDL_CreateGPUShader
  sa: SDL_CreateGPURenderState
  sa: SDL_SetGPURenderState

  </details>

  **C implementation:** [SDL_render.c:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-1292)

  Source: [SDL_render.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-355) · [LMX adapter: image.lm2:44031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44031) · [SDL_render.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-387) · [LMX adapter: image.lm2:44031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44031)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7c22752d63b18f3e).

  <a id="reading-method-capi_7c22752d63b18f3e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\CreateSoftwareRenderer`](../../docs/core_catalog/bindings/image.lm2#L46672)

  Create a 2D software rendering context for a surface.

  **Result:** a valid rendering context or NULL if there was an error; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateSoftwareRenderer`](../../docs/core_catalog/bindings/image.lm2#L46672):**

  ```lm2
  image.gpu\sdl\CreateSoftwareRenderer(input_surface)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Two other APIs which can be used to create SDL_Renderer:
  SDL_CreateRenderer() and SDL_CreateWindowAndRenderer(). These can _also_
  create a software renderer, but they are intended to be used with an
  SDL_Window as the final destination and not an SDL_Surface.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_DestroyRenderer

  </details>

  **C implementation:** [SDL_render.c:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-1318)

  Source: [SDL_render.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-402) · [LMX adapter: image.lm2:46665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46665) · [SDL_render.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-421) · [LMX adapter: image.lm2:46665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46665)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_116d5ff31221aec2).

  <a id="reading-method-capi_116d5ff31221aec2"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\DestroyGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L46535)

  Destroy custom GPU render state.

  **Call shape [`SDL_DestroyGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L46535):**

  ```lm2
  image.gpu\sdl\DestroyGPURenderState(input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should be called on the thread that created the
  renderer.

  since: This function is available since SDL 3.4.0.

  sa: SDL_CreateGPURenderState

  </details>

  **C implementation:** [SDL_render.c:6201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-6201)

  Source: [SDL_render.h:3014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-3014) · [LMX adapter: image.lm2:46530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46530) · [SDL_render.h:3026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-3026) · [LMX adapter: image.lm2:46530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46530)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_419aa822bc3c27a4).

  <a id="reading-method-capi_419aa822bc3c27a4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\GetRenderDrawBlendMode`](../../docs/core_catalog/bindings/image.lm2#L44731)

  Get the blend mode used for drawing operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetRenderDrawBlendMode`](../../docs/core_catalog/bindings/image.lm2#L44731):**

  ```lm2
  image.gpu\sdl\GetRenderDrawBlendMode(input_renderer input_blendMode)
  ```

  <a id="worked-capi_cbcc1d6bf4bf0137"></a>
  **LMX example · `SDL_GetRenderDrawBlendMode`**

  Record the answer from `GetRenderDrawBlendMode` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sdl\GetRenderDrawBlendMode(renderer blendMode)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetRenderDrawBlendMode

  </details>

  **C implementation:** [SDL_render.c:3509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3509)

  Source: [SDL_render.h:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2080) · [LMX adapter: image.lm2:44722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44722) · [SDL_render.h:2094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2094) · [LMX adapter: image.lm2:44722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44722)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cbcc1d6bf4bf0137).

  <a id="reading-method-capi_cbcc1d6bf4bf0137"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\ReleaseGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L43869)

  Frees the given compute pipeline as soon as it is safe to do so.

  **Call shape [`SDL_ReleaseGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L43869):**

  ```lm2
  image.gpu\sdl\ReleaseGPUComputePipeline(input_device input_compute_pipeline)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You must not reference the compute pipeline after calling this function.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1612)

  Source: [SDL_gpu.h:3109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3109) · [LMX adapter: image.lm2:43862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43862) · [SDL_gpu.h:3119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3119) · [LMX adapter: image.lm2:43862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43862)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d70a645179df108b).

  <a id="reading-method-capi_d70a645179df108b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\ReleaseGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L43906)

  Frees the given graphics pipeline as soon as it is safe to do so.

  **Call shape [`SDL_ReleaseGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L43906):**

  ```lm2
  image.gpu\sdl\ReleaseGPUGraphicsPipeline(input_device input_graphics_pipeline)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You must not reference the graphics pipeline after calling this function.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:1627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1627)

  Source: [SDL_gpu.h:3137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3137) · [LMX adapter: image.lm2:43899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43899) · [SDL_gpu.h:3147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3147) · [LMX adapter: image.lm2:43899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43899)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f9453807d0e53675).

  <a id="reading-method-capi_f9453807d0e53675"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\SetGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L44774)

  Set custom GPU render state.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L44774):**

  ```lm2
  image.gpu\sdl\SetGPURenderState(input_renderer input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function sets custom GPU render state for subsequent draw calls. This
  allows using custom shaders with the GPU renderer.

  threadsafety: This function should be called on the thread that created the
  renderer.

  since: This function is available since SDL 3.4.0.

  </details>

  **C implementation:** [SDL_render.c:6193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-6193)

  Source: [SDL_render.h:2996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2996) · [LMX adapter: image.lm2:44765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44765) · [SDL_render.h:3012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-3012) · [LMX adapter: image.lm2:44765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44765)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_730d24bee84cf094).

  <a id="reading-method-capi_730d24bee84cf094"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\SetRenderDrawBlendMode`](../../docs/core_catalog/bindings/image.lm2#L44457)

  Set the blend mode used for drawing operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetRenderDrawBlendMode`](../../docs/core_catalog/bindings/image.lm2#L44457):**

  ```lm2
  image.gpu\sdl\SetRenderDrawBlendMode(input_renderer input_blendMode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This blend mode is used for any drawing that doesn't involve textures.

  If the blend mode is not supported, the closest supported mode is chosen.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetRenderDrawBlendMode
  sa: SDL_SetTextureBlendMode

  </details>

  **C implementation:** [SDL_render.c:3493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3493)

  Source: [SDL_render.h:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2059) · [LMX adapter: image.lm2:44448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44448) · [SDL_render.h:2078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2078) · [LMX adapter: image.lm2:44448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44448)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cd481606f1aacdda).

  <a id="reading-method-capi_cd481606f1aacdda"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\scb_apply_pipeline`](../../docs/core_catalog/bindings/image.lm2#L55280)

  record apply pipeline command

  **Call shape [`scb_apply_pipeline`](../../docs/core_catalog/bindings/image.lm2#L55280):**

  ```lm2
  image.gpu\sokol\scb_apply_pipeline(input_cb input_pip)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1363) · [LMX adapter: image.lm2:55273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55273)

  Source: [sokol_cmdbuf.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-425) · [LMX adapter: image.lm2:55273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55273) · [sokol_cmdbuf.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-426) · [LMX adapter: image.lm2:55273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55273)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ea490dac4c73e808).

  <a id="reading-method-capi_ea490dac4c73e808"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-drawing-compute"></a>
### Compute and copying

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `command_buffer`, `cb`, `compute_pass`, `copy_pass` | Command buffer or active compute/copy pass. |
| `num_groups_x`, `num_groups_y`, `num_groups_z`, `groupcount_x`, `groupcount_y`, `groupcount_z` | Workgroup count along each axis. |
| `group_size_x`, `group_size_y`, `group_size_z` | Invocations per workgroup along each axis. |
| `storage_buffer_bindings`, `storage_texture_bindings`, `num_storage_buffer_bindings`, `num_storage_texture_bindings` | Storage buffers/textures available to computation and binding count for each kind. |
| `buf`, `buffer`, `indirect`, `offset` | Indirect-command buffer and byte offset. Indirect dispatch reads launch dimensions from this buffer. |

- [`image.gpu\BeginGPUComputePass`](../../docs/core_catalog/bindings/image.lm2#L43579)

  Begins a compute pass on a command buffer.

  **Result:** a compute pass handle.

  **Call shape [`SDL_BeginGPUComputePass`](../../docs/core_catalog/bindings/image.lm2#L43579):**

  ```lm2
  image.gpu\sdl\BeginGPUComputePass(input_command_buffer input_storage_texture_bindings input_num_storage_texture_bindings input_storage_buffer_bindings input_num_storage_buffer_bindings)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A compute pass is defined by a set of texture subresources and buffers that
  may be written to by compute pipelines. These textures and buffers must
  have been created with the COMPUTE_STORAGE_WRITE bit or the
  COMPUTE_STORAGE_SIMULTANEOUS_READ_WRITE bit. If you do not create a texture
  with COMPUTE_STORAGE_SIMULTANEOUS_READ_WRITE, you must not read from the
  texture in the compute pass. All operations related to compute pipelines
  must take place inside of a compute pass. You must not begin another
  compute pass, or a render pass or copy pass before ending the compute pass.

  A VERY IMPORTANT NOTE - Reads and writes in compute passes are NOT
  implicitly synchronized. This means you may cause data races by both
  reading and writing a resource region in a compute pass, or by writing
  multiple times to a resource region. If your compute work depends on
  reading the completed output from a previous dispatch, you MUST end the
  current compute pass and begin a new one before you can safely access the
  data. Otherwise you will receive unexpected results. Reading and writing a
  texture in the same compute pass is only supported by specific texture
  formats. Make sure you check the format support!

  Compute Pass

  since: This function is available since SDL 3.2.0.

  sa: SDL_EndGPUComputePass

  </details>

  **C implementation:** [SDL_gpu.c:2471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2471)

  Source: [SDL_gpu.c:2469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2469) · [SDL_gpu.h:3666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3666) · [LMX adapter: image.lm2:43562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43562)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1859d46de2527696).

  <a id="reading-method-capi_1859d46de2527696"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\BeginGPUCopyPass`](../../docs/core_catalog/bindings/image.lm2#L46396)

  Begins a copy pass on a command buffer.

  **Result:** a copy pass handle.

  **Call shape [`SDL_BeginGPUCopyPass`](../../docs/core_catalog/bindings/image.lm2#L46396):**

  ```lm2
  image.gpu\sdl\BeginGPUCopyPass(input_command_buffer)
  ```

  <a id="worked-capi_d90731f649409bd1"></a>
  **LMX example · `SDL_BeginGPUCopyPass`**

  Save the address returned by `BeginGPUCopyPass` and check it before accessing the data.

  ```lm2
  address :@image.gpu\sdl\SDL_GPUCopyPass image.gpu\sdl\BeginGPUCopyPass(command_buffer)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  All operations related to copying to or from buffers or textures take place
  inside a copy pass. You must not begin another copy pass, or a render pass
  or compute pass before ending the copy pass.

  Copy Pass

  since: This function is available since SDL 3.2.0.

  sa: SDL_EndGPUCopyPass

  </details>

  **C implementation:** [SDL_gpu.c:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2800)

  Source: [SDL_gpu.c:2798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2798) · [SDL_gpu.h:3899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3899) · [LMX adapter: image.lm2:46389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46389)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d90731f649409bd1).

  <a id="reading-method-capi_d90731f649409bd1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\DispatchGPUCompute`](../../docs/core_catalog/bindings/image.lm2#L43593)

  Dispatches compute work.

  **Call shape [`SDL_DispatchGPUCompute`](../../docs/core_catalog/bindings/image.lm2#L43593):**

  ```lm2
  image.gpu\sdl\DispatchGPUCompute(input_compute_pass input_groupcount_x input_groupcount_y input_groupcount_z)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You must not call this function before binding a compute pipeline.

  A VERY IMPORTANT NOTE If you dispatch multiple times in a compute pass, and
  the dispatches write to the same resource region as each other, there is no
  guarantee of which order the writes will occur. If the write order matters,
  you MUST end the compute pass and begin another one.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2687)

  Source: [SDL_gpu.h:3801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3801) · [LMX adapter: image.lm2:43584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43584) · [SDL_gpu.h:3821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3821) · [LMX adapter: image.lm2:43584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43584)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2477de2acc97b65f).

  <a id="reading-method-capi_2477de2acc97b65f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\DispatchGPUComputeIndirect`](../../docs/core_catalog/bindings/image.lm2#L43655)

  Dispatches compute work with parameters set from a buffer.

  **Call shape [`SDL_DispatchGPUComputeIndirect`](../../docs/core_catalog/bindings/image.lm2#L43655):**

  ```lm2
  image.gpu\sdl\DispatchGPUComputeIndirect(input_compute_pass input_buffer input_offset)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The buffer layout should match the layout of
  SDL_GPUIndirectDispatchCommand. You must not call this function before
  binding a compute pipeline.

  A VERY IMPORTANT NOTE If you dispatch multiple times in a compute pass, and
  the dispatches write to the same resource region as each other, there is no
  guarantee of which order the writes will occur. If the write order matters,
  you MUST end the compute pass and begin another one.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2711)

  Source: [SDL_gpu.h:3827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3827) · [LMX adapter: image.lm2:43646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43646) · [SDL_gpu.h:3845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3845) · [LMX adapter: image.lm2:43646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43646)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e3b793b21005251).

  <a id="reading-method-capi_7e3b793b21005251"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\EndGPUComputePass`](../../docs/core_catalog/bindings/image.lm2#L46428)

  Ends the current compute pass.

  **Call shape [`SDL_EndGPUComputePass`](../../docs/core_catalog/bindings/image.lm2#L46428):**

  ```lm2
  image.gpu\sdl\EndGPUComputePass(input_compute_pass)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  All bound compute state on the command buffer is unset. The compute pass
  handle is now invalid.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:2733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-2733)

  Source: [SDL_gpu.h:3850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3850) · [LMX adapter: image.lm2:46423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46423) · [SDL_gpu.h:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3860) · [LMX adapter: image.lm2:46423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46423)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_05e243aac2bb2de4).

  <a id="reading-method-capi_05e243aac2bb2de4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\EndGPUCopyPass`](../../docs/core_catalog/bindings/image.lm2#L46438)

  Ends the current copy pass.

  **Call shape [`SDL_EndGPUCopyPass`](../../docs/core_catalog/bindings/image.lm2#L46438):**

  ```lm2
  image.gpu\sdl\EndGPUCopyPass(input_copy_pass)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gpu.c:3066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3066)

  Source: [SDL_gpu.h:4046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4046) · [LMX adapter: image.lm2:46433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46433) · [SDL_gpu.h:4053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4053) · [LMX adapter: image.lm2:46433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46433)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0566003ee097a55b).

  <a id="reading-method-capi_0566003ee097a55b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDispatchCompute`](../../docs/core_catalog/bindings/image.lm2#L9300)

  **Call shape [`glDispatchCompute`](../../docs/core_catalog/bindings/image.lm2#L9300):**

  ```lm2
  image.gpu\sdl\glDispatchCompute(input_num_groups_x input_num_groups_y input_num_groups_z)
  ```

  Source: [SDL_opengl_glext.h:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2771) · [LMX adapter: image.lm2:9293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9293) · [glDispatchCompute.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDispatchCompute.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f747831927ba386c).

  <a id="reading-method-capi_f747831927ba386c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDispatchComputeGroupSizeARB`](../../docs/core_catalog/bindings/image.lm2#L9289)

  **Call shape [`glDispatchComputeGroupSizeARB`](../../docs/core_catalog/bindings/image.lm2#L9289):**

  ```lm2
  image.gpu\sdl\glDispatchComputeGroupSizeARB(input_num_groups_x input_num_groups_y input_num_groups_z input_group_size_x input_group_size_y input_group_size_z)
  ```

  Source: [SDL_opengl_glext.h:3314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3314) · [LMX adapter: image.lm2:9279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9279) · [gl.xml:11171](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11171)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5054e3ecf4b7caa4).

  <a id="reading-method-capi_5054e3ecf4b7caa4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDispatchComputeIndirect`](../../docs/core_catalog/bindings/image.lm2#L8123)

  **Call shape [`glDispatchComputeIndirect`](../../docs/core_catalog/bindings/image.lm2#L8123):**

  ```lm2
  image.gpu\sdl\glDispatchComputeIndirect(input_indirect)
  ```

  Source: [SDL_opengl_glext.h:2772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2772) · [LMX adapter: image.lm2:8117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8117) · [glDispatchComputeIndirect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDispatchComputeIndirect.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b09c78f5ad88500b).

  <a id="reading-method-capi_b09c78f5ad88500b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\scb_dispatch`](../../docs/core_catalog/bindings/image.lm2#L55176)

  record dispatch command

  **Call shape [`scb_dispatch`](../../docs/core_catalog/bindings/image.lm2#L55176):**

  ```lm2
  image.gpu\sokol\scb_dispatch(input_cb input_num_groups_x input_num_groups_y input_num_groups_z)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1425) · [LMX adapter: image.lm2:55167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55167)

  Source: [sokol_cmdbuf.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-437) · [LMX adapter: image.lm2:55167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55167) · [sokol_cmdbuf.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-438) · [LMX adapter: image.lm2:55167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55167)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5829eee1bfbab247).

  <a id="reading-method-capi_5829eee1bfbab247"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\scb_dispatch_indirect`](../../docs/core_catalog/bindings/image.lm2#L55260)

  record dispatch-indirect command

  **Call shape [`scb_dispatch_indirect`](../../docs/core_catalog/bindings/image.lm2#L55260):**

  ```lm2
  image.gpu\sokol\scb_dispatch_indirect(input_cb input_buf input_offset)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1435) · [LMX adapter: image.lm2:55251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55251)

  Source: [sokol_cmdbuf.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-439) · [LMX adapter: image.lm2:55251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55251) · [sokol_cmdbuf.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-440) · [LMX adapter: image.lm2:55251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55251)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_861e61afa6a4304e).

  <a id="reading-method-capi_861e61afa6a4304e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-drawing-indirect"></a>
### Indirect commands

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buf`, `cb`, `indirect`, `offset` | Command/data buffer and indirect-command address/byte offset. |
| `mode`, `type` | Primitive mode and index type. |
| `drawcount`, `drawCount`, `maxdrawcount`, `maxDrawCount`, `primcount`, `stride` | Command count or count-buffer offset, maximum count and record stride in bytes. In *IndirectCount, drawcount is the count’s parameter-buffer offset. |
| `vertexBufferCount` | Vertex-buffer description count included in each bindless command. |

- [`image.gpu\glDrawArraysIndirect`](../../docs/core_catalog/bindings/image.lm2#L24404)

  **Call shape [`glDrawArraysIndirect`](../../docs/core_catalog/bindings/image.lm2#L24404):**

  ```lm2
  image.gpu\sdl\glDrawArraysIndirect(input_mode input_indirect)
  ```

  Source: [SDL_opengl_glext.h:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2060) · [LMX adapter: image.lm2:24394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24394) · [glDrawArraysIndirect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawArraysIndirect.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d77067557d9a5fe).

  <a id="reading-method-capi_7d77067557d9a5fe"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawElementsIndirect`](../../docs/core_catalog/bindings/image.lm2#L15757)

  **Call shape [`glDrawElementsIndirect`](../../docs/core_catalog/bindings/image.lm2#L15757):**

  ```lm2
  image.gpu\sdl\glDrawElementsIndirect(input_mode input_type input_indirect)
  ```

  Source: [SDL_opengl_glext.h:2061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2061) · [LMX adapter: image.lm2:15746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15746) · [glDrawElementsIndirect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawElementsIndirect.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_15ea07a6de45f501).

  <a id="reading-method-capi_15ea07a6de45f501"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawMeshTasksIndirectNV`](../../docs/core_catalog/bindings/image.lm2#L8128)

  **Call shape [`glDrawMeshTasksIndirectNV`](../../docs/core_catalog/bindings/image.lm2#L8128):**

  ```lm2
  image.gpu\sdl\glDrawMeshTasksIndirectNV(input_indirect)
  ```

  Source: [SDL_opengl_glext.h:10750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10750) · [LMX adapter: image.lm2:8117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8117) · [gl.xml:11518](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11518)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39474b4a099bf621).

  <a id="reading-method-capi_39474b4a099bf621"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawArraysIndirect`](../../docs/core_catalog/bindings/image.lm2#L24507)

  **Call shape [`glMultiDrawArraysIndirect`](../../docs/core_catalog/bindings/image.lm2#L24507):**

  ```lm2
  image.gpu\sdl\glMultiDrawArraysIndirect(input_mode input_indirect input_drawcount input_stride)
  ```

  Source: [SDL_opengl_glext.h:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2783) · [LMX adapter: image.lm2:24494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24494) · [glMultiDrawArraysIndirect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawArraysIndirect.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_094ee51bf337d178).

  <a id="reading-method-capi_094ee51bf337d178"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawArraysIndirectAMD`](../../docs/core_catalog/bindings/image.lm2#L24541)

  **Call shape [`glMultiDrawArraysIndirectAMD`](../../docs/core_catalog/bindings/image.lm2#L24541):**

  ```lm2
  image.gpu\sdl\glMultiDrawArraysIndirectAMD(input_mode input_indirect input_primcount input_stride)
  ```

  Source: [SDL_opengl_glext.h:5917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5917) · [LMX adapter: image.lm2:24528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24528) · [glMultiDrawArraysIndirect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawArraysIndirect.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dccac308c69e4d1e).

  <a id="reading-method-capi_dccac308c69e4d1e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawArraysIndirectBindlessCountNV`](../../docs/core_catalog/bindings/image.lm2#L24578)

  **Call shape [`glMultiDrawArraysIndirectBindlessCountNV`](../../docs/core_catalog/bindings/image.lm2#L24578):**

  ```lm2
  image.gpu\sdl\glMultiDrawArraysIndirectBindlessCountNV(input_mode input_indirect input_drawCount input_maxDrawCount input_stride input_vertexBufferCount)
  ```

  Source: [SDL_opengl_glext.h:9877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9877) · [LMX adapter: image.lm2:24564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24564) · [gl.xml:18092](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18092)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_244a47749d806936).

  <a id="reading-method-capi_244a47749d806936"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawArraysIndirectBindlessNV`](../../docs/core_catalog/bindings/image.lm2#L24559)

  **Call shape [`glMultiDrawArraysIndirectBindlessNV`](../../docs/core_catalog/bindings/image.lm2#L24559):**

  ```lm2
  image.gpu\sdl\glMultiDrawArraysIndirectBindlessNV(input_mode input_indirect input_drawCount input_stride input_vertexBufferCount)
  ```

  Source: [SDL_opengl_glext.h:9867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9867) · [LMX adapter: image.lm2:24546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24546) · [gl.xml:18101](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18101)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_030499f90065fbdf).

  <a id="reading-method-capi_030499f90065fbdf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawArraysIndirectCount`](../../docs/core_catalog/bindings/image.lm2#L24475)

  **Call shape [`glMultiDrawArraysIndirectCount`](../../docs/core_catalog/bindings/image.lm2#L24475):**

  ```lm2
  image.gpu\sdl\glMultiDrawArraysIndirectCount(input_mode input_indirect input_drawcount input_maxdrawcount input_stride)
  ```

  Source: [SDL_opengl_glext.h:3172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3172) · [LMX adapter: image.lm2:24458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24458) · [glMultiDrawArraysIndirectCount.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawArraysIndirectCount.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8767d8b14bcfaca8).

  <a id="reading-method-capi_8767d8b14bcfaca8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawArraysIndirectCountARB`](../../docs/core_catalog/bindings/image.lm2#L24489)

  **Call shape [`glMultiDrawArraysIndirectCountARB`](../../docs/core_catalog/bindings/image.lm2#L24489):**

  ```lm2
  image.gpu\sdl\glMultiDrawArraysIndirectCountARB(input_mode input_indirect input_drawcount input_maxdrawcount input_stride)
  ```

  Source: [SDL_opengl_glext.h:3908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3908) · [LMX adapter: image.lm2:24458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24458) · [glMultiDrawArraysIndirectCount.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawArraysIndirectCount.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c25cdfbc1f179eb2).

  <a id="reading-method-capi_c25cdfbc1f179eb2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawArraysIndirectEXT`](../../docs/core_catalog/bindings/image.lm2#L24524)

  **Call shape [`glMultiDrawArraysIndirectEXT`](../../docs/core_catalog/bindings/image.lm2#L24524):**

  ```lm2
  image.gpu\sdl\glMultiDrawArraysIndirectEXT(input_mode input_indirect input_drawcount input_stride)
  ```

  Source: [SDL_opengles2_gl2ext.h:1630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1630) · [LMX adapter: image.lm2:24511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24511) · [glMultiDrawArraysIndirect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawArraysIndirect.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_94738f09eb815003).

  <a id="reading-method-capi_94738f09eb815003"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawElementsIndirect`](../../docs/core_catalog/bindings/image.lm2#L15817)

  **Call shape [`glMultiDrawElementsIndirect`](../../docs/core_catalog/bindings/image.lm2#L15817):**

  ```lm2
  image.gpu\sdl\glMultiDrawElementsIndirect(input_mode input_type input_indirect input_drawcount input_stride)
  ```

  Source: [SDL_opengl_glext.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2784) · [LMX adapter: image.lm2:15802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15802) · [glMultiDrawElementsIndirect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElementsIndirect.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d140e4269d6d1a88).

  <a id="reading-method-capi_d140e4269d6d1a88"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawElementsIndirectAMD`](../../docs/core_catalog/bindings/image.lm2#L15855)

  **Call shape [`glMultiDrawElementsIndirectAMD`](../../docs/core_catalog/bindings/image.lm2#L15855):**

  ```lm2
  image.gpu\sdl\glMultiDrawElementsIndirectAMD(input_mode input_type input_indirect input_primcount input_stride)
  ```

  Source: [SDL_opengl_glext.h:5918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5918) · [LMX adapter: image.lm2:15840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15840) · [glMultiDrawElementsIndirect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElementsIndirect.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ccbf9ec18515fc70).

  <a id="reading-method-capi_ccbf9ec18515fc70"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawElementsIndirectBindlessCountNV`](../../docs/core_catalog/bindings/image.lm2#L15894)

  **Call shape [`glMultiDrawElementsIndirectBindlessCountNV`](../../docs/core_catalog/bindings/image.lm2#L15894):**

  ```lm2
  image.gpu\sdl\glMultiDrawElementsIndirectBindlessCountNV(input_mode input_type input_indirect input_drawCount input_maxDrawCount input_stride input_vertexBufferCount)
  ```

  Source: [SDL_opengl_glext.h:9878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9878) · [LMX adapter: image.lm2:15879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15879) · [gl.xml:18194](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18194)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54c22e7f2783aa8e).

  <a id="reading-method-capi_54c22e7f2783aa8e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawElementsIndirectBindlessNV`](../../docs/core_catalog/bindings/image.lm2#L15874)

  **Call shape [`glMultiDrawElementsIndirectBindlessNV`](../../docs/core_catalog/bindings/image.lm2#L15874):**

  ```lm2
  image.gpu\sdl\glMultiDrawElementsIndirectBindlessNV(input_mode input_type input_indirect input_drawCount input_stride input_vertexBufferCount)
  ```

  Source: [SDL_opengl_glext.h:9868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9868) · [LMX adapter: image.lm2:15860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15860) · [gl.xml:18204](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18204)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_721eb6da5f114d8c).

  <a id="reading-method-capi_721eb6da5f114d8c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawElementsIndirectCount`](../../docs/core_catalog/bindings/image.lm2#L15781)

  **Call shape [`glMultiDrawElementsIndirectCount`](../../docs/core_catalog/bindings/image.lm2#L15781):**

  ```lm2
  image.gpu\sdl\glMultiDrawElementsIndirectCount(input_mode input_type input_indirect input_drawcount input_maxdrawcount input_stride)
  ```

  Source: [SDL_opengl_glext.h:3173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3173) · [LMX adapter: image.lm2:15762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15762) · [glMultiDrawElementsIndirectCount.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElementsIndirectCount.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aaa29d681206e9c6).

  <a id="reading-method-capi_aaa29d681206e9c6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawElementsIndirectCountARB`](../../docs/core_catalog/bindings/image.lm2#L15797)

  **Call shape [`glMultiDrawElementsIndirectCountARB`](../../docs/core_catalog/bindings/image.lm2#L15797):**

  ```lm2
  image.gpu\sdl\glMultiDrawElementsIndirectCountARB(input_mode input_type input_indirect input_drawcount input_maxdrawcount input_stride)
  ```

  Source: [SDL_opengl_glext.h:3909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3909) · [LMX adapter: image.lm2:15762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15762) · [glMultiDrawElementsIndirectCount.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElementsIndirectCount.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_792f385f718d161b).

  <a id="reading-method-capi_792f385f718d161b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawElementsIndirectEXT`](../../docs/core_catalog/bindings/image.lm2#L15836)

  **Call shape [`glMultiDrawElementsIndirectEXT`](../../docs/core_catalog/bindings/image.lm2#L15836):**

  ```lm2
  image.gpu\sdl\glMultiDrawElementsIndirectEXT(input_mode input_type input_indirect input_drawcount input_stride)
  ```

  Source: [SDL_opengles2_gl2ext.h:1631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1631) · [LMX adapter: image.lm2:15821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15821) · [glMultiDrawElementsIndirect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElementsIndirect.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_323cf07a2ce4cfcd).

  <a id="reading-method-capi_323cf07a2ce4cfcd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawMeshTasksIndirectCountNV`](../../docs/core_catalog/bindings/image.lm2#L28381)

  **Call shape [`glMultiDrawMeshTasksIndirectCountNV`](../../docs/core_catalog/bindings/image.lm2#L28381):**

  ```lm2
  image.gpu\sdl\glMultiDrawMeshTasksIndirectCountNV(input_indirect input_drawcount input_maxdrawcount input_stride)
  ```

  <a id="worked-capi_51832bbad143ef43"></a>
  **LMX example · `glMultiDrawMeshTasksIndirectCountNV`**

  Count calls to `glMultiDrawMeshTasksIndirectCountNV` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glMultiDrawMeshTasksIndirectCountNV(indirect drawcount maxdrawcount stride)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:10752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10752) · [LMX adapter: image.lm2:28372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28372) · [gl.xml:18260](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18260)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_51832bbad143ef43).

  <a id="reading-method-capi_51832bbad143ef43"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawMeshTasksIndirectNV`](../../docs/core_catalog/bindings/image.lm2#L28394)

  **Call shape [`glMultiDrawMeshTasksIndirectNV`](../../docs/core_catalog/bindings/image.lm2#L28394):**

  ```lm2
  image.gpu\sdl\glMultiDrawMeshTasksIndirectNV(input_indirect input_drawcount input_stride)
  ```

  Source: [SDL_opengl_glext.h:10751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10751) · [LMX adapter: image.lm2:28386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28386) · [gl.xml:18247](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18247)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_00311fbcbe36792f).

  <a id="reading-method-capi_00311fbcbe36792f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\scb_draw_indirect`](../../docs/core_catalog/bindings/image.lm2#L55268)

  record draw-indirect command

  **Call shape [`scb_draw_indirect`](../../docs/core_catalog/bindings/image.lm2#L55268):**

  ```lm2
  image.gpu\sokol\scb_draw_indirect(input_cb input_buf input_offset)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1415) · [LMX adapter: image.lm2:55251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55251)

  Source: [sokol_cmdbuf.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-435) · [LMX adapter: image.lm2:55251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55251) · [sokol_cmdbuf.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-436) · [LMX adapter: image.lm2:55251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55251)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f369882713cd681c).

  <a id="reading-method-capi_f369882713cd681c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-drawing-geometry"></a>
### Geometry and drawing

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device`, `renderer` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `render_pass`, `cb` | Render pass/context or command buffer and drawing layer. |
| `mode`, `primitiveMode`, `first`, `base_element`, `num_elements`, `count`, `num_vertices`, `num_indices` | Primitive mode, first element and vertex/index count. |
| `base_vertex`, `base_instance`, `baseinstance`, `num_instances`, `instancecount` | Vertex-index offset, first instance and instance count. |
| `indices`, `type`, `size_indices`, `start`, `end` | Index array, index width/type and used-index range. |
| `vertices`, `points`, `rect`, `rects`, `xy`, `uv`, `color`, `xy_stride`, `uv_stride`, `color_stride`, `texture` | Geometry, color and texture coordinates. SDL_RenderGeometryRaw array strides are bytes; texture selects an image. |
| `x`, `y`, `x1`, `x2`, `y1`, `y2`, `w`, `h`, `width`, `height`, `scale`, `scaleX`, `scaleY` | Draw-region coordinates, dimensions and scale. |
| `r`, `g`, `b`, `a`, `red`, `green`, `blue`, `alpha`, `blend_constants`, `sfactor`, `dfactor`, `sfactorAlpha`, `sfactorRGB`, `dfactorAlpha`, `dfactorRGB`, `srcAlpha`, `srcRGB`, `dstAlpha`, `dstRGB`, `modeAlpha`, `modeRGB` | Color/blend constants, source/destination factors and separate RGB/alpha operations. |
| `buf`, `buffer`, `indirects`, `drawcount`, `primcount`, `modestride`, `sizes`, `size`, `list`, `segment`, `states`, `fbos`, `event` | Buffer/batch-command array, count/stride and framebuffer states; event receives an extension completion marker. |
| `src`, `dst`, `pixels`, `format`, `pname`, `value`, `mask`, `preserveMask` | Pixel source/destination, format, selected state and clear/preserve masks; s specifies uniform Sokol scaling. |

- [`image.gpu\ConvertEventToRenderCoordinates`](../../docs/core_catalog/bindings/image.lm2#L44746)

  Convert the coordinates in an event to render coordinates.

  **Result:** true if the event is converted or doesn't need conversion, or
  false on failure; call SDL_GetError() for more information.

  **Call shape [`SDL_ConvertEventToRenderCoordinates`](../../docs/core_catalog/bindings/image.lm2#L44746):**

  ```lm2
  image.gpu\sdl\ConvertEventToRenderCoordinates(input_renderer input_event)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This takes into account several states:

  - The window dimensions.
  - The logical presentation settings (SDL_SetRenderLogicalPresentation)
  - The scale (SDL_SetRenderScale)
  - The viewport (SDL_SetRenderViewport)

  Various event types are converted with this function: mouse, touch, pen,
  etc.

  Touch coordinates are converted from normalized coordinates in the window
  to non-normalized rendering coordinates.

  Relative mouse coordinates (xrel and yrel event fields) are _also_
  converted. Applications that do not want these fields converted should use
  SDL_RenderCoordinatesFromWindow() on the specific event fields instead of
  converting the entire event structure.

  Once converted, coordinates may be outside the rendering area.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderCoordinatesFromWindow

  </details>

  **C implementation:** [SDL_render.c:3103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3103)

  Source: [SDL_render.h:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1685) · [LMX adapter: image.lm2:44736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44736) · [SDL_render.h:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1719) · [LMX adapter: image.lm2:44736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44736)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ba449c693f80aea).

  <a id="reading-method-capi_7ba449c693f80aea"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GDKSuspendGPU`](../../docs/core_catalog/bindings/image.lm2#L46515)

  Call this to suspend GPU operation on Xbox when you receive the SDL_EVENT_DID_ENTER_BACKGROUND event.

  **Call shape [`SDL_GDKSuspendGPU`](../../docs/core_catalog/bindings/image.lm2#L46515):**

  ```lm2
  image.gpu\sdl\GDKSuspendGPU(input_device)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Do NOT call any SDL_GPU functions after calling this function! This must
  also be called before calling SDL_GDKSuspendComplete.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AddEventWatch

  </details>

  **C implementation — source variants:** [SDL_core_unsupported.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=en#line-64) · [SDL_gpu_d3d12.c:9677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2Fd3d12%2FSDL_gpu_d3d12.c&lang=en#line-9677)

  Source: [SDL_gpu.h:4600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4600) · [LMX adapter: image.lm2:46498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46498) · [SDL_gpu.h:4613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4613) · [LMX adapter: image.lm2:46498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46498)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ac05a24fc3b3962).

  <a id="reading-method-capi_0ac05a24fc3b3962"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\GetCurrentRenderOutputSize`](../../docs/core_catalog/bindings/image.lm2#L45286)

  Get the current output size in pixels of a rendering context.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetCurrentRenderOutputSize`](../../docs/core_catalog/bindings/image.lm2#L45286):**

  ```lm2
  image.gpu\sdl\GetCurrentRenderOutputSize(input_renderer input_w input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If a rendering target is active, this will return the size of the rendering
  target in pixels, otherwise return the value of SDL_GetRenderOutputSize().

  Rendering target or not, the output will be adjusted by the current logical
  presentation state, dictated by SDL_SetRenderLogicalPresentation().

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetRenderOutputSize

  </details>

  **C implementation:** [SDL_render.c:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-1388)

  Source: [SDL_render.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-602) · [LMX adapter: image.lm2:45276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45276) · [SDL_render.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-623) · [LMX adapter: image.lm2:45276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45276)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1abcc04effd913d3).

  <a id="reading-method-capi_1abcc04effd913d3"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GetRenderClipRect`](../../docs/core_catalog/bindings/image.lm2#L44789)

  Get the clip rectangle for the current target.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetRenderClipRect`](../../docs/core_catalog/bindings/image.lm2#L44789):**

  ```lm2
  image.gpu\sdl\GetRenderClipRect(input_renderer input_rect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Each render target has its own clip rectangle. This function gets the
  cliprect for the current render target.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderClipEnabled
  sa: SDL_SetRenderClipRect

  </details>

  **C implementation:** [SDL_render.c:3311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3311)

  Source: [SDL_render.h:1833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1833) · [LMX adapter: image.lm2:44779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44779) · [SDL_render.h:1852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1852) · [LMX adapter: image.lm2:44779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44779)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b9691106eb58b8ba).

  <a id="reading-method-capi_b9691106eb58b8ba"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GetRenderColorScale`](../../docs/core_catalog/bindings/image.lm2#L45224)

  Get the color scale used for render operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetRenderColorScale`](../../docs/core_catalog/bindings/image.lm2#L45224):**

  ```lm2
  image.gpu\sdl\GetRenderColorScale(input_renderer input_scale)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetRenderColorScale

  </details>

  **C implementation:** [SDL_render.c:3479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3479)

  Source: [SDL_render.h:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2043) · [LMX adapter: image.lm2:45215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45215) · [SDL_render.h:2057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2057) · [LMX adapter: image.lm2:45215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45215)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ce10d34b1cebac5).

  <a id="reading-method-capi_7ce10d34b1cebac5"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GetRenderDrawColor`](../../docs/core_catalog/bindings/image.lm2#L45085)

  Get the color used for drawing operations (Rect, Line and Clear).

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetRenderDrawColor`](../../docs/core_catalog/bindings/image.lm2#L45085):**

  ```lm2
  image.gpu\sdl\GetRenderDrawColor(input_renderer input_r input_g input_b input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetRenderDrawColorFloat
  sa: SDL_SetRenderDrawColor

  </details>

  **C implementation:** [SDL_render.c:3399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3399)

  Source: [SDL_render.h:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1971) · [LMX adapter: image.lm2:45072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45072) · [SDL_render.h:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1993) · [LMX adapter: image.lm2:45072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45072)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_457aeb40bb450170).

  <a id="reading-method-capi_457aeb40bb450170"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GetRenderDrawColorFloat`](../../docs/core_catalog/bindings/image.lm2#L45256)

  Get the color used for drawing operations (Rect, Line and Clear).

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetRenderDrawColorFloat`](../../docs/core_catalog/bindings/image.lm2#L45256):**

  ```lm2
  image.gpu\sdl\GetRenderDrawColorFloat(input_renderer input_r input_g input_b input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetRenderDrawColorFloat
  sa: SDL_GetRenderDrawColor

  </details>

  **C implementation:** [SDL_render.c:3434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3434)

  Source: [SDL_render.h:1995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1995) · [LMX adapter: image.lm2:45244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45244) · [SDL_render.h:2017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2017) · [LMX adapter: image.lm2:45244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45244)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_58926cf3a1321564).

  <a id="reading-method-capi_58926cf3a1321564"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GetRenderLogicalPresentation`](../../docs/core_catalog/bindings/image.lm2#L45312)

  Get device independent resolution and presentation mode for rendering.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetRenderLogicalPresentation`](../../docs/core_catalog/bindings/image.lm2#L45312):**

  ```lm2
  image.gpu\sdl\GetRenderLogicalPresentation(input_renderer input_w input_h input_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function gets the width and height of the logical rendering output, or
  0 if a logical resolution is not enabled.

  Each render target has its own logical presentation state. This function
  gets the state for the current render target.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetRenderLogicalPresentation

  </details>

  **C implementation:** [SDL_render.c:2986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2986)

  Source: [SDL_render.h:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1578) · [LMX adapter: image.lm2:45300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45300) · [SDL_render.h:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1601) · [LMX adapter: image.lm2:45300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45300)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_528d6645fb103e49).

  <a id="reading-method-capi_528d6645fb103e49"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GetRenderLogicalPresentationRect`](../../docs/core_catalog/bindings/image.lm2#L44760)

  Get the final presentation rectangle for rendering.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetRenderLogicalPresentationRect`](../../docs/core_catalog/bindings/image.lm2#L44760):**

  ```lm2
  image.gpu\sdl\GetRenderLogicalPresentationRect(input_renderer input_rect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function returns the calculated rectangle used for logical
  presentation, based on the presentation mode and output size. If logical
  presentation is disabled, it will fill the rectangle with the output size,
  in pixels.

  Each render target has its own logical presentation state. This function
  gets the rectangle for the current render target.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetRenderLogicalPresentation

  </details>

  **C implementation:** [SDL_render.c:3006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3006)

  Source: [SDL_render.h:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1603) · [LMX adapter: image.lm2:44751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44751) · [SDL_render.h:1626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1626) · [LMX adapter: image.lm2:44751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44751)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c80dab99127f451).

  <a id="reading-method-capi_0c80dab99127f451"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GetRenderOutputSize`](../../docs/core_catalog/bindings/image.lm2#L45295)

  Get the output size in pixels of a rendering context.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetRenderOutputSize`](../../docs/core_catalog/bindings/image.lm2#L45295):**

  ```lm2
  image.gpu\sdl\GetRenderOutputSize(input_renderer input_w input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This returns the true output size in pixels, ignoring any render targets or
  logical size and presentation.

  For the output size of the current rendering target, with logical size
  adjustments, use SDL_GetCurrentRenderOutputSize() instead.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetCurrentRenderOutputSize

  </details>

  **C implementation:** [SDL_render.c:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-1367)

  Source: [SDL_render.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-579) · [LMX adapter: image.lm2:45276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45276) · [SDL_render.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-600) · [LMX adapter: image.lm2:45276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45276)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55b400568e81987c).

  <a id="reading-method-capi_55b400568e81987c"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GetRenderSafeArea`](../../docs/core_catalog/bindings/image.lm2#L44797)

  Get the safe area for rendering within the current viewport.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetRenderSafeArea`](../../docs/core_catalog/bindings/image.lm2#L44797):**

  ```lm2
  image.gpu\sdl\GetRenderSafeArea(input_renderer input_rect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Some devices have portions of the screen which are partially obscured or
  not interactive, possibly due to on-screen controls, curved edges, camera
  notches, TV overscan, etc. This function provides the area of the current
  viewport which is safe to have interactible content. You should continue
  rendering into the rest of the render target, but it should not contain
  visually important or interactible content.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_render.c:3247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3247)

  Source: [SDL_render.h:1790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1790) · [LMX adapter: image.lm2:44779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44779) · [SDL_render.h:1810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1810) · [LMX adapter: image.lm2:44779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44779)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f4f8ea5909269fa4).

  <a id="reading-method-capi_f4f8ea5909269fa4"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GetRenderScale`](../../docs/core_catalog/bindings/image.lm2#L45239)

  Get the drawing scale for the current target.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetRenderScale`](../../docs/core_catalog/bindings/image.lm2#L45239):**

  ```lm2
  image.gpu\sdl\GetRenderScale(input_renderer input_scaleX input_scaleY)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Each render target has its own scale. This function gets the scale for the
  current render target.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetRenderScale

  </details>

  **C implementation:** [SDL_render.c:3356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3356)

  Source: [SDL_render.h:1901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1901) · [LMX adapter: image.lm2:45229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45229) · [SDL_render.h:1919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1919) · [LMX adapter: image.lm2:45229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45229)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7595d02f449c26cc).

  <a id="reading-method-capi_7595d02f449c26cc"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\GetRenderViewport`](../../docs/core_catalog/bindings/image.lm2#L44805)

  Get the drawing area for the current target.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetRenderViewport`](../../docs/core_catalog/bindings/image.lm2#L44805):**

  ```lm2
  image.gpu\sdl\GetRenderViewport(input_renderer input_rect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Each render target has its own viewport. This function gets the viewport
  for the current render target.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderViewportSet
  sa: SDL_SetRenderViewport

  </details>

  **C implementation:** [SDL_render.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3191)

  Source: [SDL_render.h:1748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1748) · [LMX adapter: image.lm2:44779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44779) · [SDL_render.h:1766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1766) · [LMX adapter: image.lm2:44779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44779)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_163dcc119c790aa9).

  <a id="reading-method-capi_163dcc119c790aa9"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\RenderClear`](../../docs/core_catalog/bindings/image.lm2#L46576)

  Clear the current rendering target with the drawing color.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderClear`](../../docs/core_catalog/bindings/image.lm2#L46576):**

  ```lm2
  image.gpu\sdl\RenderClear(input_renderer)
  ```

  <a id="worked-capi_5f5015589b2b37a7"></a>
  **LMX example · `SDL_RenderClear`**

  Record the answer from `RenderClear` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sdl\RenderClear(renderer)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  This function clears the entire rendering target, ignoring the viewport and
  the clip rectangle. Note, that clearing will also set/fill all pixels of
  the rendering target to current renderer draw color, so make sure to invoke
  SDL_SetRenderDrawColor() when needed.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetRenderDrawColor

  </details>

  **C implementation:** [SDL_render.c:3523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3523)

  Source: [SDL_render.h:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2096) · [LMX adapter: image.lm2:46562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46562) · [SDL_render.h:2114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2114) · [LMX adapter: image.lm2:46562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46562)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f5015589b2b37a7).

  <a id="reading-method-capi_5f5015589b2b37a7"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\RenderClipEnabled`](../../docs/core_catalog/bindings/image.lm2#L46583)

  Get whether clipping is enabled on the given render target.

  **Result:** true if clipping is enabled or false if not; call SDL_GetError()
  for more information.

  **Call shape [`SDL_RenderClipEnabled`](../../docs/core_catalog/bindings/image.lm2#L46583):**

  ```lm2
  image.gpu\sdl\RenderClipEnabled(input_renderer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Each render target has its own clip rectangle. This function checks the
  cliprect for the current render target.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetRenderClipRect
  sa: SDL_SetRenderClipRect

  </details>

  **C implementation:** [SDL_render.c:3325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3325)

  Source: [SDL_render.h:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1854) · [LMX adapter: image.lm2:46562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46562) · [SDL_render.h:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1871) · [LMX adapter: image.lm2:46562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46562)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_245b8362e2d334e1).

  <a id="reading-method-capi_245b8362e2d334e1"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\RenderFillRect`](../../docs/core_catalog/bindings/image.lm2#L45124)

  Fill a rectangle on the current rendering target with the drawing color at subpixel precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderFillRect`](../../docs/core_catalog/bindings/image.lm2#L45124):**

  ```lm2
  image.gpu\sdl\RenderFillRect(input_renderer input_rect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderFillRects

  </details>

  **C implementation:** [SDL_render.c:3966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3966)

  Source: [SDL_render.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2222) · [LMX adapter: image.lm2:45115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45115) · [SDL_render.h:2238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2238) · [LMX adapter: image.lm2:45115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45115)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_af7deef024b00754).

  <a id="reading-method-capi_af7deef024b00754"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\RenderFillRects`](../../docs/core_catalog/bindings/image.lm2#L45149)

  Fill some number of rectangles on the current rendering target with the drawing color at subpixel precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderFillRects`](../../docs/core_catalog/bindings/image.lm2#L45149):**

  ```lm2
  image.gpu\sdl\RenderFillRects(input_renderer input_rects input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderFillRect

  </details>

  **C implementation:** [SDL_render.c:3980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3980)

  Source: [SDL_render.h:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2240) · [LMX adapter: image.lm2:45138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45138) · [SDL_render.h:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2256) · [LMX adapter: image.lm2:45138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45138)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_65a70a6db68165e5).

  <a id="reading-method-capi_65a70a6db68165e5"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\RenderGeometry`](../../docs/core_catalog/bindings/image.lm2#L45067)

  Render a list of triangles, optionally using a texture and indices into the vertex array Color and alpha modulation is done per vertex (SDL_SetTextureColorMod and SDL_SetTextureAlphaMod are ignored).

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderGeometry`](../../docs/core_catalog/bindings/image.lm2#L45067):**

  ```lm2
  image.gpu\sdl\RenderGeometry(input_renderer input_texture input_vertices input_num_vertices input_indices input_num_indices)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderGeometryRaw
  sa: SDL_SetRenderTextureAddressMode

  </details>

  **C implementation:** [SDL_render.c:4826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-4826)

  Source: [SDL_render.h:2441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2441) · [LMX adapter: image.lm2:45048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45048) · [SDL_render.h:2464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2464) · [LMX adapter: image.lm2:45048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45048)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39c68d2be158e107).

  <a id="reading-method-capi_39c68d2be158e107"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\RenderGeometryRaw`](../../docs/core_catalog/bindings/image.lm2#L44900)

  Render a list of triangles, optionally using a texture and indices into the vertex arrays Color and alpha modulation is done per vertex (SDL_SetTextureColorMod and SDL_SetTextureAlphaMod are ignored).

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderGeometryRaw`](../../docs/core_catalog/bindings/image.lm2#L44900):**

  ```lm2
  image.gpu\sdl\RenderGeometryRaw(input_renderer input_texture input_xy input_xy_stride input_color input_color_stride input_uv input_uv_stride input_num_vertices input_indices input_num_indices input_size_indices)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderGeometry
  sa: SDL_SetRenderTextureAddressMode

  </details>

  **C implementation:** [SDL_render.c:5233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-5233)

  Source: [SDL_render.h:2469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2469) · [LMX adapter: image.lm2:44871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44871) · [SDL_render.h:2497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2497) · [LMX adapter: image.lm2:44871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44871)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a953c0c422111bb).

  <a id="reading-method-capi_7a953c0c422111bb"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\RenderLine`](../../docs/core_catalog/bindings/image.lm2#L44651)

  Draw a line on the current rendering target at subpixel precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderLine`](../../docs/core_catalog/bindings/image.lm2#L44651):**

  ```lm2
  image.gpu\sdl\RenderLine(input_renderer input_x1 input_y1 input_x2 input_y2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderLines

  </details>

  **C implementation:** [SDL_render.c:3594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3594)

  Source: [SDL_render.h:2150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2150) · [LMX adapter: image.lm2:44639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44639) · [SDL_render.h:2167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2167) · [LMX adapter: image.lm2:44639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44639)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1dd211b9cee5f7ff).

  <a id="reading-method-capi_1dd211b9cee5f7ff"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\RenderLines`](../../docs/core_catalog/bindings/image.lm2#L45101)

  Draw a series of connected lines on the current rendering target at subpixel precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderLines`](../../docs/core_catalog/bindings/image.lm2#L45101):**

  ```lm2
  image.gpu\sdl\RenderLines(input_renderer input_points input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderLine

  </details>

  **C implementation:** [SDL_render.c:3771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3771)

  Source: [SDL_render.h:2169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2169) · [LMX adapter: image.lm2:45090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45090) · [SDL_render.h:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2185) · [LMX adapter: image.lm2:45090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45090)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a854676e1ea552a2).

  <a id="reading-method-capi_a854676e1ea552a2"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\RenderPoint`](../../docs/core_catalog/bindings/image.lm2#L44600)

  Draw a point on the current rendering target at subpixel precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderPoint`](../../docs/core_catalog/bindings/image.lm2#L44600):**

  ```lm2
  image.gpu\sdl\RenderPoint(input_renderer input_x input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderPoints

  </details>

  **C implementation:** [SDL_render.c:3530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3530)

  Source: [SDL_render.h:2116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2116) · [LMX adapter: image.lm2:44590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44590) · [SDL_render.h:2131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2131) · [LMX adapter: image.lm2:44590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44590)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ee1a43c65010a925).

  <a id="reading-method-capi_ee1a43c65010a925"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\RenderPoints`](../../docs/core_catalog/bindings/image.lm2#L45110)

  Draw multiple points on the current rendering target at subpixel precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderPoints`](../../docs/core_catalog/bindings/image.lm2#L45110):**

  ```lm2
  image.gpu\sdl\RenderPoints(input_renderer input_points input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderPoint

  </details>

  **C implementation:** [SDL_render.c:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3571)

  Source: [SDL_render.h:2133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2133) · [LMX adapter: image.lm2:45090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45090) · [SDL_render.h:2148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2148) · [LMX adapter: image.lm2:45090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45090)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d63ead0fb24d334f).

  <a id="reading-method-capi_d63ead0fb24d334f"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\RenderPresent`](../../docs/core_catalog/bindings/image.lm2#L46590)

  Update the screen with any rendering performed since the previous call.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderPresent`](../../docs/core_catalog/bindings/image.lm2#L46590):**

  ```lm2
  image.gpu\sdl\RenderPresent(input_renderer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL's rendering functions operate on a backbuffer; that is, calling a
  rendering function such as SDL_RenderLine() does not directly put a line on
  the screen, but rather updates the backbuffer. As such, you compose your
  entire scene and *present* the composed backbuffer to the screen as a
  complete picture.

  Therefore, when using SDL's rendering API, one does all drawing intended
  for the frame, and then calls this function once per frame to present the
  final drawing to the user.

  The backbuffer should be considered invalidated after each present; do not
  assume that previous contents will exist between frames. You are strongly
  encouraged to call SDL_RenderClear() to initialize the backbuffer before
  starting each new frame's drawing, even if you plan to overwrite every
  pixel.

  Please note, that in case of rendering to a texture - there is **no need**
  to call `SDL_RenderPresent` after drawing needed objects to a texture, and
  should not be done; you are only required to change back the rendering
  target to default via `SDL_SetRenderTarget(renderer, NULL)` afterwards, as
  textures by themselves do not have a concept of backbuffers. Calling
  SDL_RenderPresent while rendering to a texture will fail.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateRenderer
  sa: SDL_RenderClear
  sa: SDL_RenderFillRect
  sa: SDL_RenderFillRects
  sa: SDL_RenderLine
  sa: SDL_RenderLines
  sa: SDL_RenderPoint
  sa: SDL_RenderPoints
  sa: SDL_RenderRect
  sa: SDL_RenderRects
  sa: SDL_SetRenderDrawBlendMode
  sa: SDL_SetRenderDrawColor

  </details>

  **C implementation:** [SDL_render.c:5512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-5512)

  Source: [SDL_render.h:2574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2574) · [LMX adapter: image.lm2:46562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46562) · [SDL_render.h:2621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2621) · [LMX adapter: image.lm2:46562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46562)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_71bf0b916f555e07).

  <a id="reading-method-capi_71bf0b916f555e07"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\RenderReadPixels`](../../docs/core_catalog/bindings/image.lm2#L45210)

  Read pixels from the current rendering target.

  **Result:** a new SDL_Surface on success or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_RenderReadPixels`](../../docs/core_catalog/bindings/image.lm2#L45210):**

  ```lm2
  image.gpu\sdl\RenderReadPixels(input_renderer input_rect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The returned surface contains pixels inside the desired area clipped to the
  current viewport, and should be freed with SDL_DestroySurface().

  Note that this returns the actual pixels on the screen, so if you are using
  logical presentation you should use SDL_GetRenderLogicalPresentationRect()
  to get the area containing your content.

  **WARNING**: This is a very slow operation, and should not be used
  frequently. If you're using this on the main rendering target, it should be
  called after rendering and before SDL_RenderPresent().

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_render.c:5411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-5411)

  Source: [SDL_render.h:2547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2547) · [LMX adapter: image.lm2:45200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45200) · [SDL_render.h:2572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2572) · [LMX adapter: image.lm2:45200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45200)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_786e62beec887a27).

  <a id="reading-method-capi_786e62beec887a27"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\RenderRect`](../../docs/core_catalog/bindings/image.lm2#L45133)

  Draw a rectangle on the current rendering target at subpixel precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderRect`](../../docs/core_catalog/bindings/image.lm2#L45133):**

  ```lm2
  image.gpu\sdl\RenderRect(input_renderer input_rect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderRects

  </details>

  **C implementation:** [SDL_render.c:3918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3918)

  Source: [SDL_render.h:2187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2187) · [LMX adapter: image.lm2:45115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45115) · [SDL_render.h:2202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2202) · [LMX adapter: image.lm2:45115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45115)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_127f55de09bb7b69).

  <a id="reading-method-capi_127f55de09bb7b69"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\RenderRects`](../../docs/core_catalog/bindings/image.lm2#L45158)

  Draw some number of rectangles on the current rendering target at subpixel precision.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenderRects`](../../docs/core_catalog/bindings/image.lm2#L45158):**

  ```lm2
  image.gpu\sdl\RenderRects(input_renderer input_rects input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RenderRect

  </details>

  **C implementation:** [SDL_render.c:3944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3944)

  Source: [SDL_render.h:2204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2204) · [LMX adapter: image.lm2:45138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45138) · [SDL_render.h:2220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2220) · [LMX adapter: image.lm2:45138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45138)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a296e612b0e7834a).

  <a id="reading-method-capi_a296e612b0e7834a"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\RenderViewportSet`](../../docs/core_catalog/bindings/image.lm2#L46598)

  Return whether an explicit rectangle was set as the viewport.

  **Result:** true if the viewport was set to a specific rectangle, or false if
  it was set to NULL (the entire target).

  **Call shape [`SDL_RenderViewportSet`](../../docs/core_catalog/bindings/image.lm2#L46598):**

  ```lm2
  image.gpu\sdl\RenderViewportSet(input_renderer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is useful if you're saving and restoring the viewport and want to know
  whether you should restore a specific rectangle or NULL.

  Each render target has its own viewport. This function checks the viewport
  for the current render target.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetRenderViewport
  sa: SDL_SetRenderViewport

  </details>

  **C implementation:** [SDL_render.c:3217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3217)

  Source: [SDL_render.h:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1768) · [LMX adapter: image.lm2:46562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46562) · [SDL_render.h:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1788) · [LMX adapter: image.lm2:46562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46562)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28ae216473758db6).

  <a id="reading-method-capi_28ae216473758db6"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\SetGPUBlendConstants`](../../docs/core_catalog/bindings/image.lm2#L44214)

  Sets the current blend constants on a command buffer.

  **Call shape [`SDL_SetGPUBlendConstants`](../../docs/core_catalog/bindings/image.lm2#L44214):**

  ```lm2
  image.gpu\sdl\SetGPUBlendConstants(input_render_pass input_blend_constants)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_GPU_BLENDFACTOR_CONSTANT_COLOR
  sa: SDL_GPU_BLENDFACTOR_ONE_MINUS_CONSTANT_COLOR

  </details>

  **C implementation:** [SDL_gpu.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1994)

  Source: [SDL_gpu.h:3328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3328) · [LMX adapter: image.lm2:44207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44207) · [SDL_gpu.h:3339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3339) · [LMX adapter: image.lm2:44207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44207)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb04739acf726feb).

  <a id="reading-method-capi_bb04739acf726feb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\SetRenderClipRect`](../../docs/core_catalog/bindings/image.lm2#L45187)

  Set the clip rectangle for rendering on the specified target.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetRenderClipRect`](../../docs/core_catalog/bindings/image.lm2#L45187):**

  ```lm2
  image.gpu\sdl\SetRenderClipRect(input_renderer input_rect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Each render target has its own clip rectangle. This function sets the
  cliprect for the current render target.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetRenderClipRect
  sa: SDL_RenderClipEnabled

  </details>

  **C implementation:** [SDL_render.c:3294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3294)

  Source: [SDL_render.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1812) · [LMX adapter: image.lm2:45177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45177) · [SDL_render.h:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1831) · [LMX adapter: image.lm2:45177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45177)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_07671f0d536d2c0b).

  <a id="reading-method-capi_07671f0d536d2c0b"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\SetRenderColorScale`](../../docs/core_catalog/bindings/image.lm2#L44571)

  Set the color scale used for render operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetRenderColorScale`](../../docs/core_catalog/bindings/image.lm2#L44571):**

  ```lm2
  image.gpu\sdl\SetRenderColorScale(input_renderer input_scale)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The color scale is an additional scale multiplied into the pixel color
  value while rendering. This can be used to adjust the brightness of colors
  during HDR rendering, or changing HDR video brightness when playing on an
  SDR display.

  The color scale does not affect the alpha channel, only the color
  brightness.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetRenderColorScale

  </details>

  **C implementation:** [SDL_render.c:3470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3470)

  Source: [SDL_render.h:2019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2019) · [LMX adapter: image.lm2:44562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44562) · [SDL_render.h:2041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2041) · [LMX adapter: image.lm2:44562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44562)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e727afd1bec83a5f).

  <a id="reading-method-capi_e727afd1bec83a5f"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\SetRenderDrawColor`](../../docs/core_catalog/bindings/image.lm2#L44557)

  Set the color used for drawing operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetRenderDrawColor`](../../docs/core_catalog/bindings/image.lm2#L44557):**

  ```lm2
  image.gpu\sdl\SetRenderDrawColor(input_renderer input_r input_g input_b input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set the color for drawing or filling rectangles, lines, and points, and for
  SDL_RenderClear().

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetRenderDrawColor
  sa: SDL_SetRenderDrawColorFloat

  </details>

  **C implementation:** [SDL_render.c:3378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3378)

  Source: [SDL_render.h:1921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1921) · [LMX adapter: image.lm2:44544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44544) · [SDL_render.h:1944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1944) · [LMX adapter: image.lm2:44544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44544)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_688c0d210e621a2f).

  <a id="reading-method-capi_688c0d210e621a2f"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\SetRenderDrawColorFloat`](../../docs/core_catalog/bindings/image.lm2#L44635)

  Set the color used for drawing operations (Rect, Line and Clear).

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetRenderDrawColorFloat`](../../docs/core_catalog/bindings/image.lm2#L44635):**

  ```lm2
  image.gpu\sdl\SetRenderDrawColorFloat(input_renderer input_r input_g input_b input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set the color for drawing or filling rectangles, lines, and points, and for
  SDL_RenderClear().

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetRenderDrawColorFloat
  sa: SDL_SetRenderDrawColor

  </details>

  **C implementation:** [SDL_render.c:3388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3388)

  Source: [SDL_render.h:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1946) · [LMX adapter: image.lm2:44622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44622) · [SDL_render.h:1969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1969) · [LMX adapter: image.lm2:44622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44622)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4a78237babd3b9da).

  <a id="reading-method-capi_4a78237babd3b9da"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\SetRenderLogicalPresentation`](../../docs/core_catalog/bindings/image.lm2#L44717)

  Set a device-independent resolution and presentation mode for rendering.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetRenderLogicalPresentation`](../../docs/core_catalog/bindings/image.lm2#L44717):**

  ```lm2
  image.gpu\sdl\SetRenderLogicalPresentation(input_renderer input_w input_h input_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function sets the width and height of the logical rendering output.
  The renderer will act as if the current render target is always the
  requested dimensions, scaling to the actual resolution as necessary.

  This can be useful for games that expect a fixed size, but would like to
  scale the output to whatever is available, regardless of how a user resizes
  a window, or if the display is high DPI.

  Logical presentation can be used with both render target textures and the
  renderer's window; the state is unique to each render target, and this
  function sets the state for the current render target. It might be useful
  to draw to a texture that matches the window dimensions with logical
  presentation enabled, and then draw that texture across the entire window
  with logical presentation disabled. Be careful not to render both with
  logical presentation enabled, however, as this could produce
  double-letterboxing, etc.

  You can disable logical coordinates by setting the mode to
  SDL_LOGICAL_PRESENTATION_DISABLED, and in that case you get the full pixel
  resolution of the render target; it is safe to toggle logical presentation
  during the rendering of a frame: perhaps most of the rendering is done to
  specific dimensions but to make fonts look sharp, the app turns off logical
  presentation while drawing text, for example.

  You can convert coordinates in an event into rendering coordinates using
  SDL_ConvertEventToRenderCoordinates().

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ConvertEventToRenderCoordinates
  sa: SDL_GetRenderLogicalPresentation
  sa: SDL_GetRenderLogicalPresentationRect

  </details>

  **C implementation:** [SDL_render.c:2967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-2967)

  Source: [SDL_render.h:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1531) · [LMX adapter: image.lm2:44705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44705) · [SDL_render.h:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1576) · [LMX adapter: image.lm2:44705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44705)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_896f86f556f4a237).

  <a id="reading-method-capi_896f86f556f4a237"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\SetRenderScale`](../../docs/core_catalog/bindings/image.lm2#L44586)

  Set the drawing scale for rendering on the current target.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetRenderScale`](../../docs/core_catalog/bindings/image.lm2#L44586):**

  ```lm2
  image.gpu\sdl\SetRenderScale(input_renderer input_scaleX input_scaleY)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The drawing coordinates are scaled by the x/y scaling factors before they
  are used by the renderer. This allows resolution independent drawing with a
  single coordinate system.

  If this results in scaling or subpixel drawing by the rendering backend, it
  will be handled using the appropriate quality hints. For best results use
  integer scaling factors.

  Each render target has its own scale. This function sets the scale for the
  current render target.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetRenderScale

  </details>

  **C implementation:** [SDL_render.c:3331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3331)

  Source: [SDL_render.h:1873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1873) · [LMX adapter: image.lm2:44576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44576) · [SDL_render.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1899) · [LMX adapter: image.lm2:44576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44576)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c20c8f828c268127).

  <a id="reading-method-capi_c20c8f828c268127"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\SetRenderViewport`](../../docs/core_catalog/bindings/image.lm2#L45196)

  Set the drawing area for rendering on the current target.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetRenderViewport`](../../docs/core_catalog/bindings/image.lm2#L45196):**

  ```lm2
  image.gpu\sdl\SetRenderViewport(input_renderer input_rect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Drawing will clip to this area (separately from any clipping done with
  SDL_SetRenderClipRect), and the top left of the area will become coordinate
  (0, 0) for future drawing commands.

  The area's width and height must be >= 0.

  Each render target has its own viewport. This function sets the viewport
  for the current render target.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetRenderViewport
  sa: SDL_RenderViewportSet

  </details>

  **C implementation:** [SDL_render.c:3172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-3172)

  Source: [SDL_render.h:1721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1721) · [LMX adapter: image.lm2:45177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45177) · [SDL_render.h:1746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-1746) · [LMX adapter: image.lm2:45177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45177)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ac30ddd64f47122b).

  <a id="reading-method-capi_ac30ddd64f47122b"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\glBlendColor`](../../docs/core_catalog/bindings/image.lm2#L5060)

  **Call shape [`glBlendColor`](../../docs/core_catalog/bindings/image.lm2#L5060):**

  ```lm2
  image.gpu\sdl\glBlendColor(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl.h:2406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2406) · [LMX adapter: image.lm2:5052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5052) · [glBlendColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ceed88383f761a9).

  <a id="reading-method-capi_8ceed88383f761a9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendColorEXT`](../../docs/core_catalog/bindings/image.lm2#L6996)

  **Call shape [`glBlendColorEXT`](../../docs/core_catalog/bindings/image.lm2#L6996):**

  ```lm2
  image.gpu\sdl\glBlendColorEXT(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl_glext.h:6828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6828) · [LMX adapter: image.lm2:6988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6988) · [glBlendColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendColor.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1efeb7edc8ef1159).

  <a id="reading-method-capi_1efeb7edc8ef1159"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendColorxOES`](../../docs/core_catalog/bindings/image.lm2#L6483)

  **Call shape [`glBlendColorxOES`](../../docs/core_catalog/bindings/image.lm2#L6483):**

  ```lm2
  image.gpu\sdl\glBlendColorxOES(input_red input_green input_blue input_alpha)
  ```

  Source: [SDL_opengl_glext.h:5562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5562) · [LMX adapter: image.lm2:6471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6471) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0f70312c10aaa150).

  <a id="reading-method-capi_0f70312c10aaa150"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendEquation`](../../docs/core_catalog/bindings/image.lm2#L5801)

  **Call shape [`glBlendEquation`](../../docs/core_catalog/bindings/image.lm2#L5801):**

  ```lm2
  image.gpu\sdl\glBlendEquation(input_mode)
  ```

  Source: [SDL_opengl.h:2404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2404) · [LMX adapter: image.lm2:5787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5787) · [glBlendEquation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquation.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6268153d6e70d5be).

  <a id="reading-method-capi_6268153d6e70d5be"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendEquationEXT`](../../docs/core_catalog/bindings/image.lm2#L5743)

  **Call shape [`glBlendEquationEXT`](../../docs/core_catalog/bindings/image.lm2#L5743):**

  ```lm2
  image.gpu\sdl\glBlendEquationEXT(input_mode)
  ```

  Source: [SDL_opengl_glext.h:6866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6866) · [LMX adapter: image.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5727) · [glBlendEquation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquation.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb5cf5963902f6bd).

  <a id="reading-method-capi_fb5cf5963902f6bd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendEquationIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L30393)

  **Call shape [`glBlendEquationIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L30393):**

  ```lm2
  image.gpu\sdl\glBlendEquationIndexedAMD(input_buf input_mode)
  ```

  Source: [SDL_opengl_glext.h:5739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5739) · [LMX adapter: image.lm2:30384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30384) · [glBlendEquation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquation.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_af874ddcd9c9b40a).

  <a id="reading-method-capi_af874ddcd9c9b40a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendEquationSeparate`](../../docs/core_catalog/bindings/image.lm2#L5704)

  **Call shape [`glBlendEquationSeparate`](../../docs/core_catalog/bindings/image.lm2#L5704):**

  ```lm2
  image.gpu\sdl\glBlendEquationSeparate(input_modeRGB input_modeAlpha)
  ```

  Source: [SDL_opengl_glext.h:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1040) · [LMX adapter: image.lm2:5695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5695) · [glBlendEquationSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquationSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54fd33f750f3c638).

  <a id="reading-method-capi_54fd33f750f3c638"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendEquationSeparateEXT`](../../docs/core_catalog/bindings/image.lm2#L5713)

  **Call shape [`glBlendEquationSeparateEXT`](../../docs/core_catalog/bindings/image.lm2#L5713):**

  ```lm2
  image.gpu\sdl\glBlendEquationSeparateEXT(input_modeRGB input_modeAlpha)
  ```

  Source: [SDL_opengl_glext.h:6838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6838) · [LMX adapter: image.lm2:5695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5695) · [glBlendEquationSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquationSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92cb66ab91b4dc91).

  <a id="reading-method-capi_92cb66ab91b4dc91"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendEquationSeparateIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L30807)

  **Call shape [`glBlendEquationSeparateIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L30807):**

  ```lm2
  image.gpu\sdl\glBlendEquationSeparateIndexedAMD(input_buf input_modeRGB input_modeAlpha)
  ```

  Source: [SDL_opengl_glext.h:5740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5740) · [LMX adapter: image.lm2:30795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30795) · [glBlendEquationSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquationSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3bc0437933e068c0).

  <a id="reading-method-capi_3bc0437933e068c0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendEquationSeparatei`](../../docs/core_catalog/bindings/image.lm2#L30818)

  **Call shape [`glBlendEquationSeparatei`](../../docs/core_catalog/bindings/image.lm2#L30818):**

  ```lm2
  image.gpu\sdl\glBlendEquationSeparatei(input_buf input_modeRGB input_modeAlpha)
  ```

  Source: [SDL_opengl_glext.h:2057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2057) · [LMX adapter: image.lm2:30795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30795) · [glBlendEquationSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquationSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c2207c9a76255336).

  <a id="reading-method-capi_c2207c9a76255336"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendEquationSeparateiARB`](../../docs/core_catalog/bindings/image.lm2#L30829)

  **Call shape [`glBlendEquationSeparateiARB`](../../docs/core_catalog/bindings/image.lm2#L30829):**

  ```lm2
  image.gpu\sdl\glBlendEquationSeparateiARB(input_buf input_modeRGB input_modeAlpha)
  ```

  Source: [SDL_opengl_glext.h:3433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3433) · [LMX adapter: image.lm2:30795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30795) · [glBlendEquationSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquationSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0430d57996625b48).

  <a id="reading-method-capi_0430d57996625b48"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendEquationSeparateiEXT`](../../docs/core_catalog/bindings/image.lm2#L30845)

  **Call shape [`glBlendEquationSeparateiEXT`](../../docs/core_catalog/bindings/image.lm2#L30845):**

  ```lm2
  image.gpu\sdl\glBlendEquationSeparateiEXT(input_buf input_modeRGB input_modeAlpha)
  ```

  Source: [SDL_opengles2_gl2ext.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1367) · [LMX adapter: image.lm2:30833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30833) · [glBlendEquationSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquationSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c822fefd5c2d1409).

  <a id="reading-method-capi_c822fefd5c2d1409"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendEquationSeparateiOES`](../../docs/core_catalog/bindings/image.lm2#L30856)

  **Call shape [`glBlendEquationSeparateiOES`](../../docs/core_catalog/bindings/image.lm2#L30856):**

  ```lm2
  image.gpu\sdl\glBlendEquationSeparateiOES(input_buf input_modeRGB input_modeAlpha)
  ```

  Source: [SDL_opengles2_gl2ext.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-321) · [LMX adapter: image.lm2:30833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30833) · [glBlendEquationSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquationSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_426c9c8d7e6c5188).

  <a id="reading-method-capi_426c9c8d7e6c5188"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendEquationi`](../../docs/core_catalog/bindings/image.lm2#L30401)

  **Call shape [`glBlendEquationi`](../../docs/core_catalog/bindings/image.lm2#L30401):**

  ```lm2
  image.gpu\sdl\glBlendEquationi(input_buf input_mode)
  ```

  Source: [SDL_opengl_glext.h:2056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2056) · [LMX adapter: image.lm2:30384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30384) · [glBlendEquation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquation.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a11798d79c60cfe).

  <a id="reading-method-capi_3a11798d79c60cfe"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendEquationiARB`](../../docs/core_catalog/bindings/image.lm2#L30409)

  **Call shape [`glBlendEquationiARB`](../../docs/core_catalog/bindings/image.lm2#L30409):**

  ```lm2
  image.gpu\sdl\glBlendEquationiARB(input_buf input_mode)
  ```

  Source: [SDL_opengl_glext.h:3432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3432) · [LMX adapter: image.lm2:30384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30384) · [glBlendEquation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquation.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5b1a491f32f9a846).

  <a id="reading-method-capi_5b1a491f32f9a846"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendEquationiEXT`](../../docs/core_catalog/bindings/image.lm2#L30422)

  **Call shape [`glBlendEquationiEXT`](../../docs/core_catalog/bindings/image.lm2#L30422):**

  ```lm2
  image.gpu\sdl\glBlendEquationiEXT(input_buf input_mode)
  ```

  Source: [SDL_opengles2_gl2ext.h:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1366) · [LMX adapter: image.lm2:30413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30413) · [glBlendEquation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquation.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c22962e654b932f).

  <a id="reading-method-capi_6c22962e654b932f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendEquationiOES`](../../docs/core_catalog/bindings/image.lm2#L30430)

  **Call shape [`glBlendEquationiOES`](../../docs/core_catalog/bindings/image.lm2#L30430):**

  ```lm2
  image.gpu\sdl\glBlendEquationiOES(input_buf input_mode)
  ```

  Source: [SDL_opengles2_gl2ext.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-320) · [LMX adapter: image.lm2:30413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30413) · [glBlendEquation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquation.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_38c7258b148b481d).

  <a id="reading-method-capi_38c7258b148b481d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendFunc`](../../docs/core_catalog/bindings/image.lm2#L6034)

  **Call shape [`glBlendFunc`](../../docs/core_catalog/bindings/image.lm2#L6034):**

  ```lm2
  image.gpu\sdl\glBlendFunc(input_sfactor input_dfactor)
  ```

  Source: [SDL_opengl.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-799) · [LMX adapter: image.lm2:6023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6023) · [glBlendFunc.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFunc.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_346b3c72226689f1).

  <a id="reading-method-capi_346b3c72226689f1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendFuncIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L30873)

  **Call shape [`glBlendFuncIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L30873):**

  ```lm2
  image.gpu\sdl\glBlendFuncIndexedAMD(input_buf input_src input_dst)
  ```

  Source: [SDL_opengl_glext.h:5737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5737) · [LMX adapter: image.lm2:30860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30860) · [glBlendFunc.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFunc.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_896a6be266c82a7a).

  <a id="reading-method-capi_896a6be266c82a7a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendFuncSeparate`](../../docs/core_catalog/bindings/image.lm2#L5995)

  **Call shape [`glBlendFuncSeparate`](../../docs/core_catalog/bindings/image.lm2#L5995):**

  ```lm2
  image.gpu\sdl\glBlendFuncSeparate(input_sfactorRGB input_dfactorRGB input_sfactorAlpha input_dfactorAlpha)
  ```

  Source: [SDL_opengl_glext.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-713) · [LMX adapter: image.lm2:5983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5983) · [glBlendFuncSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFuncSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f8d7cf1599a7447).

  <a id="reading-method-capi_5f8d7cf1599a7447"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendFuncSeparateEXT`](../../docs/core_catalog/bindings/image.lm2#L6007)

  **Call shape [`glBlendFuncSeparateEXT`](../../docs/core_catalog/bindings/image.lm2#L6007):**

  ```lm2
  image.gpu\sdl\glBlendFuncSeparateEXT(input_sfactorRGB input_dfactorRGB input_sfactorAlpha input_dfactorAlpha)
  ```

  Source: [SDL_opengl_glext.h:6850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6850) · [LMX adapter: image.lm2:5983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5983) · [glBlendFuncSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFuncSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33de194b53b3ca33).

  <a id="reading-method-capi_33de194b53b3ca33"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendFuncSeparateINGR`](../../docs/core_catalog/bindings/image.lm2#L6019)

  **Call shape [`glBlendFuncSeparateINGR`](../../docs/core_catalog/bindings/image.lm2#L6019):**

  ```lm2
  image.gpu\sdl\glBlendFuncSeparateINGR(input_sfactorRGB input_dfactorRGB input_sfactorAlpha input_dfactorAlpha)
  ```

  Source: [SDL_opengl_glext.h:9535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9535) · [LMX adapter: image.lm2:5983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5983) · [glBlendFuncSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFuncSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e21a73fdb9a1bb37).

  <a id="reading-method-capi_e21a73fdb9a1bb37"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendFuncSeparateIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L30945)

  **Call shape [`glBlendFuncSeparateIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L30945):**

  ```lm2
  image.gpu\sdl\glBlendFuncSeparateIndexedAMD(input_buf input_srcRGB input_dstRGB input_srcAlpha input_dstAlpha)
  ```

  Source: [SDL_opengl_glext.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5738) · [LMX adapter: image.lm2:30931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30931) · [glBlendFuncSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFuncSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de77c0781eb433c7).

  <a id="reading-method-capi_de77c0781eb433c7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendFuncSeparatei`](../../docs/core_catalog/bindings/image.lm2#L30958)

  **Call shape [`glBlendFuncSeparatei`](../../docs/core_catalog/bindings/image.lm2#L30958):**

  ```lm2
  image.gpu\sdl\glBlendFuncSeparatei(input_buf input_srcRGB input_dstRGB input_srcAlpha input_dstAlpha)
  ```

  Source: [SDL_opengl_glext.h:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2059) · [LMX adapter: image.lm2:30931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30931) · [glBlendFuncSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFuncSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7df3cd110cbdde00).

  <a id="reading-method-capi_7df3cd110cbdde00"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendFuncSeparateiARB`](../../docs/core_catalog/bindings/image.lm2#L30971)

  **Call shape [`glBlendFuncSeparateiARB`](../../docs/core_catalog/bindings/image.lm2#L30971):**

  ```lm2
  image.gpu\sdl\glBlendFuncSeparateiARB(input_buf input_srcRGB input_dstRGB input_srcAlpha input_dstAlpha)
  ```

  Source: [SDL_opengl_glext.h:3435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3435) · [LMX adapter: image.lm2:30931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30931) · [glBlendFuncSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFuncSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09a8097d8471eb15).

  <a id="reading-method-capi_09a8097d8471eb15"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendFuncSeparateiEXT`](../../docs/core_catalog/bindings/image.lm2#L30989)

  **Call shape [`glBlendFuncSeparateiEXT`](../../docs/core_catalog/bindings/image.lm2#L30989):**

  ```lm2
  image.gpu\sdl\glBlendFuncSeparateiEXT(input_buf input_srcRGB input_dstRGB input_srcAlpha input_dstAlpha)
  ```

  Source: [SDL_opengles2_gl2ext.h:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1369) · [LMX adapter: image.lm2:30975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30975) · [glBlendFuncSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFuncSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c5712d2d4cccdbd).

  <a id="reading-method-capi_6c5712d2d4cccdbd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendFuncSeparateiOES`](../../docs/core_catalog/bindings/image.lm2#L31002)

  **Call shape [`glBlendFuncSeparateiOES`](../../docs/core_catalog/bindings/image.lm2#L31002):**

  ```lm2
  image.gpu\sdl\glBlendFuncSeparateiOES(input_buf input_srcRGB input_dstRGB input_srcAlpha input_dstAlpha)
  ```

  Source: [SDL_opengles2_gl2ext.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-323) · [LMX adapter: image.lm2:30975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30975) · [glBlendFuncSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFuncSeparate.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d0c3e6176d797e8).

  <a id="reading-method-capi_3d0c3e6176d797e8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendFunci`](../../docs/core_catalog/bindings/image.lm2#L30885)

  **Call shape [`glBlendFunci`](../../docs/core_catalog/bindings/image.lm2#L30885):**

  ```lm2
  image.gpu\sdl\glBlendFunci(input_buf input_src input_dst)
  ```

  Source: [SDL_opengl_glext.h:2058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2058) · [LMX adapter: image.lm2:30860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30860) · [glBlendFunc.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFunc.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19202b353762abb7).

  <a id="reading-method-capi_19202b353762abb7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendFunciARB`](../../docs/core_catalog/bindings/image.lm2#L30897)

  **Call shape [`glBlendFunciARB`](../../docs/core_catalog/bindings/image.lm2#L30897):**

  ```lm2
  image.gpu\sdl\glBlendFunciARB(input_buf input_src input_dst)
  ```

  Source: [SDL_opengl_glext.h:3434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3434) · [LMX adapter: image.lm2:30860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30860) · [glBlendFunc.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFunc.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4fbfd96527f746ed).

  <a id="reading-method-capi_4fbfd96527f746ed"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendFunciEXT`](../../docs/core_catalog/bindings/image.lm2#L30914)

  **Call shape [`glBlendFunciEXT`](../../docs/core_catalog/bindings/image.lm2#L30914):**

  ```lm2
  image.gpu\sdl\glBlendFunciEXT(input_buf input_src input_dst)
  ```

  Source: [SDL_opengles2_gl2ext.h:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1368) · [LMX adapter: image.lm2:30901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30901) · [glBlendFunc.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFunc.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea67082d7da57bf3).

  <a id="reading-method-capi_ea67082d7da57bf3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendFunciOES`](../../docs/core_catalog/bindings/image.lm2#L30926)

  **Call shape [`glBlendFunciOES`](../../docs/core_catalog/bindings/image.lm2#L30926):**

  ```lm2
  image.gpu\sdl\glBlendFunciOES(input_buf input_src input_dst)
  ```

  Source: [SDL_opengles2_gl2ext.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-322) · [LMX adapter: image.lm2:30901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30901) · [glBlendFunc.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFunc.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d8861b40ee7a66f).

  <a id="reading-method-capi_7d8861b40ee7a66f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L18220)

  **Call shape [`glBlendParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L18220):**

  ```lm2
  image.gpu\sdl\glBlendParameteriNV(input_pname input_value)
  ```

  Source: [SDL_opengl_glext.h:9968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9968) · [LMX adapter: image.lm2:18213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18213) · [gl.xml:8188](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8188)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7573478e9b14eee9).

  <a id="reading-method-capi_7573478e9b14eee9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawArrays`](../../docs/core_catalog/bindings/image.lm2#L19890)

  **Call shape [`glDrawArrays`](../../docs/core_catalog/bindings/image.lm2#L19890):**

  ```lm2
  image.gpu\sdl\glDrawArrays(input_mode input_first input_count)
  ```

  Source: [SDL_opengl.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1184) · [LMX adapter: image.lm2:19879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19879) · [glDrawArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawArrays.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_59286f5ba0257334).

  <a id="reading-method-capi_59286f5ba0257334"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L19868)

  **Call shape [`glDrawArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L19868):**

  ```lm2
  image.gpu\sdl\glDrawArraysEXT(input_mode input_first input_count)
  ```

  Source: [SDL_opengl_glext.h:9078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9078) · [LMX adapter: image.lm2:19857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19857) · [glDrawArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawArrays.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2909af86ef4da471).

  <a id="reading-method-capi_2909af86ef4da471"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawArraysInstanced`](../../docs/core_catalog/bindings/image.lm2#L19907)

  **Call shape [`glDrawArraysInstanced`](../../docs/core_catalog/bindings/image.lm2#L19907):**

  ```lm2
  image.gpu\sdl\glDrawArraysInstanced(input_mode input_first input_count input_instancecount)
  ```

  Source: [SDL_opengl_glext.h:1665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1665) · [LMX adapter: image.lm2:19895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19895) · [glDrawArraysInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawArraysInstanced.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_683f447b8e6815c8).

  <a id="reading-method-capi_683f447b8e6815c8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawArraysInstancedANGLE`](../../docs/core_catalog/bindings/image.lm2#L19939)

  **Call shape [`glDrawArraysInstancedANGLE`](../../docs/core_catalog/bindings/image.lm2#L19939):**

  ```lm2
  image.gpu\sdl\glDrawArraysInstancedANGLE(input_mode input_first input_count input_primcount)
  ```

  Source: [SDL_opengles2_gl2ext.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-895) · [LMX adapter: image.lm2:19927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19927) · [glDrawArraysInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawArraysInstanced.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ae501736908c655).

  <a id="reading-method-capi_5ae501736908c655"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawArraysInstancedARB`](../../docs/core_catalog/bindings/image.lm2#L19923)

  **Call shape [`glDrawArraysInstancedARB`](../../docs/core_catalog/bindings/image.lm2#L19923):**

  ```lm2
  image.gpu\sdl\glDrawArraysInstancedARB(input_mode input_first input_count input_primcount)
  ```

  Source: [SDL_opengl_glext.h:3452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3452) · [LMX adapter: image.lm2:19911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19911) · [glDrawArraysInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawArraysInstanced.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56b89758f7a37230).

  <a id="reading-method-capi_56b89758f7a37230"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawArraysInstancedBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L19998)

  **Call shape [`glDrawArraysInstancedBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L19998):**

  ```lm2
  image.gpu\sdl\glDrawArraysInstancedBaseInstance(input_mode input_first input_count input_instancecount input_baseinstance)
  ```

  Source: [SDL_opengl_glext.h:2448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2448) · [LMX adapter: image.lm2:19984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19984) · [glDrawArraysInstancedBaseInstance.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawArraysInstancedBaseInstance.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88ac860215b69535).

  <a id="reading-method-capi_88ac860215b69535"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawArraysInstancedBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L20016)

  **Call shape [`glDrawArraysInstancedBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L20016):**

  ```lm2
  image.gpu\sdl\glDrawArraysInstancedBaseInstanceEXT(input_mode input_first input_count input_instancecount input_baseinstance)
  ```

  Source: [SDL_opengles2_gl2ext.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1114) · [LMX adapter: image.lm2:20002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20002) · [glDrawArraysInstancedBaseInstance.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawArraysInstancedBaseInstance.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8ed13d1d824688c).

  <a id="reading-method-capi_d8ed13d1d824688c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawArraysInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L19979)

  **Call shape [`glDrawArraysInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L19979):**

  ```lm2
  image.gpu\sdl\glDrawArraysInstancedEXT(input_mode input_start input_count input_primcount)
  ```

  Source: [SDL_opengl_glext.h:7626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7626) · [LMX adapter: image.lm2:19967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19967) · [glDrawArraysInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawArraysInstanced.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e6c223ee4837229).

  <a id="reading-method-capi_6e6c223ee4837229"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawArraysInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L19949)

  **Call shape [`glDrawArraysInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L19949):**

  ```lm2
  image.gpu\sdl\glDrawArraysInstancedNV(input_mode input_first input_count input_primcount)
  ```

  Source: [SDL_opengles2_gl2ext.h:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2803) · [LMX adapter: image.lm2:19927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19927) · [glDrawArraysInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawArraysInstanced.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e6e9e43e345c370f).

  <a id="reading-method-capi_e6e9e43e345c370f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawCommandsAddressNV`](../../docs/core_catalog/bindings/image.lm2#L26010)

  **Call shape [`glDrawCommandsAddressNV`](../../docs/core_catalog/bindings/image.lm2#L26010):**

  ```lm2
  image.gpu\sdl\glDrawCommandsAddressNV(input_primitiveMode input_indirects input_sizes input_count)
  ```

  Source: [SDL_opengl_glext.h:10043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10043) · [LMX adapter: image.lm2:25998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25998) · [gl.xml:11301](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11301)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c0577a8a38b4c5c).

  <a id="reading-method-capi_5c0577a8a38b4c5c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L24328)

  **Call shape [`glDrawCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L24328):**

  ```lm2
  image.gpu\sdl\glDrawCommandsNV(input_primitiveMode input_buffer input_indirects input_sizes input_count)
  ```

  Source: [SDL_opengl_glext.h:10042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10042) · [LMX adapter: image.lm2:24314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24314) · [gl.xml:11308](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11308)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88756a650581d509).

  <a id="reading-method-capi_88756a650581d509"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawCommandsStatesAddressNV`](../../docs/core_catalog/bindings/image.lm2#L45760)

  **Call shape [`glDrawCommandsStatesAddressNV`](../../docs/core_catalog/bindings/image.lm2#L45760):**

  ```lm2
  image.gpu\sdl\glDrawCommandsStatesAddressNV(input_indirects input_sizes input_states input_fbos input_count)
  ```

  Source: [SDL_opengl_glext.h:10045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10045) · [LMX adapter: image.lm2:45747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45747) · [gl.xml:11316](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11316)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0640e5b34fe01cdb).

  <a id="reading-method-capi_0640e5b34fe01cdb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawCommandsStatesNV`](../../docs/core_catalog/bindings/image.lm2#L42651)

  **Call shape [`glDrawCommandsStatesNV`](../../docs/core_catalog/bindings/image.lm2#L42651):**

  ```lm2
  image.gpu\sdl\glDrawCommandsStatesNV(input_buffer input_indirects input_sizes input_states input_fbos input_count)
  ```

  Source: [SDL_opengl_glext.h:10044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10044) · [LMX adapter: image.lm2:42636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42636) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5d4b15066f8696ea).

  <a id="reading-method-capi_5d4b15066f8696ea"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L19875)

  **Call shape [`glDrawElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L19875):**

  ```lm2
  image.gpu\sdl\glDrawElementArrayAPPLE(input_mode input_first input_count)
  ```

  Source: [SDL_opengl_glext.h:6135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6135) · [LMX adapter: image.lm2:19857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19857) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_edb36c9ba16311c5).

  <a id="reading-method-capi_edb36c9ba16311c5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawElementArrayATI`](../../docs/core_catalog/bindings/image.lm2#L20686)

  **Call shape [`glDrawElementArrayATI`](../../docs/core_catalog/bindings/image.lm2#L20686):**

  ```lm2
  image.gpu\sdl\glDrawElementArrayATI(input_mode input_count)
  ```

  Source: [SDL_opengl_glext.h:6356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6356) · [LMX adapter: image.lm2:20679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20679) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b715c9453708b15).

  <a id="reading-method-capi_1b715c9453708b15"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawElements`](../../docs/core_catalog/bindings/image.lm2#L21476)

  **Call shape [`glDrawElements`](../../docs/core_catalog/bindings/image.lm2#L21476):**

  ```lm2
  image.gpu\sdl\glDrawElements(input_mode input_count input_type input_indices)
  ```

  Source: [SDL_opengl.h:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1186) · [LMX adapter: image.lm2:21461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21461) · [glDrawElements.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawElements.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0fdd31632ea2019b).

  <a id="reading-method-capi_0fdd31632ea2019b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawElementsInstanced`](../../docs/core_catalog/bindings/image.lm2#L21224)

  **Call shape [`glDrawElementsInstanced`](../../docs/core_catalog/bindings/image.lm2#L21224):**

  ```lm2
  image.gpu\sdl\glDrawElementsInstanced(input_mode input_count input_type input_indices input_instancecount)
  ```

  Source: [SDL_opengl_glext.h:1666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1666) · [LMX adapter: image.lm2:21207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21207) · [glDrawElementsInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawElementsInstanced.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9cdde73012f4dc4a).

  <a id="reading-method-capi_9cdde73012f4dc4a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawElementsInstancedANGLE`](../../docs/core_catalog/bindings/image.lm2#L21279)

  **Call shape [`glDrawElementsInstancedANGLE`](../../docs/core_catalog/bindings/image.lm2#L21279):**

  ```lm2
  image.gpu\sdl\glDrawElementsInstancedANGLE(input_mode input_count input_type input_indices input_primcount)
  ```

  Source: [SDL_opengles2_gl2ext.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-896) · [LMX adapter: image.lm2:21262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21262) · [glDrawElementsInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawElementsInstanced.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e69231e4acbbbd5).

  <a id="reading-method-capi_4e69231e4acbbbd5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawElementsInstancedARB`](../../docs/core_catalog/bindings/image.lm2#L21245)

  **Call shape [`glDrawElementsInstancedARB`](../../docs/core_catalog/bindings/image.lm2#L21245):**

  ```lm2
  image.gpu\sdl\glDrawElementsInstancedARB(input_mode input_count input_type input_indices input_primcount)
  ```

  Source: [SDL_opengl_glext.h:3453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3453) · [LMX adapter: image.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21228) · [glDrawElementsInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawElementsInstanced.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f62f49ef8018873a).

  <a id="reading-method-capi_f62f49ef8018873a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawElementsInstancedBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L21408)

  **Call shape [`glDrawElementsInstancedBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L21408):**

  ```lm2
  image.gpu\sdl\glDrawElementsInstancedBaseInstance(input_mode input_count input_type input_indices input_instancecount input_baseinstance)
  ```

  Source: [SDL_opengl_glext.h:2449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2449) · [LMX adapter: image.lm2:21389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21389) · [glDrawElementsInstancedBaseInstance.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawElementsInstancedBaseInstance.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_208e0bd28215c6f4).

  <a id="reading-method-capi_208e0bd28215c6f4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawElementsInstancedBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L21431)

  **Call shape [`glDrawElementsInstancedBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L21431):**

  ```lm2
  image.gpu\sdl\glDrawElementsInstancedBaseInstanceEXT(input_mode input_count input_type input_indices input_instancecount input_baseinstance)
  ```

  Source: [SDL_opengles2_gl2ext.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1115) · [LMX adapter: image.lm2:21412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21412) · [glDrawElementsInstancedBaseInstance.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawElementsInstancedBaseInstance.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d62194d4b9dde20a).

  <a id="reading-method-capi_d62194d4b9dde20a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawElementsInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L21258)

  **Call shape [`glDrawElementsInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L21258):**

  ```lm2
  image.gpu\sdl\glDrawElementsInstancedEXT(input_mode input_count input_type input_indices input_primcount)
  ```

  Source: [SDL_opengl_glext.h:7627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7627) · [LMX adapter: image.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21228) · [glDrawElementsInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawElementsInstanced.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d1515e2a0138870e).

  <a id="reading-method-capi_d1515e2a0138870e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawElementsInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L21292)

  **Call shape [`glDrawElementsInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L21292):**

  ```lm2
  image.gpu\sdl\glDrawElementsInstancedNV(input_mode input_count input_type input_indices input_primcount)
  ```

  Source: [SDL_opengles2_gl2ext.h:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-2804) · [LMX adapter: image.lm2:21262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21262) · [glDrawElementsInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawElementsInstanced.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ba896273987c2549).

  <a id="reading-method-capi_ba896273987c2549"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawMeshArraysSUN`](../../docs/core_catalog/bindings/image.lm2#L19963)

  **Call shape [`glDrawMeshArraysSUN`](../../docs/core_catalog/bindings/image.lm2#L19963):**

  ```lm2
  image.gpu\sdl\glDrawMeshArraysSUN(input_mode input_first input_count input_width)
  ```

  Source: [SDL_opengl_glext.h:13066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13066) · [LMX adapter: image.lm2:19953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19953) · [gl.xml:11496](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11496)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa247da8e66e3ea7).

  <a id="reading-method-capi_fa247da8e66e3ea7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawMeshTasksNV`](../../docs/core_catalog/bindings/image.lm2#L8889)

  **Call shape [`glDrawMeshTasksNV`](../../docs/core_catalog/bindings/image.lm2#L8889):**

  ```lm2
  image.gpu\sdl\glDrawMeshTasksNV(input_first input_count)
  ```

  Source: [SDL_opengl_glext.h:10749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10749) · [LMX adapter: image.lm2:8883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8883) · [gl.xml:11509](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11509)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_319b6e1aea083334).

  <a id="reading-method-capi_319b6e1aea083334"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawPixels`](../../docs/core_catalog/bindings/image.lm2#L28594)

  **Call shape [`glDrawPixels`](../../docs/core_catalog/bindings/image.lm2#L28594):**

  ```lm2
  image.gpu\sdl\glDrawPixels(input_width input_height input_format input_type input_pixels)
  ```

  Source: [SDL_opengl.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1259) · [LMX adapter: image.lm2:28576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28576) · [glDrawPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glDrawPixels.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95f5fefb570102de).

  <a id="reading-method-capi_95f5fefb570102de"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawRangeElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L23390)

  **Call shape [`glDrawRangeElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L23390):**

  ```lm2
  image.gpu\sdl\glDrawRangeElementArrayAPPLE(input_mode input_start input_end input_first input_count)
  ```

  Source: [SDL_opengl_glext.h:6136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6136) · [LMX adapter: image.lm2:23378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23378) · [gl.xml:11532](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11532)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5491c7ca60a35ebc).

  <a id="reading-method-capi_5491c7ca60a35ebc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawRangeElementArrayATI`](../../docs/core_catalog/bindings/image.lm2#L23486)

  **Call shape [`glDrawRangeElementArrayATI`](../../docs/core_catalog/bindings/image.lm2#L23486):**

  ```lm2
  image.gpu\sdl\glDrawRangeElementArrayATI(input_mode input_start input_end input_count)
  ```

  Source: [SDL_opengl_glext.h:6357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6357) · [LMX adapter: image.lm2:23476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23476) · [gl.xml:11540](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11540)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ad6e0502d831d7e).

  <a id="reading-method-capi_8ad6e0502d831d7e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawRangeElements`](../../docs/core_catalog/bindings/image.lm2#L23585)

  OpenGL 1.2

  **Call shape [`glDrawRangeElements`](../../docs/core_catalog/bindings/image.lm2#L23585):**

  ```lm2
  image.gpu\sdl\glDrawRangeElements(input_mode input_start input_end input_count input_type input_indices)
  ```

  Source: [SDL_opengl.h:2186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2186) · [LMX adapter: image.lm2:23566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23566) · [SDL_opengl.h:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2234) · [LMX adapter: image.lm2:23566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23566)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_009b928f4be1ca96).

  <a id="reading-method-capi_009b928f4be1ca96"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDrawRangeElementsEXT`](../../docs/core_catalog/bindings/image.lm2#L23509)

  **Call shape [`glDrawRangeElementsEXT`](../../docs/core_catalog/bindings/image.lm2#L23509):**

  ```lm2
  image.gpu\sdl\glDrawRangeElementsEXT(input_mode input_start input_end input_count input_type input_indices)
  ```

  Source: [SDL_opengl_glext.h:7637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7637) · [LMX adapter: image.lm2:23491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23491) · [glDrawRangeElements.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawRangeElements.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d73f4fd524a5762).

  <a id="reading-method-capi_1d73f4fd524a5762"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glEndList`](../../docs/core_catalog/bindings/image.lm2#L46199)

  **Call shape [`glEndList`](../../docs/core_catalog/bindings/image.lm2#L46199):**

  ```lm2
  image.gpu\sdl\glEndList()
  ```

  Source: [SDL_opengl.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-954) · [LMX adapter: image.lm2:46189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46189)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2b446bb25dd0c917).

  <a id="reading-method-capi_2b446bb25dd0c917"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glEndTilingQCOM`](../../docs/core_catalog/bindings/image.lm2#L4769)

  **Call shape [`glEndTilingQCOM`](../../docs/core_catalog/bindings/image.lm2#L4769):**

  ```lm2
  image.gpu\sdl\glEndTilingQCOM(input_preserveMask)
  ```

  Source: [SDL_opengles2_gl2ext.h:4015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-4015) · [LMX adapter: image.lm2:4764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4764) · [gl.xml:11909](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11909)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4862f162b739d8b7).

  <a id="reading-method-capi_4862f162b739d8b7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glListDrawCommandsStatesClientNV`](../../docs/core_catalog/bindings/image.lm2#L41783)

  **Call shape [`glListDrawCommandsStatesClientNV`](../../docs/core_catalog/bindings/image.lm2#L41783):**

  ```lm2
  image.gpu\sdl\glListDrawCommandsStatesClientNV(input_list input_segment input_indirects input_sizes input_states input_fbos input_count)
  ```

  Source: [SDL_opengl_glext.h:10049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10049) · [LMX adapter: image.lm2:41767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41767) · [gl.xml:17302](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17302)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9765c609d9235860).

  <a id="reading-method-capi_9765c609d9235860"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawArrays`](../../docs/core_catalog/bindings/image.lm2#L25683)

  **Call shape [`glMultiDrawArrays`](../../docs/core_catalog/bindings/image.lm2#L25683):**

  ```lm2
  image.gpu\sdl\glMultiDrawArrays(input_mode input_first input_count input_drawcount)
  ```

  Source: [SDL_opengl_glext.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-714) · [LMX adapter: image.lm2:25670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25670) · [glMultiDrawArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawArrays.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a41d9c7988207cbd).

  <a id="reading-method-capi_a41d9c7988207cbd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L25700)

  **Call shape [`glMultiDrawArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L25700):**

  ```lm2
  image.gpu\sdl\glMultiDrawArraysEXT(input_mode input_first input_count input_primcount)
  ```

  Source: [SDL_opengl_glext.h:8133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8133) · [LMX adapter: image.lm2:25687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25687) · [glMultiDrawArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawArrays.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_45bbfe82752b0646).

  <a id="reading-method-capi_45bbfe82752b0646"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L25708)

  **Call shape [`glMultiDrawElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L25708):**

  ```lm2
  image.gpu\sdl\glMultiDrawElementArrayAPPLE(input_mode input_first input_count input_primcount)
  ```

  Source: [SDL_opengl_glext.h:6137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6137) · [LMX adapter: image.lm2:25687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25687) · [gl.xml:18134](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18134)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ceb4c45fa517bdb4).

  <a id="reading-method-capi_ceb4c45fa517bdb4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawElements`](../../docs/core_catalog/bindings/image.lm2#L25843)

  **Call shape [`glMultiDrawElements`](../../docs/core_catalog/bindings/image.lm2#L25843):**

  ```lm2
  image.gpu\sdl\glMultiDrawElements(input_mode input_count input_type input_indices input_drawcount)
  ```

  Source: [SDL_opengl_glext.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-715) · [LMX adapter: image.lm2:25826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25826) · [glMultiDrawElements.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElements.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9a4e5eedb2ec478f).

  <a id="reading-method-capi_9a4e5eedb2ec478f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawElementsEXT`](../../docs/core_catalog/bindings/image.lm2#L25864)

  **Call shape [`glMultiDrawElementsEXT`](../../docs/core_catalog/bindings/image.lm2#L25864):**

  ```lm2
  image.gpu\sdl\glMultiDrawElementsEXT(input_mode input_count input_type input_indices input_primcount)
  ```

  Source: [SDL_opengl_glext.h:8134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8134) · [LMX adapter: image.lm2:25847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-25847) · [glMultiDrawElements.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElements.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8565a185ef6fc258).

  <a id="reading-method-capi_8565a185ef6fc258"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiDrawRangeElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L23856)

  **Call shape [`glMultiDrawRangeElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L23856):**

  ```lm2
  image.gpu\sdl\glMultiDrawRangeElementArrayAPPLE(input_mode input_start input_end input_first input_count input_primcount)
  ```

  Source: [SDL_opengl_glext.h:6138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6138) · [LMX adapter: image.lm2:23842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23842) · [gl.xml:18267](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18267)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4cc0158027edc4b7).

  <a id="reading-method-capi_4cc0158027edc4b7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiModeDrawArraysIBM`](../../docs/core_catalog/bindings/image.lm2#L45690)

  **Call shape [`glMultiModeDrawArraysIBM`](../../docs/core_catalog/bindings/image.lm2#L45690):**

  ```lm2
  image.gpu\sdl\glMultiModeDrawArraysIBM(input_mode input_first input_count input_primcount input_modestride)
  ```

  Source: [SDL_opengl_glext.h:9468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9468) · [LMX adapter: image.lm2:45677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45677) · [gl.xml:18276](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18276)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_12d1d83aa3c9d67c).

  <a id="reading-method-capi_12d1d83aa3c9d67c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMultiModeDrawElementsIBM`](../../docs/core_catalog/bindings/image.lm2#L45710)

  **Call shape [`glMultiModeDrawElementsIBM`](../../docs/core_catalog/bindings/image.lm2#L45710):**

  ```lm2
  image.gpu\sdl\glMultiModeDrawElementsIBM(input_mode input_count input_type input_indices input_primcount input_modestride)
  ```

  Source: [SDL_opengl_glext.h:9469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9469) · [LMX adapter: image.lm2:45695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45695) · [gl.xml:18284](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18284)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_614759353eccd1ec).

  <a id="reading-method-capi_614759353eccd1ec"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPointSize`](../../docs/core_catalog/bindings/image.lm2#L7143)

  **Call shape [`glPointSize`](../../docs/core_catalog/bindings/image.lm2#L7143):**

  ```lm2
  image.gpu\sdl\glPointSize(input_size)
  ```

  Source: [SDL_opengl.h:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-807) · [LMX adapter: image.lm2:7138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7138) · [glPointSize.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointSize.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6a42775013c7db1).

  <a id="reading-method-capi_a6a42775013c7db1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPointSizexOES`](../../docs/core_catalog/bindings/image.lm2#L6544)

  **Call shape [`glPointSizexOES`](../../docs/core_catalog/bindings/image.lm2#L6544):**

  ```lm2
  image.gpu\sdl\glPointSizexOES(input_size)
  ```

  Source: [SDL_opengl_glext.h:5551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5551) · [LMX adapter: image.lm2:6539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6539) · [gl.xml:20457](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20457)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b679549703364d4).

  <a id="reading-method-capi_9b679549703364d4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRenderGpuMaskNV`](../../docs/core_catalog/bindings/image.lm2#L4734)

  **Call shape [`glRenderGpuMaskNV`](../../docs/core_catalog/bindings/image.lm2#L4734):**

  ```lm2
  image.gpu\sdl\glRenderGpuMaskNV(input_mask)
  ```

  Source: [SDL_opengl_glext.h:10447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10447) · [LMX adapter: image.lm2:4709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4709) · [gl.xml:22505](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22505)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9511d0edd8ff9a0c).

  <a id="reading-method-capi_9511d0edd8ff9a0c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\scb_draw`](../../docs/core_catalog/bindings/image.lm2#L55163)

  record draw command

  **Call shape [`scb_draw`](../../docs/core_catalog/bindings/image.lm2#L55163):**

  ```lm2
  image.gpu\sokol\scb_draw(input_cb input_base_element input_num_elements input_num_instances)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1395) · [LMX adapter: image.lm2:55154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55154)

  Source: [sokol_cmdbuf.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-431) · [LMX adapter: image.lm2:55154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55154) · [sokol_cmdbuf.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-432) · [LMX adapter: image.lm2:55154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55154)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f90d8b9bff619402).

  <a id="reading-method-capi_f90d8b9bff619402"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\scb_draw_ex`](../../docs/core_catalog/bindings/image.lm2#L55192)

  record draw-ex command

  **Call shape [`scb_draw_ex`](../../docs/core_catalog/bindings/image.lm2#L55192):**

  ```lm2
  image.gpu\sokol\scb_draw_ex(input_cb input_base_element input_num_elements input_num_instances input_base_vertex input_base_instance)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1405) · [LMX adapter: image.lm2:55181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55181)

  Source: [sokol_cmdbuf.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-433) · [LMX adapter: image.lm2:55181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55181) · [sokol_cmdbuf.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-434) · [LMX adapter: image.lm2:55181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55181)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a199630b026537eb).

  <a id="reading-method-capi_a199630b026537eb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glEnd`](../../docs/core_catalog/bindings/image.lm2#L46194)

  **Call shape [`glEnd`](../../docs/core_catalog/bindings/image.lm2#L46194):**

  ```lm2
  image.gpu\sdl\glEnd()
  ```

  Source: [SDL_opengl.h:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-970) · [LMX adapter: image.lm2:46189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46189)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6820990c5491039b).

  <a id="reading-method-capi_6820990c5491039b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-drawing-state"></a>
### Command settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ustride`, `vstride`, `packed` | For GetMapControlPointsNV, output control-point strides in bytes and dense ordering selected by packed. |
| `cb`, `listener` | Command buffer and commit-completion listener. |
| `x`, `y`, `x1`, `x2`, `y1`, `y2`, `width`, `height`, `origin_top_left` | Rectangle coordinates/dimensions and coordinate-origin placement. |
| `path`, `firstPathName`, `paths`, `pathBase`, `pathNameType`, `pathListMode`, `numPaths` | Path or path list, name representation, base offset and path count. |
| `commands`, `coords`, `points`, `type` | Path commands/coordinates, component representation or packed value. |
| `numSegments`, `startSegment`, `segments`, `dashArray`, `n`, `range`, `list`, `lists`, `base` | Path-segment range, dash array, or display-list array and count/base. |
| `metricQueryMask`, `metrics`, `stride`, `returnedSpacing`, `advanceScale`, `kerningScale`, `transformType` | Glyph-metric mask, strided output metrics and output spacing; factors scale advance and kerning. |
| `target`, `pname`, `param`, `params`, `value`, `mask`, `index`, `color`, `mode`, `factor`, `units`, `v1`, `v2` | Selected command/path property and value; masks/color control drawing, while u/v parameters describe an evaluator grid. |

- [`image.gpu\glCallCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L9181)

  **Call shape [`glCallCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L9181):**

  ```lm2
  image.gpu\sdl\glCallCommandListNV(input_list)
  ```

  Source: [SDL_opengl_glext.h:10052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10052) · [LMX adapter: image.lm2:9176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9176) · [gl.xml:8387](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8387)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7cd1a92a1f72d563).

  <a id="reading-method-capi_7cd1a92a1f72d563"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCallList`](../../docs/core_catalog/bindings/image.lm2#L9195)

  **Call shape [`glCallList`](../../docs/core_catalog/bindings/image.lm2#L9195):**

  ```lm2
  image.gpu\sdl\glCallList(input_list)
  ```

  Source: [SDL_opengl.h:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-956) · [LMX adapter: image.lm2:9190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9190) · [glCallList.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCallList.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e0a00d93def57617).

  <a id="reading-method-capi_e0a00d93def57617"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCallLists`](../../docs/core_catalog/bindings/image.lm2#L28571)

  **Call shape [`glCallLists`](../../docs/core_catalog/bindings/image.lm2#L28571):**

  ```lm2
  image.gpu\sdl\glCallLists(input_n input_type input_lists)
  ```

  Source: [SDL_opengl.h:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-958) · [LMX adapter: image.lm2:28560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28560) · [glCallLists.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCallLists.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d13ebff04b0c870e).

  <a id="reading-method-capi_d13ebff04b0c870e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCommandListSegmentsNV`](../../docs/core_catalog/bindings/image.lm2#L9153)

  **Call shape [`glCommandListSegmentsNV`](../../docs/core_catalog/bindings/image.lm2#L9153):**

  ```lm2
  image.gpu\sdl\glCommandListSegmentsNV(input_list input_segments)
  ```

  Source: [SDL_opengl_glext.h:10050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10050) · [LMX adapter: image.lm2:9147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9147) · [gl.xml:9381](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9381)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6706165f9d758658).

  <a id="reading-method-capi_6706165f9d758658"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCompileCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L9186)

  **Call shape [`glCompileCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L9186):**

  ```lm2
  image.gpu\sdl\glCompileCommandListNV(input_list)
  ```

  Source: [SDL_opengl_glext.h:10051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10051) · [LMX adapter: image.lm2:9176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9176) · [gl.xml:9386](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9386)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8717f0a7867dacf0).

  <a id="reading-method-capi_8717f0a7867dacf0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCreateCommandListsNV`](../../docs/core_catalog/bindings/image.lm2#L28967)

  **Call shape [`glCreateCommandListsNV`](../../docs/core_catalog/bindings/image.lm2#L28967):**

  ```lm2
  image.gpu\sdl\glCreateCommandListsNV(input_n input_lists)
  ```

  Source: [SDL_opengl_glext.h:10046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10046) · [LMX adapter: image.lm2:28960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28960) · [gl.xml:10440](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10440)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d48808fcc9c1ff1b).

  <a id="reading-method-capi_d48808fcc9c1ff1b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteCommandListsNV`](../../docs/core_catalog/bindings/image.lm2#L29417)

  **Call shape [`glDeleteCommandListsNV`](../../docs/core_catalog/bindings/image.lm2#L29417):**

  ```lm2
  image.gpu\sdl\glDeleteCommandListsNV(input_n input_lists)
  ```

  Source: [SDL_opengl_glext.h:10047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10047) · [LMX adapter: image.lm2:29410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29410) · [gl.xml:10726](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10726)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_98e90789cc6597bd).

  <a id="reading-method-capi_98e90789cc6597bd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteLists`](../../docs/core_catalog/bindings/image.lm2#L38698)

  **Call shape [`glDeleteLists`](../../docs/core_catalog/bindings/image.lm2#L38698):**

  ```lm2
  image.gpu\sdl\glDeleteLists(input_list input_range)
  ```

  Source: [SDL_opengl.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-948) · [LMX adapter: image.lm2:38691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38691) · [glDeleteLists.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glDeleteLists.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03b0a0cff6164f1d).

  <a id="reading-method-capi_03b0a0cff6164f1d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenLists`](../../docs/core_catalog/bindings/image.lm2#L8436)

  **Call shape [`glGenLists`](../../docs/core_catalog/bindings/image.lm2#L8436):**

  ```lm2
  image.gpu\sdl\glGenLists(input_range)
  ```

  Source: [SDL_opengl.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-950) · [LMX adapter: image.lm2:8431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8431) · [glGenLists.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGenLists.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b7618430520505f).

  <a id="reading-method-capi_9b7618430520505f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetListParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L33641)

  **Call shape [`glGetListParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L33641):**

  ```lm2
  image.gpu\sdl\glGetListParameterfvSGIX(input_list input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12784) · [LMX adapter: image.lm2:33632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33632) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11b3749857569e28).

  <a id="reading-method-capi_11b3749857569e28"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetListParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L33940)

  **Call shape [`glGetListParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L33940):**

  ```lm2
  image.gpu\sdl\glGetListParameterivSGIX(input_list input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12785) · [LMX adapter: image.lm2:33931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33931) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a5eaca6f8dbf5646).

  <a id="reading-method-capi_a5eaca6f8dbf5646"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMapControlPointsNV`](../../docs/core_catalog/bindings/image.lm2#L22727)

  **Call shape [`glGetMapControlPointsNV`](../../docs/core_catalog/bindings/image.lm2#L22727):**

  ```lm2
  image.gpu\sdl\glGetMapControlPointsNV(input_target input_index input_type input_ustride input_vstride input_packed input_points)
  ```

  Source: [SDL_opengl_glext.h:10228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10228) · [LMX adapter: image.lm2:22710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22710) · [gl.xml:14090](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14090)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8cd759fafef03681).

  <a id="reading-method-capi_8cd759fafef03681"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPathColorGenfvNV`](../../docs/core_catalog/bindings/image.lm2#L16033)

  **Call shape [`glGetPathColorGenfvNV`](../../docs/core_catalog/bindings/image.lm2#L16033):**

  ```lm2
  image.gpu\sdl\glGetPathColorGenfvNV(input_color input_pname input_value)
  ```

  Source: [SDL_opengl_glext.h:11107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11107) · [LMX adapter: image.lm2:16025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16025) · [gl.xml:14575](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14575)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d67e4951bfdf2330).

  <a id="reading-method-capi_d67e4951bfdf2330"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPathColorGenivNV`](../../docs/core_catalog/bindings/image.lm2#L16329)

  **Call shape [`glGetPathColorGenivNV`](../../docs/core_catalog/bindings/image.lm2#L16329):**

  ```lm2
  image.gpu\sdl\glGetPathColorGenivNV(input_color input_pname input_value)
  ```

  Source: [SDL_opengl_glext.h:11106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11106) · [LMX adapter: image.lm2:16321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16321) · [gl.xml:14581](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14581)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2302aa31e21c54e6).

  <a id="reading-method-capi_2302aa31e21c54e6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPathCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L41949)

  **Call shape [`glGetPathCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L41949):**

  ```lm2
  image.gpu\sdl\glGetPathCommandsNV(input_path input_commands)
  ```

  Source: [SDL_opengl_glext.h:11078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11078) · [LMX adapter: image.lm2:41942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41942) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_885fa58adbda5f2e).

  <a id="reading-method-capi_885fa58adbda5f2e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPathCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L41909)

  **Call shape [`glGetPathCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L41909):**

  ```lm2
  image.gpu\sdl\glGetPathCoordsNV(input_path input_coords)
  ```

  Source: [SDL_opengl_glext.h:11079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11079) · [LMX adapter: image.lm2:41902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41902) · [gl.xml:14592](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14592)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef7914f836be3fce).

  <a id="reading-method-capi_ef7914f836be3fce"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPathDashArrayNV`](../../docs/core_catalog/bindings/image.lm2#L41920)

  **Call shape [`glGetPathDashArrayNV`](../../docs/core_catalog/bindings/image.lm2#L41920):**

  ```lm2
  image.gpu\sdl\glGetPathDashArrayNV(input_path input_dashArray)
  ```

  Source: [SDL_opengl_glext.h:11080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11080) · [LMX adapter: image.lm2:41913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41913) · [gl.xml:14597](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14597)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7172ab2cace5149e).

  <a id="reading-method-capi_7172ab2cace5149e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPathLengthNV`](../../docs/core_catalog/bindings/image.lm2#L38997)

  **Call shape [`glGetPathLengthNV`](../../docs/core_catalog/bindings/image.lm2#L38997):**

  ```lm2
  image.gpu\sdl\glGetPathLengthNV(input_path input_startSegment input_numSegments)
  ```

  Source: [SDL_opengl_glext.h:11086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11086) · [LMX adapter: image.lm2:38989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38989) · [gl.xml:14602](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14602)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e07a8045d780ed4d).

  <a id="reading-method-capi_e07a8045d780ed4d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPathMetricRangeNV`](../../docs/core_catalog/bindings/image.lm2#L12128)

  **Call shape [`glGetPathMetricRangeNV`](../../docs/core_catalog/bindings/image.lm2#L12128):**

  ```lm2
  image.gpu\sdl\glGetPathMetricRangeNV(input_metricQueryMask input_firstPathName input_numPaths input_stride input_metrics)
  ```

  Source: [SDL_opengl_glext.h:11082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11082) · [LMX adapter: image.lm2:12116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12116) · [gl.xml:14608](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14608)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa6dc8af4bef0607).

  <a id="reading-method-capi_aa6dc8af4bef0607"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPathMetricsNV`](../../docs/core_catalog/bindings/image.lm2#L12084)

  **Call shape [`glGetPathMetricsNV`](../../docs/core_catalog/bindings/image.lm2#L12084):**

  ```lm2
  image.gpu\sdl\glGetPathMetricsNV(input_metricQueryMask input_numPaths input_pathNameType input_paths input_pathBase input_stride input_metrics)
  ```

  Source: [SDL_opengl_glext.h:11081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11081) · [LMX adapter: image.lm2:12067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12067) · [gl.xml:14616](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14616)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1fbfc4dc295db64f).

  <a id="reading-method-capi_1fbfc4dc295db64f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPathParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L33654)

  **Call shape [`glGetPathParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L33654):**

  ```lm2
  image.gpu\sdl\glGetPathParameterfvNV(input_path input_pname input_value)
  ```

  Source: [SDL_opengl_glext.h:11077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11077) · [LMX adapter: image.lm2:33645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33645) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3032c23dd446a848).

  <a id="reading-method-capi_3032c23dd446a848"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPathParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L33966)

  **Call shape [`glGetPathParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L33966):**

  ```lm2
  image.gpu\sdl\glGetPathParameterivNV(input_path input_pname input_value)
  ```

  Source: [SDL_opengl_glext.h:11076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11076) · [LMX adapter: image.lm2:33957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33957) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dbff78785901b84d).

  <a id="reading-method-capi_dbff78785901b84d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPathSpacingNV`](../../docs/core_catalog/bindings/image.lm2#L21456)

  **Call shape [`glGetPathSpacingNV`](../../docs/core_catalog/bindings/image.lm2#L21456):**

  ```lm2
  image.gpu\sdl\glGetPathSpacingNV(input_pathListMode input_numPaths input_pathNameType input_paths input_pathBase input_advanceScale input_kerningScale input_transformType input_returnedSpacing)
  ```

  Source: [SDL_opengl_glext.h:11083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11083) · [LMX adapter: image.lm2:21436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21436) · [gl.xml:14638](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14638)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5dd04fb17e791df3).

  <a id="reading-method-capi_5dd04fb17e791df3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L9162)

  **Call shape [`glIsCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L9162):**

  ```lm2
  image.gpu\sdl\glIsCommandListNV(input_list)
  ```

  Source: [SDL_opengl_glext.h:10048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10048) · [LMX adapter: image.lm2:9157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9157) · [gl.xml:16880](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16880)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5642a942b52ddadf).

  <a id="reading-method-capi_5642a942b52ddadf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsList`](../../docs/core_catalog/bindings/image.lm2#L9172)

  Display Lists

  **Call shape [`glIsList`](../../docs/core_catalog/bindings/image.lm2#L9172):**

  ```lm2
  image.gpu\sdl\glIsList(input_list)
  ```

  Source: [SDL_opengl.h:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-942) · [LMX adapter: image.lm2:9166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9166) · [SDL_opengl.h:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-946) · [LMX adapter: image.lm2:9166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9166)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a2cbf4a8ba4ba37).

  <a id="reading-method-capi_7a2cbf4a8ba4ba37"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsPathNV`](../../docs/core_catalog/bindings/image.lm2#L9309)

  **Call shape [`glIsPathNV`](../../docs/core_catalog/bindings/image.lm2#L9309):**

  ```lm2
  image.gpu\sdl\glIsPathNV(input_path)
  ```

  Source: [SDL_opengl_glext.h:11048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11048) · [LMX adapter: image.lm2:9304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9304)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8affa66f7a91493a).

  <a id="reading-method-capi_8affa66f7a91493a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsPointInFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L40855)

  **Call shape [`glIsPointInFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L40855):**

  ```lm2
  image.gpu\sdl\glIsPointInFillPathNV(input_path input_mask input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:11084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11084) · [LMX adapter: image.lm2:40846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40846) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c2156234959e6e70).

  <a id="reading-method-capi_c2156234959e6e70"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsPointInStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L35068)

  **Call shape [`glIsPointInStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L35068):**

  ```lm2
  image.gpu\sdl\glIsPointInStrokePathNV(input_path input_x input_y)
  ```

  Source: [SDL_opengl_glext.h:11085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11085) · [LMX adapter: image.lm2:35060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35060) · [gl.xml:16993](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16993)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21d4ac4179e1404e).

  <a id="reading-method-capi_21d4ac4179e1404e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glListBase`](../../docs/core_catalog/bindings/image.lm2#L8704)

  **Call shape [`glListBase`](../../docs/core_catalog/bindings/image.lm2#L8704):**

  ```lm2
  image.gpu\sdl\glListBase(input_base)
  ```

  Source: [SDL_opengl.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-961) · [LMX adapter: image.lm2:8698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8698) · [glListBase.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glListBase.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5574862756bd1c14).

  <a id="reading-method-capi_5574862756bd1c14"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glListParameterfSGIX`](../../docs/core_catalog/bindings/image.lm2#L31414)

  **Call shape [`glListParameterfSGIX`](../../docs/core_catalog/bindings/image.lm2#L31414):**

  ```lm2
  image.gpu\sdl\glListParameterfSGIX(input_list input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:12786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12786) · [LMX adapter: image.lm2:31405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31405) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_508dddba2c6813a3).

  <a id="reading-method-capi_508dddba2c6813a3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glListParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L34626)

  **Call shape [`glListParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L34626):**

  ```lm2
  image.gpu\sdl\glListParameterfvSGIX(input_list input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12787) · [LMX adapter: image.lm2:34617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34617) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f0e0f33bbc36b6f8).

  <a id="reading-method-capi_f0e0f33bbc36b6f8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glListParameteriSGIX`](../../docs/core_catalog/bindings/image.lm2#L31507)

  **Call shape [`glListParameteriSGIX`](../../docs/core_catalog/bindings/image.lm2#L31507):**

  ```lm2
  image.gpu\sdl\glListParameteriSGIX(input_list input_pname input_param)
  ```

  Source: [SDL_opengl_glext.h:12788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12788) · [LMX adapter: image.lm2:31498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31498) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2e69f55f7ee68a66).

  <a id="reading-method-capi_2e69f55f7ee68a66"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glListParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L34688)

  **Call shape [`glListParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L34688):**

  ```lm2
  image.gpu\sdl\glListParameterivSGIX(input_list input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:12789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12789) · [LMX adapter: image.lm2:34679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34679) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d10eaf7c812af1bf).

  <a id="reading-method-capi_d10eaf7c812af1bf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glNewList`](../../docs/core_catalog/bindings/image.lm2#L30623)

  **Call shape [`glNewList`](../../docs/core_catalog/bindings/image.lm2#L30623):**

  ```lm2
  image.gpu\sdl\glNewList(input_list input_mode)
  ```

  Source: [SDL_opengl.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-952) · [LMX adapter: image.lm2:30616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30616) · [glNewList.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNewList.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_397eba0a797425c0).

  <a id="reading-method-capi_397eba0a797425c0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPathStencilDepthOffsetNV`](../../docs/core_catalog/bindings/image.lm2#L6824)

  **Call shape [`glPathStencilDepthOffsetNV`](../../docs/core_catalog/bindings/image.lm2#L6824):**

  ```lm2
  image.gpu\sdl\glPathStencilDepthOffsetNV(input_factor input_units)
  ```

  Source: [SDL_opengl_glext.h:11066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11066) · [LMX adapter: image.lm2:6818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6818) · [gl.xml:20152](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20152)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d2f896635a20791).

  <a id="reading-method-capi_7d2f896635a20791"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRectd`](../../docs/core_catalog/bindings/image.lm2#L5319)

  **Call shape [`glRectd`](../../docs/core_catalog/bindings/image.lm2#L5319):**

  ```lm2
  image.gpu\sdl\glRectd(input_x1 input_y1 input_x2 input_y2)
  ```

  Source: [SDL_opengl.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1147) · [LMX adapter: image.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5311) · [glRect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRect.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_22a5591aae4fcc0e).

  <a id="reading-method-capi_22a5591aae4fcc0e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRectdv`](../../docs/core_catalog/bindings/image.lm2#L46970)

  **Call shape [`glRectdv`](../../docs/core_catalog/bindings/image.lm2#L46970):**

  ```lm2
  image.gpu\sdl\glRectdv(input_v1 input_v2)
  ```

  Source: [SDL_opengl.h:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1153) · [LMX adapter: image.lm2:46964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46964) · [glRect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRect.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3ec3f2b09da3cc6).

  <a id="reading-method-capi_b3ec3f2b09da3cc6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRectf`](../../docs/core_catalog/bindings/image.lm2#L7326)

  **Call shape [`glRectf`](../../docs/core_catalog/bindings/image.lm2#L7326):**

  ```lm2
  image.gpu\sdl\glRectf(input_x1 input_y1 input_x2 input_y2)
  ```

  Source: [SDL_opengl.h:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1148) · [LMX adapter: image.lm2:7318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7318) · [glRect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRect.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_376a08a2f0d040cc).

  <a id="reading-method-capi_376a08a2f0d040cc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRectfv`](../../docs/core_catalog/bindings/image.lm2#L47423)

  **Call shape [`glRectfv`](../../docs/core_catalog/bindings/image.lm2#L47423):**

  ```lm2
  image.gpu\sdl\glRectfv(input_v1 input_v2)
  ```

  Source: [SDL_opengl.h:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1154) · [LMX adapter: image.lm2:47417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47417) · [glRect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRect.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_073f02f87062c824).

  <a id="reading-method-capi_073f02f87062c824"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRecti`](../../docs/core_catalog/bindings/image.lm2#L7990)

  **Call shape [`glRecti`](../../docs/core_catalog/bindings/image.lm2#L7990):**

  ```lm2
  image.gpu\sdl\glRecti(input_x1 input_y1 input_x2 input_y2)
  ```

  Source: [SDL_opengl.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1149) · [LMX adapter: image.lm2:7982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-7982) · [glRect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRect.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c23b14e1a6ec6b1).

  <a id="reading-method-capi_6c23b14e1a6ec6b1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRectiv`](../../docs/core_catalog/bindings/image.lm2#L47678)

  **Call shape [`glRectiv`](../../docs/core_catalog/bindings/image.lm2#L47678):**

  ```lm2
  image.gpu\sdl\glRectiv(input_v1 input_v2)
  ```

  Source: [SDL_opengl.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1155) · [LMX adapter: image.lm2:47672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47672) · [glRect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRect.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b05d5aa99566c1b).

  <a id="reading-method-capi_9b05d5aa99566c1b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRects`](../../docs/core_catalog/bindings/image.lm2#L8290)

  **Call shape [`glRects`](../../docs/core_catalog/bindings/image.lm2#L8290):**

  ```lm2
  image.gpu\sdl\glRects(input_x1 input_y1 input_x2 input_y2)
  ```

  Source: [SDL_opengl.h:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1150) · [LMX adapter: image.lm2:8282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8282) · [glRect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRect.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_06960e8a850a500a).

  <a id="reading-method-capi_06960e8a850a500a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRectsv`](../../docs/core_catalog/bindings/image.lm2#L47846)

  **Call shape [`glRectsv`](../../docs/core_catalog/bindings/image.lm2#L47846):**

  ```lm2
  image.gpu\sdl\glRectsv(input_v1 input_v2)
  ```

  Source: [SDL_opengl.h:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1156) · [LMX adapter: image.lm2:47840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47840) · [glRect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRect.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_683f49bda8124db5).

  <a id="reading-method-capi_683f49bda8124db5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRectxOES`](../../docs/core_catalog/bindings/image.lm2#L6626)

  **Call shape [`glRectxOES`](../../docs/core_catalog/bindings/image.lm2#L6626):**

  ```lm2
  image.gpu\sdl\glRectxOES(input_x1 input_y1 input_x2 input_y2)
  ```

  Source: [SDL_opengl_glext.h:5610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5610) · [LMX adapter: image.lm2:6618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6618) · [gl.xml:22480](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22480)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4d365abc27eca38c).

  <a id="reading-method-capi_4d365abc27eca38c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glRectxvOES`](../../docs/core_catalog/bindings/image.lm2#L47251)

  **Call shape [`glRectxvOES`](../../docs/core_catalog/bindings/image.lm2#L47251):**

  ```lm2
  image.gpu\sdl\glRectxvOES(input_v1 input_v2)
  ```

  Source: [SDL_opengl_glext.h:5611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5611) · [LMX adapter: image.lm2:47245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47245) · [gl.xml:22487](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22487)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08ac5c0b401e8bcf).

  <a id="reading-method-capi_08ac5c0b401e8bcf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\scb_apply_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L55209)

  record apply-scissor-rect command (integer variant)

  **Call shape [`scb_apply_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L55209):**

  ```lm2
  image.gpu\sokol\scb_apply_scissor_rect(input_cb input_x input_y input_width input_height input_origin_top_left)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1342) · [LMX adapter: image.lm2:55197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55197)

  Source: [sokol_cmdbuf.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-421) · [LMX adapter: image.lm2:55197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55197) · [sokol_cmdbuf.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-422) · [LMX adapter: image.lm2:55197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55197)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e42221d3c491d903).

  <a id="reading-method-capi_e42221d3c491d903"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\scb_apply_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L55138)

  record apply-scissor-rect command (float variant)

  **Call shape [`scb_apply_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L55138):**

  ```lm2
  image.gpu\sokol\scb_apply_scissor_rectf(input_cb input_x input_y input_width input_height input_origin_top_left)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1352) · [LMX adapter: image.lm2:55126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55126)

  Source: [sokol_cmdbuf.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-423) · [LMX adapter: image.lm2:55126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55126) · [sokol_cmdbuf.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-424) · [LMX adapter: image.lm2:55126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55126)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9bf32404a33fb0b5).

  <a id="reading-method-capi_9bf32404a33fb0b5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_add_commit_listener`](../../docs/core_catalog/bindings/image.lm2#L57177)

  **Call shape [`sg_add_commit_listener`](../../docs/core_catalog/bindings/image.lm2#L57177):**

  ```lm2
  image.gpu\sokol\sg_add_commit_listener(input_listener)
  ```

  <a id="worked-capi_b1cea3acbd560b9f"></a>
  **LMX example · `sg_add_commit_listener`**

  Record the answer from `sg_add_commit_listener` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sokol\sg_add_commit_listener(listener)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [sokol_gfx.h:30119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30119) · [LMX adapter: image.lm2:57172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57172)

  Source: [sokol_gfx.h:6293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6293) · [LMX adapter: image.lm2:57172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57172) · [sokol_gfx.h:6293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6293) · [LMX adapter: image.lm2:57172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57172)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b1cea3acbd560b9f).

  <a id="reading-method-capi_b1cea3acbd560b9f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-drawing-paths"></a>
### Vector paths, filling and stroking

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `path`, `paths`, `pathA`, `pathB`, `srcPath`, `resultPath`, `firstPathName`, `pathBase`, `pathNameType`, `numPaths` | Input path IDs, output path and path list with count/base. |
| `commands`, `numCommands`, `coords`, `numCoords`, `coordType`, `pathString`, `length`, `format` | Path command/coordinate arrays with counts, or textual path description with length/format. |
| `commandStart`, `commandsToDelete`, `coordStart` | Command/coordinate edit offsets and number of commands to remove. |
| `fontTarget`, `fontName`, `fontStyle`, `emScale`, `firstGlyph`, `firstGlyphIndex`, `numGlyphs`, `charcodes`, `type`, `handleMissingGlyphs`, `pathParameterTemplate`, `baseAndCount` | Font source/style/scale, glyph codes/indices and count; a template supplies path parameters, and baseAndCount receives the generated range. |
| `fillMode`, `coverMode`, `mask`, `func`, `ref`, `reference` | Fill/cover rules and stencil test: function, reference value and bit mask. |
| `transformType`, `transformValues`, `weight`, `weights`, `coeffs`, `genMode`, `color`, `colorFormat` | Transform type/coefficients, path interpolation weights and color generation. |
| `dashArray`, `dashCount`, `pname`, `value`, `range` | Dash/gap-length array and count, and selected path property. |
| `startSegment`, `numSegments`, `distance`, `x`, `y`, `tangentX`, `tangentY` | Segment range and distance along the path; output point and tangent coordinates. |

- [`image.gpu\glCopyPathNV`](../../docs/core_catalog/bindings/image.lm2#L9619)

  **Call shape [`glCopyPathNV`](../../docs/core_catalog/bindings/image.lm2#L9619):**

  ```lm2
  image.gpu\sdl\glCopyPathNV(input_resultPath input_srcPath)
  ```

  Source: [SDL_opengl_glext.h:11057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11057) · [LMX adapter: image.lm2:9613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9613) · [gl.xml:10144](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10144)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_345169ae050b2f58).

  <a id="reading-method-capi_345169ae050b2f58"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCoverFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28415)

  **Call shape [`glCoverFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28415):**

  ```lm2
  image.gpu\sdl\glCoverFillPathInstancedNV(input_numPaths input_pathNameType input_paths input_pathBase input_coverMode input_transformType input_transformValues)
  ```

  Source: [SDL_opengl_glext.h:11074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11074) · [LMX adapter: image.lm2:28399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28399) · [gl.xml:10388](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10388)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5c449cdd77e9e159).

  <a id="reading-method-capi_5c449cdd77e9e159"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCoverFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L30645)

  **Call shape [`glCoverFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L30645):**

  ```lm2
  image.gpu\sdl\glCoverFillPathNV(input_path input_coverMode)
  ```

  Source: [SDL_opengl_glext.h:11072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11072) · [LMX adapter: image.lm2:30638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30638) · [gl.xml:10398](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10398)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fae2769eb42c96f9).

  <a id="reading-method-capi_fae2769eb42c96f9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCoverStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28426)

  **Call shape [`glCoverStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28426):**

  ```lm2
  image.gpu\sdl\glCoverStrokePathInstancedNV(input_numPaths input_pathNameType input_paths input_pathBase input_coverMode input_transformType input_transformValues)
  ```

  Source: [SDL_opengl_glext.h:11075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11075) · [LMX adapter: image.lm2:28399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28399) · [gl.xml:10403](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10403)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_45ad25913a3f94bf).

  <a id="reading-method-capi_45ad25913a3f94bf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCoverStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L30651)

  **Call shape [`glCoverStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L30651):**

  ```lm2
  image.gpu\sdl\glCoverStrokePathNV(input_path input_coverMode)
  ```

  Source: [SDL_opengl_glext.h:11073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11073) · [LMX adapter: image.lm2:30638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30638) · [gl.xml:10413](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10413)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed61655ddcc67382).

  <a id="reading-method-capi_ed61655ddcc67382"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeletePathsNV`](../../docs/core_catalog/bindings/image.lm2#L38720)

  **Call shape [`glDeletePathsNV`](../../docs/core_catalog/bindings/image.lm2#L38720):**

  ```lm2
  image.gpu\sdl\glDeletePathsNV(input_path input_range)
  ```

  Source: [SDL_opengl_glext.h:11047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11047) · [LMX adapter: image.lm2:38713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38713) · [gl.xml:10795](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10795)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5986aa1b071b984d).

  <a id="reading-method-capi_5986aa1b071b984d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenPathsNV`](../../docs/core_catalog/bindings/image.lm2#L8427)

  **Call shape [`glGenPathsNV`](../../docs/core_catalog/bindings/image.lm2#L8427):**

  ```lm2
  image.gpu\sdl\glGenPathsNV(input_range)
  ```

  Source: [SDL_opengl_glext.h:11046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11046) · [LMX adapter: image.lm2:8417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8417) · [gl.xml:12881](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12881)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ebc07f12a2510fa9).

  <a id="reading-method-capi_ebc07f12a2510fa9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glInterpolatePathsNV`](../../docs/core_catalog/bindings/image.lm2#L41507)

  **Call shape [`glInterpolatePathsNV`](../../docs/core_catalog/bindings/image.lm2#L41507):**

  ```lm2
  image.gpu\sdl\glInterpolatePathsNV(input_resultPath input_pathA input_pathB input_weight)
  ```

  Source: [SDL_opengl_glext.h:11058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11058) · [LMX adapter: image.lm2:41498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41498) · [gl.xml:16798](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16798)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4196b1525006826b).

  <a id="reading-method-capi_4196b1525006826b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPathColorGenNV`](../../docs/core_catalog/bindings/image.lm2#L13665)

  **Call shape [`glPathColorGenNV`](../../docs/core_catalog/bindings/image.lm2#L13665):**

  ```lm2
  image.gpu\sdl\glPathColorGenNV(input_color input_genMode input_colorFormat input_coeffs)
  ```

  Source: [SDL_opengl_glext.h:11103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11103) · [LMX adapter: image.lm2:13655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13655) · [gl.xml:20034](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20034)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e2701896441a2fdf).

  <a id="reading-method-capi_e2701896441a2fdf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPathCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L39828)

  **Call shape [`glPathCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L39828):**

  ```lm2
  image.gpu\sdl\glPathCommandsNV(input_path input_numCommands input_commands input_numCoords input_coordType input_coords)
  ```

  Source: [SDL_opengl_glext.h:11049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11049) · [LMX adapter: image.lm2:39813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39813) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6991e6b158263154).

  <a id="reading-method-capi_6991e6b158263154"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPathCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L38984)

  **Call shape [`glPathCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L38984):**

  ```lm2
  image.gpu\sdl\glPathCoordsNV(input_path input_numCoords input_coordType input_coords)
  ```

  Source: [SDL_opengl_glext.h:11050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11050) · [LMX adapter: image.lm2:38973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38973) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92e1f64fcf4746e2).

  <a id="reading-method-capi_92e1f64fcf4746e2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPathCoverDepthFuncNV`](../../docs/core_catalog/bindings/image.lm2#L5662)

  **Call shape [`glPathCoverDepthFuncNV`](../../docs/core_catalog/bindings/image.lm2#L5662):**

  ```lm2
  image.gpu\sdl\glPathCoverDepthFuncNV(input_func)
  ```

  <a id="worked-capi_1bb250291dccaae7"></a>
  **LMX example · `glPathCoverDepthFuncNV`**

  Count calls to `glPathCoverDepthFuncNV` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glPathCoverDepthFuncNV(func)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:11071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11071) · [LMX adapter: image.lm2:5657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5657) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1bb250291dccaae7).

  <a id="reading-method-capi_1bb250291dccaae7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPathDashArrayNV`](../../docs/core_catalog/bindings/image.lm2#L39626)

  **Call shape [`glPathDashArrayNV`](../../docs/core_catalog/bindings/image.lm2#L39626):**

  ```lm2
  image.gpu\sdl\glPathDashArrayNV(input_path input_dashCount input_dashArray)
  ```

  Source: [SDL_opengl_glext.h:11064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11064) · [LMX adapter: image.lm2:39617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39617) · [gl.xml:20061](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20061)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_01a23f6cbe31712d).

  <a id="reading-method-capi_01a23f6cbe31712d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPathFogGenNV`](../../docs/core_catalog/bindings/image.lm2#L5681)

  **Call shape [`glPathFogGenNV`](../../docs/core_catalog/bindings/image.lm2#L5681):**

  ```lm2
  image.gpu\sdl\glPathFogGenNV(input_genMode)
  ```

  Source: [SDL_opengl_glext.h:11105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11105) · [LMX adapter: image.lm2:5676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5676) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ce28dbf3717af26).

  <a id="reading-method-capi_8ce28dbf3717af26"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPathGlyphIndexArrayNV`](../../docs/core_catalog/bindings/image.lm2#L33376)

  **Call shape [`glPathGlyphIndexArrayNV`](../../docs/core_catalog/bindings/image.lm2#L33376):**

  ```lm2
  image.gpu\sdl\glPathGlyphIndexArrayNV(input_firstPathName input_fontTarget input_fontName input_fontStyle input_firstGlyphIndex input_numGlyphs input_pathParameterTemplate input_emScale)
  ```

  Source: [SDL_opengl_glext.h:11099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11099) · [LMX adapter: image.lm2:33357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33357) · [gl.xml:20071](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20071)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a0cf0124a3551ee0).

  <a id="reading-method-capi_a0cf0124a3551ee0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPathGlyphIndexRangeNV`](../../docs/core_catalog/bindings/image.lm2#L24453)

  **Call shape [`glPathGlyphIndexRangeNV`](../../docs/core_catalog/bindings/image.lm2#L24453):**

  ```lm2
  image.gpu\sdl\glPathGlyphIndexRangeNV(input_fontTarget input_fontName input_fontStyle input_pathParameterTemplate input_emScale input_baseAndCount)
  ```

  Source: [SDL_opengl_glext.h:11098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11098) · [LMX adapter: image.lm2:24438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24438) · [gl.xml:20082](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20082)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6bd9edbbfdf8868a).

  <a id="reading-method-capi_6bd9edbbfdf8868a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPathGlyphRangeNV`](../../docs/core_catalog/bindings/image.lm2#L33352)

  **Call shape [`glPathGlyphRangeNV`](../../docs/core_catalog/bindings/image.lm2#L33352):**

  ```lm2
  image.gpu\sdl\glPathGlyphRangeNV(input_firstPathName input_fontTarget input_fontName input_fontStyle input_firstGlyph input_numGlyphs input_handleMissingGlyphs input_pathParameterTemplate input_emScale)
  ```

  Source: [SDL_opengl_glext.h:11055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11055) · [LMX adapter: image.lm2:33331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33331) · [gl.xml:20091](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20091)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_73b2cdf42b853ed7).

  <a id="reading-method-capi_73b2cdf42b853ed7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPathGlyphsNV`](../../docs/core_catalog/bindings/image.lm2#L33326)

  **Call shape [`glPathGlyphsNV`](../../docs/core_catalog/bindings/image.lm2#L33326):**

  ```lm2
  image.gpu\sdl\glPathGlyphsNV(input_firstPathName input_fontTarget input_fontName input_fontStyle input_numGlyphs input_type input_charcodes input_handleMissingGlyphs input_pathParameterTemplate input_emScale)
  ```

  Source: [SDL_opengl_glext.h:11054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11054) · [LMX adapter: image.lm2:33303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33303) · [gl.xml:20103](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20103)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c27c3458c8f43034).

  <a id="reading-method-capi_c27c3458c8f43034"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPathParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L31427)

  **Call shape [`glPathParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L31427):**

  ```lm2
  image.gpu\sdl\glPathParameterfNV(input_path input_pname input_value)
  ```

  Source: [SDL_opengl_glext.h:11063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11063) · [LMX adapter: image.lm2:31418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31418) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a210df12e358ba31).

  <a id="reading-method-capi_a210df12e358ba31"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPathParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L34639)

  **Call shape [`glPathParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L34639):**

  ```lm2
  image.gpu\sdl\glPathParameterfvNV(input_path input_pname input_value)
  ```

  Source: [SDL_opengl_glext.h:11062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11062) · [LMX adapter: image.lm2:34630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34630) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ed34aa2110ac34f).

  <a id="reading-method-capi_7ed34aa2110ac34f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPathParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L31520)

  **Call shape [`glPathParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L31520):**

  ```lm2
  image.gpu\sdl\glPathParameteriNV(input_path input_pname input_value)
  ```

  Source: [SDL_opengl_glext.h:11061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11061) · [LMX adapter: image.lm2:31511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31511) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c87da902134f3abc).

  <a id="reading-method-capi_c87da902134f3abc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPathParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L34714)

  **Call shape [`glPathParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L34714):**

  ```lm2
  image.gpu\sdl\glPathParameterivNV(input_path input_pname input_value)
  ```

  Source: [SDL_opengl_glext.h:11060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11060) · [LMX adapter: image.lm2:34705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34705) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8088381a519f93d9).

  <a id="reading-method-capi_8088381a519f93d9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPathStencilFuncNV`](../../docs/core_catalog/bindings/image.lm2#L20067)

  **Call shape [`glPathStencilFuncNV`](../../docs/core_catalog/bindings/image.lm2#L20067):**

  ```lm2
  image.gpu\sdl\glPathStencilFuncNV(input_func input_ref input_mask)
  ```

  Source: [SDL_opengl_glext.h:11065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11065) · [LMX adapter: image.lm2:20058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20058) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_941fd9d5e535536c).

  <a id="reading-method-capi_941fd9d5e535536c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPathStringNV`](../../docs/core_catalog/bindings/image.lm2#L32551)

  **Call shape [`glPathStringNV`](../../docs/core_catalog/bindings/image.lm2#L32551):**

  ```lm2
  image.gpu\sdl\glPathStringNV(input_path input_format input_length input_pathString)
  ```

  Source: [SDL_opengl_glext.h:11053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11053) · [LMX adapter: image.lm2:32540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32540) · [gl.xml:20163](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20163)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0df260315cf4ad30).

  <a id="reading-method-capi_0df260315cf4ad30"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPathSubCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L39091)

  **Call shape [`glPathSubCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L39091):**

  ```lm2
  image.gpu\sdl\glPathSubCommandsNV(input_path input_commandStart input_commandsToDelete input_numCommands input_commands input_numCoords input_coordType input_coords)
  ```

  Source: [SDL_opengl_glext.h:11051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11051) · [LMX adapter: image.lm2:39074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39074) · [gl.xml:20170](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20170)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc58e911d513109b).

  <a id="reading-method-capi_dc58e911d513109b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPathSubCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L39049)

  **Call shape [`glPathSubCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L39049):**

  ```lm2
  image.gpu\sdl\glPathSubCoordsNV(input_path input_coordStart input_numCoords input_coordType input_coords)
  ```

  Source: [SDL_opengl_glext.h:11052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11052) · [LMX adapter: image.lm2:39037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39037) · [gl.xml:20181](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20181)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c2f5b42144fc26d).

  <a id="reading-method-capi_0c2f5b42144fc26d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPointAlongPathNV`](../../docs/core_catalog/bindings/image.lm2#L39069)

  **Call shape [`glPointAlongPathNV`](../../docs/core_catalog/bindings/image.lm2#L39069):**

  ```lm2
  image.gpu\sdl\glPointAlongPathNV(input_path input_startSegment input_numSegments input_distance input_x input_y input_tangentX input_tangentY)
  ```

  Source: [SDL_opengl_glext.h:11087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11087) · [LMX adapter: image.lm2:39054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39054) · [gl.xml:20335](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20335)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_647a7abfeea74262).

  <a id="reading-method-capi_647a7abfeea74262"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glStencilFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28475)

  **Call shape [`glStencilFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28475):**

  ```lm2
  image.gpu\sdl\glStencilFillPathInstancedNV(input_numPaths input_pathNameType input_paths input_pathBase input_fillMode input_mask input_transformType input_transformValues)
  ```

  Source: [SDL_opengl_glext.h:11069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11069) · [LMX adapter: image.lm2:28456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28456) · [gl.xml:23610](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23610)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b558294f6774d6a).

  <a id="reading-method-capi_6b558294f6774d6a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glStencilFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L32629)

  **Call shape [`glStencilFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L32629):**

  ```lm2
  image.gpu\sdl\glStencilFillPathNV(input_path input_fillMode input_mask)
  ```

  Source: [SDL_opengl_glext.h:11067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11067) · [LMX adapter: image.lm2:32620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32620) · [gl.xml:23621](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23621)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c6cc0b1781acefae).

  <a id="reading-method-capi_c6cc0b1781acefae"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glStencilStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28524)

  **Call shape [`glStencilStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28524):**

  ```lm2
  image.gpu\sdl\glStencilStrokePathInstancedNV(input_numPaths input_pathNameType input_paths input_pathBase input_reference input_mask input_transformType input_transformValues)
  ```

  Source: [SDL_opengl_glext.h:11070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11070) · [LMX adapter: image.lm2:28505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28505) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e475588808697aac).

  <a id="reading-method-capi_e475588808697aac"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glStencilStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L37993)

  **Call shape [`glStencilStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L37993):**

  ```lm2
  image.gpu\sdl\glStencilStrokePathNV(input_path input_reference input_mask)
  ```

  Source: [SDL_opengl_glext.h:11068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11068) · [LMX adapter: image.lm2:37984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-37984) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_740ef99d972fba09).

  <a id="reading-method-capi_740ef99d972fba09"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glStencilThenCoverFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28451)

  **Call shape [`glStencilThenCoverFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28451):**

  ```lm2
  image.gpu\sdl\glStencilThenCoverFillPathInstancedNV(input_numPaths input_pathNameType input_paths input_pathBase input_fillMode input_mask input_coverMode input_transformType input_transformValues)
  ```

  Source: [SDL_opengl_glext.h:11096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11096) · [LMX adapter: image.lm2:28431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28431) · [gl.xml:23702](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23702)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_60539c511cfc245f).

  <a id="reading-method-capi_60539c511cfc245f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glStencilThenCoverFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L32690)

  **Call shape [`glStencilThenCoverFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L32690):**

  ```lm2
  image.gpu\sdl\glStencilThenCoverFillPathNV(input_path input_fillMode input_mask input_coverMode)
  ```

  Source: [SDL_opengl_glext.h:11094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11094) · [LMX adapter: image.lm2:32679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-32679) · [gl.xml:23714](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23714)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e41330c2d1335075).

  <a id="reading-method-capi_e41330c2d1335075"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glStencilThenCoverStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28500)

  **Call shape [`glStencilThenCoverStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28500):**

  ```lm2
  image.gpu\sdl\glStencilThenCoverStrokePathInstancedNV(input_numPaths input_pathNameType input_paths input_pathBase input_reference input_mask input_coverMode input_transformType input_transformValues)
  ```

  Source: [SDL_opengl_glext.h:11097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11097) · [LMX adapter: image.lm2:28480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28480) · [gl.xml:23721](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23721)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0f1303afb2577e38).

  <a id="reading-method-capi_0f1303afb2577e38"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glStencilThenCoverStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L38212)

  **Call shape [`glStencilThenCoverStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L38212):**

  ```lm2
  image.gpu\sdl\glStencilThenCoverStrokePathNV(input_path input_reference input_mask input_coverMode)
  ```

  Source: [SDL_opengl_glext.h:11095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11095) · [LMX adapter: image.lm2:38201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38201) · [gl.xml:23733](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23733)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ec229f0259fcc95a).

  <a id="reading-method-capi_ec229f0259fcc95a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTransformPathNV`](../../docs/core_catalog/bindings/image.lm2#L40784)

  **Call shape [`glTransformPathNV`](../../docs/core_catalog/bindings/image.lm2#L40784):**

  ```lm2
  image.gpu\sdl\glTransformPathNV(input_resultPath input_srcPath input_transformType input_transformValues)
  ```

  Source: [SDL_opengl_glext.h:11059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11059) · [LMX adapter: image.lm2:40774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40774) · [gl.xml:25739](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25739)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b8cb1a41e573031f).

  <a id="reading-method-capi_b8cb1a41e573031f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glWeightPathsNV`](../../docs/core_catalog/bindings/image.lm2#L39964)

  **Call shape [`glWeightPathsNV`](../../docs/core_catalog/bindings/image.lm2#L39964):**

  ```lm2
  image.gpu\sdl\glWeightPathsNV(input_resultPath input_numPaths input_paths input_weights)
  ```

  Source: [SDL_opengl_glext.h:11056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11056) · [LMX adapter: image.lm2:39953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39953) · [gl.xml:29264](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29264)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e6da1dea0dcf2f08).

  <a id="reading-method-capi_e6da1dea0dcf2f08"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-drawing-bitmap"></a>
### Monochrome bitmaps

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `bitmap`, `width`, `height` | Bitmap image mask and dimensions in pixels. |
| `xorig`, `yorig`, `xmove`, `ymove` | Bitmap origin relative to the raster position and raster-position advance after drawing. |

- [`image.gpu\glBitmap`](../../docs/core_catalog/bindings/image.lm2#L28634)

  **Call shape [`glBitmap`](../../docs/core_catalog/bindings/image.lm2#L28634):**

  ```lm2
  image.gpu\sdl\glBitmap(input_width input_height input_xorig input_yorig input_xmove input_ymove input_bitmap)
  ```

  <a id="worked-capi_1d94a0686aca08bc"></a>
  **LMX example · `glBitmap`**

  Count calls to `glBitmap` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glBitmap(width height xorig yorig xmove ymove bitmap)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1249) · [LMX adapter: image.lm2:28617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28617) · [glBitmap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glBitmap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d94a0686aca08bc).

  <a id="reading-method-capi_1d94a0686aca08bc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBitmapxOES`](../../docs/core_catalog/bindings/image.lm2#L28612)

  **Call shape [`glBitmapxOES`](../../docs/core_catalog/bindings/image.lm2#L28612):**

  ```lm2
  image.gpu\sdl\glBitmapxOES(input_width input_height input_xorig input_yorig input_xmove input_ymove input_bitmap)
  ```

  Source: [SDL_opengl_glext.h:5561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5561) · [LMX adapter: image.lm2:28599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28599) · [gl.xml:7930](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7930)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_584882b7e6881f52).

  <a id="reading-method-capi_584882b7e6881f52"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-drawing-begin"></a>
### Beginning primitive recording

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `mode` | Primitive mode for vertices submitted between Begin and End. |

- [`image.gpu\glBegin`](../../docs/core_catalog/bindings/image.lm2#L5795)

  Drawing Functions

  **Call shape [`glBegin`](../../docs/core_catalog/bindings/image.lm2#L5795):**

  ```lm2
  image.gpu\sdl\glBegin(input_mode)
  ```

  <a id="worked-capi_ab59d4d052d2b9bf"></a>
  **LMX example · `glBegin`**

  Call `glBegin` only after a settings change.

  ```lm2
  if: settingsChanged
      image.gpu\sdl\glBegin(mode)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  Source: [SDL_opengl.h:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-964) · [LMX adapter: image.lm2:5787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5787) · [SDL_opengl.h:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-968) · [LMX adapter: image.lm2:5787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5787)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab59d4d052d2b9bf).

  <a id="reading-method-capi_ab59d4d052d2b9bf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
