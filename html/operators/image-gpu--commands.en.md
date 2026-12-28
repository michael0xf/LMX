# Commands and graphics pipelines

Commands and graphics pipelines — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image.gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54035) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2584) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-commands"></a>
## Commands and graphics pipelines

A pipeline combines processing state; a command buffer records an ordered sequence of GPU work. Prepare resources, record commands in dependency order and submit them for execution.

<a id="family-commands-record"></a>
### Recording and submitting commands

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `cb`, `command_buffer`, `desc` | Command buffer or creation/submission description. |
| `state`, `states`, `n`, `size`, `tokenID`, `mode` | State object/array, entry count, command size and command token/mode. |

- [`image.gpu\glCreateStatesNV`](../../docs/core_catalog/bindings/image.lm2#L29102)

  **Call shape [`glCreateStatesNV`](../../docs/core_catalog/bindings/image.lm2#L29102):**

  ```lm2
  image.gpu\sdl\glCreateStatesNV(input_n input_states)
  ```

  Source: [SDL_opengl_glext.h:10036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10036) · [LMX adapter: image.lm2:29095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29095) · [gl.xml:10522](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10522)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61504481a477b1fc).

  <a id="reading-method-capi_61504481a477b1fc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteStatesNV`](../../docs/core_catalog/bindings/image.lm2#L29512)

  **Call shape [`glDeleteStatesNV`](../../docs/core_catalog/bindings/image.lm2#L29512):**

  ```lm2
  image.gpu\sdl\glDeleteStatesNV(input_n input_states)
  ```

  Source: [SDL_opengl_glext.h:10037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10037) · [LMX adapter: image.lm2:29505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29505) · [gl.xml:10892](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10892)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1bee1c983f9a3a29).

  <a id="reading-method-capi_1bee1c983f9a3a29"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetCommandHeaderNV`](../../docs/core_catalog/bindings/image.lm2#L22540)

  **Call shape [`glGetCommandHeaderNV`](../../docs/core_catalog/bindings/image.lm2#L22540):**

  ```lm2
  image.gpu\sdl\glGetCommandHeaderNV(input_tokenID input_size)
  ```

  Source: [SDL_opengl_glext.h:10040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10040) · [LMX adapter: image.lm2:22533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22533) · [gl.xml:13415](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13415)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1c596e1873e1dff2).

  <a id="reading-method-capi_1c596e1873e1dff2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsStateNV`](../../docs/core_catalog/bindings/image.lm2#L9669)

  **Call shape [`glIsStateNV`](../../docs/core_catalog/bindings/image.lm2#L9669):**

  ```lm2
  image.gpu\sdl\glIsStateNV(input_state)
  ```

  Source: [SDL_opengl_glext.h:10038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10038) · [LMX adapter: image.lm2:9664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9664) · [gl.xml:17065](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17065)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0bf4aec05381329b).

  <a id="reading-method-capi_0bf4aec05381329b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glStateCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L30662)

  **Call shape [`glStateCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L30662):**

  ```lm2
  image.gpu\sdl\glStateCaptureNV(input_state input_mode)
  ```

  Source: [SDL_opengl_glext.h:10039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10039) · [LMX adapter: image.lm2:30655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30655) · [gl.xml:23599](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23599)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8636e275507803aa).

  <a id="reading-method-capi_8636e275507803aa"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\scb_destroy_cmdbuf`](../../docs/core_catalog/bindings/image.lm2#L56929)

  destroy cmdbuf object

  **Call shape [`scb_destroy_cmdbuf`](../../docs/core_catalog/bindings/image.lm2#L56929):**

  ```lm2
  image.gpu\sokol\scb_destroy_cmdbuf(input_cb)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1284) · [LMX adapter: image.lm2:56924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56924)

  Source: [sokol_cmdbuf.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-410) · [LMX adapter: image.lm2:56924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56924) · [sokol_cmdbuf.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-411) · [LMX adapter: image.lm2:56924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56924)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_62571f3d562178bd).

  <a id="reading-method-capi_62571f3d562178bd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\scb_make_cmdbuf`](../../docs/core_catalog/bindings/image.lm2#L56479)

  create a cmdbuf object

  **Call shape [`scb_make_cmdbuf`](../../docs/core_catalog/bindings/image.lm2#L56479):**

  ```lm2
  image.gpu\sokol\scb_make_cmdbuf(input_desc)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1270) · [LMX adapter: image.lm2:56473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56473)

  Source: [sokol_cmdbuf.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-408) · [LMX adapter: image.lm2:56473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56473) · [sokol_cmdbuf.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-409) · [LMX adapter: image.lm2:56473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56473)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6dbac76ff62de967).

  <a id="reading-method-capi_6dbac76ff62de967"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_commit`](../../docs/core_catalog/bindings/image.lm2#L56271)

  **Call shape [`sg_commit`](../../docs/core_catalog/bindings/image.lm2#L56271):**

  ```lm2
  image.gpu\sokol\sg_commit()
  ```

  **Implementation in header:** [sokol_gfx.h:29857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29857) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gfx.h:6325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6325) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e1680854d18b5ae7).

  <a id="reading-method-capi_e1680854d18b5ae7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_mtl_command_queue`](../../docs/core_catalog/bindings/image.lm2#L55674)

  Metal: return __bridge-casted MTLCommandQueue

  **Call shape [`sg_mtl_command_queue`](../../docs/core_catalog/bindings/image.lm2#L55674):**

  ```lm2
  image.gpu\sokol\sg_mtl_command_queue()
  ```

  **Implementation in header:** [sokol_gfx.h:30696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30696) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  Source: [sokol_gfx.h:6569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6569) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596) · [sokol_gfx.h:6570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6570) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d13017f1192edad6).

  <a id="reading-method-capi_d13017f1192edad6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_mtl_compute_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L55680)

  Metal: return __bridge-casted MTLComputeCommandEncoder when inside compute pass (otherwise zero)

  **Call shape [`sg_mtl_compute_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L55680):**

  ```lm2
  image.gpu\sokol\sg_mtl_compute_command_encoder()
  ```

  **Implementation in header:** [sokol_gfx.h:30684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30684) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  Source: [sokol_gfx.h:6567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6567) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596) · [sokol_gfx.h:6568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6568) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_53d1e166447e156b).

  <a id="reading-method-capi_53d1e166447e156b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_reset_state_cache`](../../docs/core_catalog/bindings/image.lm2#L56297)

  **Call shape [`sg_reset_state_cache`](../../docs/core_catalog/bindings/image.lm2#L56297):**

  ```lm2
  image.gpu\sokol\sg_reset_state_cache()
  ```

  **Implementation in header:** [sokol_gfx.h:29868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29868) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gfx.h:6289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6289) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b34ef914245948fc).

  <a id="reading-method-capi_b34ef914245948fc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_wgpu_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L55698)

  WebGPU: return this frame's WGPUCommandEncoder

  **Call shape [`sg_wgpu_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L55698):**

  ```lm2
  image.gpu\sokol\sg_wgpu_command_encoder()
  ```

  **Implementation in header:** [sokol_gfx.h:30826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30826) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  Source: [sokol_gfx.h:6586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6586) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596) · [sokol_gfx.h:6587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6587) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_522afd885b313bbe).

  <a id="reading-method-capi_522afd885b313bbe"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_end`](../../docs/core_catalog/bindings/image.lm2#L56360)

  **Call shape [`sgl_end`](../../docs/core_catalog/bindings/image.lm2#L56360):**

  ```lm2
  image.gpu\sokol\sgl_end()
  ```

  **Implementation in header:** [sokol_gl.h:4046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-4046) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gl.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-937) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ede828c53c755b2d).

  <a id="reading-method-capi_ede828c53c755b2d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_num_commands`](../../docs/core_catalog/bindings/image.lm2#L55820)

  **Call shape [`sgl_num_commands`](../../docs/core_catalog/bindings/image.lm2#L55820):**

  ```lm2
  image.gpu\sokol\sgl_num_commands()
  ```

  **Implementation in header:** [sokol_gl.h:3786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3786) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55761)

  Source: [sokol_gl.h:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-848) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55761)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a6dc6bb289b51c75).

  <a id="reading-method-capi_a6dc6bb289b51c75"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\AcquireGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L46494)

  Acquire a command buffer.

  **Result:** a command buffer, or NULL on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_AcquireGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L46494):**

  ```lm2
  image.gpu\sdl\AcquireGPUCommandBuffer(input_device)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This command buffer is managed by the implementation and should not be
  freed by the user. The command buffer may only be used on the thread it was
  acquired on. The command buffer should be submitted on the thread it was
  acquired on.

  It is valid to acquire multiple command buffers on the same thread at once.
  In fact a common design pattern is to acquire two command buffers per frame
  where one is dedicated to render and compute passes and the other is
  dedicated to copy passes and other preparatory work such as generating
  mipmaps. Interleaving commands between the two command buffers reduces the
  total amount of passes overall which improves rendering performance.

  Command Buffer

  since: This function is available since SDL 3.2.0.

  sa: SDL_SubmitGPUCommandBuffer
  sa: SDL_SubmitGPUCommandBufferAndAcquireFence

  </details>

  **C implementation:** [SDL_gpu.c:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1644)

  Source: [SDL_gpu.c:1642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-1642) · [SDL_gpu.h:3151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-3151) · [LMX adapter: image.lm2:46487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46487)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f819a397c0fc9d2).

  <a id="reading-method-capi_4f819a397c0fc9d2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\CancelGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L46378)

  Cancels a command buffer.

  **Result:** true on success, false on error; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CancelGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L46378):**

  ```lm2
  image.gpu\sdl\CancelGPUCommandBuffer(input_command_buffer)
  ```

  <a id="worked-capi_3164a13a9eee4575"></a>
  **LMX example · `SDL_CancelGPUCommandBuffer`**

  Record the answer from `CancelGPUCommandBuffer` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sdl\CancelGPUCommandBuffer(command_buffer)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  None of the enqueued commands are executed.

  It is an error to call this function after a swapchain texture has been
  acquired.

  This must be called from the thread the command buffer was acquired on.

  You must not reference the command buffer after calling this function.

  since: This function is available since SDL 3.2.0.

  sa: SDL_WaitAndAcquireGPUSwapchainTexture
  sa: SDL_AcquireGPUCommandBuffer
  sa: SDL_AcquireGPUSwapchainTexture

  </details>

  **C implementation:** [SDL_gpu.c:3476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3476)

  Source: [SDL_gpu.h:4418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4418) · [LMX adapter: image.lm2:46371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46371) · [SDL_gpu.h:4440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4440) · [LMX adapter: image.lm2:46371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46371)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3164a13a9eee4575).

  <a id="reading-method-capi_3164a13a9eee4575"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\SubmitGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L46385)

  Submits a command buffer so its commands can be processed on the GPU.

  **Result:** true on success, false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SubmitGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L46385):**

  ```lm2
  image.gpu\sdl\SubmitGPUCommandBuffer(input_command_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is invalid to use the command buffer after this is called.

  This must be called from the thread the command buffer was acquired on.

  All commands in the submission are guaranteed to begin executing before any
  command in a subsequent submission begins executing.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AcquireGPUCommandBuffer
  sa: SDL_WaitAndAcquireGPUSwapchainTexture
  sa: SDL_AcquireGPUSwapchainTexture
  sa: SDL_SubmitGPUCommandBufferAndAcquireFence

  </details>

  **C implementation:** [SDL_gpu.c:3422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3422)

  Source: [SDL_gpu.h:4367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4367) · [LMX adapter: image.lm2:46371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46371) · [SDL_gpu.h:4388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4388) · [LMX adapter: image.lm2:46371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46371)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e116e81882fc4655).

  <a id="reading-method-capi_e116e81882fc4655"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-commands-bindings"></a>
### Resource and state selection

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `cb`, `bindings` | Command buffer and description of vertex/index buffers, images and samplers to bind. |

- [`image.gpu\glGetGraphicsResetStatus`](../../docs/core_catalog/bindings/image.lm2#L45951)

  **Call shape [`glGetGraphicsResetStatus`](../../docs/core_catalog/bindings/image.lm2#L45951):**

  ```lm2
  image.gpu\sdl\glGetGraphicsResetStatus()
  ```

  Source: [SDL_opengl_glext.h:3118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3118) · [LMX adapter: image.lm2:45946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45946)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_209741b799e677d0).

  <a id="reading-method-capi_209741b799e677d0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetGraphicsResetStatusARB`](../../docs/core_catalog/bindings/image.lm2#L45956)

  **Call shape [`glGetGraphicsResetStatusARB`](../../docs/core_catalog/bindings/image.lm2#L45956):**

  ```lm2
  image.gpu\sdl\glGetGraphicsResetStatusARB()
  ```

  Source: [SDL_opengl_glext.h:4259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4259) · [LMX adapter: image.lm2:45946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45946)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b418ebf97445fa19).

  <a id="reading-method-capi_b418ebf97445fa19"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetGraphicsResetStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L46253)

  **Call shape [`glGetGraphicsResetStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L46253):**

  ```lm2
  image.gpu\sdl\glGetGraphicsResetStatusEXT()
  ```

  Source: [SDL_opengles2_gl2ext.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1776) · [LMX adapter: image.lm2:46248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46248)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_330a09c7b2109ea6).

  <a id="reading-method-capi_330a09c7b2109ea6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetGraphicsResetStatusKHR`](../../docs/core_catalog/bindings/image.lm2#L46258)

  **Call shape [`glGetGraphicsResetStatusKHR`](../../docs/core_catalog/bindings/image.lm2#L46258):**

  ```lm2
  image.gpu\sdl\glGetGraphicsResetStatusKHR()
  ```

  Source: [SDL_opengles2_gl2ext.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-173) · [LMX adapter: image.lm2:46248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46248)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ffa7bd32f5000a3).

  <a id="reading-method-capi_6ffa7bd32f5000a3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\scb_apply_bindings`](../../docs/core_catalog/bindings/image.lm2#L55246)

  record apply bindings command

  **Call shape [`scb_apply_bindings`](../../docs/core_catalog/bindings/image.lm2#L55246):**

  ```lm2
  image.gpu\sokol\scb_apply_bindings(input_cb input_bindings)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1373) · [LMX adapter: image.lm2:55239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55239)

  Source: [sokol_cmdbuf.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-427) · [LMX adapter: image.lm2:55239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55239) · [sokol_cmdbuf.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-428) · [LMX adapter: image.lm2:55239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55239)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_00feed6ad57d195a).

  <a id="reading-method-capi_00feed6ad57d195a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\scb_reset`](../../docs/core_catalog/bindings/image.lm2#L56935)

  reset a recorded command buffer, discarding its content

  **Call shape [`scb_reset`](../../docs/core_catalog/bindings/image.lm2#L56935):**

  ```lm2
  image.gpu\sokol\scb_reset(input_cb)
  ```

  <a id="worked-capi_f70805c15cb5d53d"></a>
  **LMX example · `scb_reset`**

  Call `scb_reset` only after a settings change.

  ```lm2
  if: settingsChanged
      image.gpu\sokol\scb_reset(cb)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **Implementation in header:** [sokol_cmdbuf.h:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1512) · [LMX adapter: image.lm2:56924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56924)

  Source: [sokol_cmdbuf.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-414) · [LMX adapter: image.lm2:56924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56924) · [sokol_cmdbuf.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-415) · [LMX adapter: image.lm2:56924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56924)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f70805c15cb5d53d).

  <a id="reading-method-capi_f70805c15cb5d53d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_apply_bindings`](../../docs/core_catalog/bindings/image.lm2#L56563)

  **Call shape [`sg_apply_bindings`](../../docs/core_catalog/bindings/image.lm2#L56563):**

  ```lm2
  image.gpu\sokol\sg_apply_bindings(input_bindings)
  ```

  **Implementation in header:** [sokol_gfx.h:29628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29628) · [LMX adapter: image.lm2:56559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56559)

  Source: [sokol_gfx.h:6317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6317) · [LMX adapter: image.lm2:56559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56559)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5ef6423c728e1edd).

  <a id="reading-method-capi_5ef6423c728e1edd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-commands-query"></a>
### Reading current parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target`, `pname`, `index`, `name`, `identifier`, `objectType`, `obj`, `program`, `query`, `queryId`, `counterId`, `video_slot`, `shadertype` | Object/counter, index and selected property. |
| `params`, `v`, `value`, `values`, `result`, `data`, `type`, `types`, `format`, `internalformat` | Output value/array; type/format selects its representation. |
| `bufSize`, `maxLength`, `length`, `count`, `infoLog`, `counterName`, `counterNameLength`, `counterDesc`, `counterDescLength` | String/log buffers, capacities and returned lengths/counts. |
| `counterOffset`, `counterDataSize`, `counterTypeEnum`, `counterDataTypeEnum`, `rawCounterMaxValue` | Counter description outputs: record offset/size, kind, data type and maximum raw value. |
| `reset` | Whether accumulated data should be reset after reading. |

- [`image.gpu\glGetBooleanIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L23871)

  **Call shape [`glGetBooleanIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L23871):**

  ```lm2
  image.gpu\sdl\glGetBooleanIndexedvEXT(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:7438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7438) · [LMX adapter: image.lm2:23861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23861) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a89499e7f98a1bbd).

  <a id="reading-method-capi_a89499e7f98a1bbd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetBooleani_v`](../../docs/core_catalog/bindings/image.lm2#L23879)

  **Call shape [`glGetBooleani_v`](../../docs/core_catalog/bindings/image.lm2#L23879):**

  ```lm2
  image.gpu\sdl\glGetBooleani_v(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1503) · [LMX adapter: image.lm2:23861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23861) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a74944d99a68efc).

  <a id="reading-method-capi_2a74944d99a68efc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetBooleanv`](../../docs/core_catalog/bindings/image.lm2#L24603)

  **Call shape [`glGetBooleanv`](../../docs/core_catalog/bindings/image.lm2#L24603):**

  ```lm2
  image.gpu\sdl\glGetBooleanv(input_pname input_params)
  ```

  Source: [SDL_opengl.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-847) · [LMX adapter: image.lm2:24595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24595) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b785777db3c81cc5).

  <a id="reading-method-capi_b785777db3c81cc5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetDoubleIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L23908)

  **Call shape [`glGetDoubleIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L23908):**

  ```lm2
  image.gpu\sdl\glGetDoubleIndexedvEXT(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:7432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7432) · [LMX adapter: image.lm2:23898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23898) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24399e151d394652).

  <a id="reading-method-capi_24399e151d394652"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetDoublei_v`](../../docs/core_catalog/bindings/image.lm2#L23916)

  **Call shape [`glGetDoublei_v`](../../docs/core_catalog/bindings/image.lm2#L23916):**

  ```lm2
  image.gpu\sdl\glGetDoublei_v(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2317) · [LMX adapter: image.lm2:23898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23898) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a9d91bb1db21a9b8).

  <a id="reading-method-capi_a9d91bb1db21a9b8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetDoublei_vEXT`](../../docs/core_catalog/bindings/image.lm2#L23894)

  **Call shape [`glGetDoublei_vEXT`](../../docs/core_catalog/bindings/image.lm2#L23894):**

  ```lm2
  image.gpu\sdl\glGetDoublei_vEXT(input_pname input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7519) · [LMX adapter: image.lm2:23884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23884) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d728b30c36e0806c).

  <a id="reading-method-capi_d728b30c36e0806c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetDoublev`](../../docs/core_catalog/bindings/image.lm2#L24641)

  **Call shape [`glGetDoublev`](../../docs/core_catalog/bindings/image.lm2#L24641):**

  ```lm2
  image.gpu\sdl\glGetDoublev(input_pname input_params)
  ```

  Source: [SDL_opengl.h:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-849) · [LMX adapter: image.lm2:24633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24633) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a51ed5aee7bd4d70).

  <a id="reading-method-capi_a51ed5aee7bd4d70"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetFixedvOES`](../../docs/core_catalog/bindings/image.lm2#L24664)

  **Call shape [`glGetFixedvOES`](../../docs/core_catalog/bindings/image.lm2#L24664):**

  ```lm2
  image.gpu\sdl\glGetFixedvOES(input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:5535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5535) · [LMX adapter: image.lm2:24657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24657) · [gl.xml:13650](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13650)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4589fe4bfd740e82).

  <a id="reading-method-capi_4589fe4bfd740e82"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetFloatIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L23985)

  **Call shape [`glGetFloatIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L23985):**

  ```lm2
  image.gpu\sdl\glGetFloatIndexedvEXT(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:7431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7431) · [LMX adapter: image.lm2:23975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23975) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39c5b7df00d330ea).

  <a id="reading-method-capi_39c5b7df00d330ea"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetFloati_v`](../../docs/core_catalog/bindings/image.lm2#L23993)

  **Call shape [`glGetFloati_v`](../../docs/core_catalog/bindings/image.lm2#L23993):**

  ```lm2
  image.gpu\sdl\glGetFloati_v(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2316) · [LMX adapter: image.lm2:23975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23975) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa86b8bf00dc24e9).

  <a id="reading-method-capi_aa86b8bf00dc24e9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetFloati_vEXT`](../../docs/core_catalog/bindings/image.lm2#L23951)

  **Call shape [`glGetFloati_vEXT`](../../docs/core_catalog/bindings/image.lm2#L23951):**

  ```lm2
  image.gpu\sdl\glGetFloati_vEXT(input_pname input_index input_params)
  ```

  Source: [SDL_opengl_glext.h:7518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7518) · [LMX adapter: image.lm2:23941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23941) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fcce6350b55086a0).

  <a id="reading-method-capi_fcce6350b55086a0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetFloati_vNV`](../../docs/core_catalog/bindings/image.lm2#L24007)

  **Call shape [`glGetFloati_vNV`](../../docs/core_catalog/bindings/image.lm2#L24007):**

  ```lm2
  image.gpu\sdl\glGetFloati_vNV(input_target input_index input_data)
  ```

  Source: [SDL_opengles2_gl2ext.h:3744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3744) · [LMX adapter: image.lm2:23997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23997) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4cb6a29ded258858).

  <a id="reading-method-capi_4cb6a29ded258858"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetFloati_vOES`](../../docs/core_catalog/bindings/image.lm2#L24015)

  **Call shape [`glGetFloati_vOES`](../../docs/core_catalog/bindings/image.lm2#L24015):**

  ```lm2
  image.gpu\sdl\glGetFloati_vOES(input_target input_index input_data)
  ```

  Source: [SDL_opengles2_gl2ext.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-784) · [LMX adapter: image.lm2:23997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-23997) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a3659b6f73140ec).

  <a id="reading-method-capi_3a3659b6f73140ec"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetFloatv`](../../docs/core_catalog/bindings/image.lm2#L24729)

  **Call shape [`glGetFloatv`](../../docs/core_catalog/bindings/image.lm2#L24729):**

  ```lm2
  image.gpu\sdl\glGetFloatv(input_pname input_params)
  ```

  Source: [SDL_opengl.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-851) · [LMX adapter: image.lm2:24721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24721) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f52d410ffbd24d7).

  <a id="reading-method-capi_1f52d410ffbd24d7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetFragDataIndex`](../../docs/core_catalog/bindings/image.lm2#L42064)

  **Call shape [`glGetFragDataIndex`](../../docs/core_catalog/bindings/image.lm2#L42064):**

  ```lm2
  image.gpu\sdl\glGetFragDataIndex(input_program input_name)
  ```

  Source: [SDL_opengl_glext.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1869) · [LMX adapter: image.lm2:42050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42050) · [gl.xml:13699](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13699)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78bd1a6eb729b93c).

  <a id="reading-method-capi_78bd1a6eb729b93c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetFragDataIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L42111)

  **Call shape [`glGetFragDataIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L42111):**

  ```lm2
  image.gpu\sdl\glGetFragDataIndexEXT(input_program input_name)
  ```

  Source: [SDL_opengles2_gl2ext.h:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1137) · [LMX adapter: image.lm2:42104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42104) · [gl.xml:13704](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13704)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f24e0e99b0a47c6).

  <a id="reading-method-capi_3f24e0e99b0a47c6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetHandleARB`](../../docs/core_catalog/bindings/image.lm2#L5937)

  **Call shape [`glGetHandleARB`](../../docs/core_catalog/bindings/image.lm2#L5937):**

  ```lm2
  image.gpu\sdl\glGetHandleARB(input_pname)
  ```

  <a id="worked-capi_cfa098b432ccc1ea"></a>
  **LMX example · `glGetHandleARB`**

  Collect the inputs of `glGetHandleARB` in one method description.

  ```lm2
  ReadGlGetHandleARB:
      pname :image.gpu\sdl\GLenum
      return: image.gpu\sdl\GLAPI_GLhandleARB_APIENTRY
      run:
          return: image.gpu\sdl\glGetHandleARB(pname)
  ```

  Calling `run` yields a `GLAPI_GLhandleARB_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl_glext.h:4451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4451) · [LMX adapter: image.lm2:5932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5932)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cfa098b432ccc1ea).

  <a id="reading-method-capi_cfa098b432ccc1ea"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetInfoLogARB`](../../docs/core_catalog/bindings/image.lm2#L26165)

  **Call shape [`glGetInfoLogARB`](../../docs/core_catalog/bindings/image.lm2#L26165):**

  ```lm2
  image.gpu\sdl\glGetInfoLogARB(input_obj input_maxLength input_length input_infoLog)
  ```

  Source: [SDL_opengl_glext.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4482) · [LMX adapter: image.lm2:26154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26154) · [gl.xml:13900](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13900)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2bea27df27f6578e).

  <a id="reading-method-capi_2bea27df27f6578e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetInteger64i_v`](../../docs/core_catalog/bindings/image.lm2#L24106)

  **Call shape [`glGetInteger64i_v`](../../docs/core_catalog/bindings/image.lm2#L24106):**

  ```lm2
  image.gpu\sdl\glGetInteger64i_v(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:1781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1781) · [LMX adapter: image.lm2:24096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24096) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_75d5434c2729a1d5).

  <a id="reading-method-capi_75d5434c2729a1d5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetInteger64v`](../../docs/core_catalog/bindings/image.lm2#L24794)

  **Call shape [`glGetInteger64v`](../../docs/core_catalog/bindings/image.lm2#L24794):**

  ```lm2
  image.gpu\sdl\glGetInteger64v(input_pname input_data)
  ```

  Source: [SDL_opengl_glext.h:1779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1779) · [LMX adapter: image.lm2:24786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24786) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5653ecf5db8fa12).

  <a id="reading-method-capi_d5653ecf5db8fa12"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetInteger64vAPPLE`](../../docs/core_catalog/bindings/image.lm2#L24818)

  **Call shape [`glGetInteger64vAPPLE`](../../docs/core_catalog/bindings/image.lm2#L24818):**

  ```lm2
  image.gpu\sdl\glGetInteger64vAPPLE(input_pname input_params)
  ```

  Source: [SDL_opengles2_gl2ext.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1017) · [LMX adapter: image.lm2:24810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24810) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27fc76203dc0b3e9).

  <a id="reading-method-capi_27fc76203dc0b3e9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetInteger64vEXT`](../../docs/core_catalog/bindings/image.lm2#L24806)

  **Call shape [`glGetInteger64vEXT`](../../docs/core_catalog/bindings/image.lm2#L24806):**

  ```lm2
  image.gpu\sdl\glGetInteger64vEXT(input_pname input_data)
  ```

  Source: [SDL_opengles2_gl2ext.h:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1307) · [LMX adapter: image.lm2:24798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24798) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6ea739eb0be3aae6).

  <a id="reading-method-capi_6ea739eb0be3aae6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetIntegerIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L24050)

  **Call shape [`glGetIntegerIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L24050):**

  ```lm2
  image.gpu\sdl\glGetIntegerIndexedvEXT(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:7437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7437) · [LMX adapter: image.lm2:24040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24040) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4268b7ffdb7c75d8).

  <a id="reading-method-capi_4268b7ffdb7c75d8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetIntegeri_v`](../../docs/core_catalog/bindings/image.lm2#L24058)

  **Call shape [`glGetIntegeri_v`](../../docs/core_catalog/bindings/image.lm2#L24058):**

  ```lm2
  image.gpu\sdl\glGetIntegeri_v(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1504) · [LMX adapter: image.lm2:24040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24040) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6edb090d87855b2f).

  <a id="reading-method-capi_6edb090d87855b2f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetIntegeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L24071)

  **Call shape [`glGetIntegeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L24071):**

  ```lm2
  image.gpu\sdl\glGetIntegeri_vEXT(input_target input_index input_data)
  ```

  Source: [SDL_opengles2_gl2ext.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1672) · [LMX adapter: image.lm2:24062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24062) · [gl.xml:13948](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13948)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_86b7fe368634c3d8).

  <a id="reading-method-capi_86b7fe368634c3d8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetIntegerui64i_vNV`](../../docs/core_catalog/bindings/image.lm2#L24181)

  **Call shape [`glGetIntegerui64i_vNV`](../../docs/core_catalog/bindings/image.lm2#L24181):**

  ```lm2
  image.gpu\sdl\glGetIntegerui64i_vNV(input_value input_index input_result)
  ```

  Source: [SDL_opengl_glext.h:11928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11928) · [LMX adapter: image.lm2:24172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24172) · [gl.xml:13954](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13954)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c007a7505aafd70).

  <a id="reading-method-capi_3c007a7505aafd70"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetIntegerui64vNV`](../../docs/core_catalog/bindings/image.lm2#L24856)

  **Call shape [`glGetIntegerui64vNV`](../../docs/core_catalog/bindings/image.lm2#L24856):**

  ```lm2
  image.gpu\sdl\glGetIntegerui64vNV(input_value input_result)
  ```

  Source: [SDL_opengl_glext.h:11400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11400) · [LMX adapter: image.lm2:24849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24849) · [gl.xml:13960](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13960)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_692c02be82fb0035).

  <a id="reading-method-capi_692c02be82fb0035"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetIntegerv`](../../docs/core_catalog/bindings/image.lm2#L24781)

  **Call shape [`glGetIntegerv`](../../docs/core_catalog/bindings/image.lm2#L24781):**

  ```lm2
  image.gpu\sdl\glGetIntegerv(input_pname input_params)
  ```

  Source: [SDL_opengl.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-853) · [LMX adapter: image.lm2:24773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24773) · [glGet.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGet.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e59f2ac1ea2fe3fc).

  <a id="reading-method-capi_e59f2ac1ea2fe3fc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetInternalformati64v`](../../docs/core_catalog/bindings/image.lm2#L13077)

  **Call shape [`glGetInternalformati64v`](../../docs/core_catalog/bindings/image.lm2#L13077):**

  ```lm2
  image.gpu\sdl\glGetInternalformati64v(input_target input_internalformat input_pname input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:2776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2776) · [LMX adapter: image.lm2:13062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13062) · [glGetInternalformat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetInternalformat.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a120f37fe03c960b).

  <a id="reading-method-capi_a120f37fe03c960b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetInternalformativ`](../../docs/core_catalog/bindings/image.lm2#L13057)

  **Call shape [`glGetInternalformativ`](../../docs/core_catalog/bindings/image.lm2#L13057):**

  ```lm2
  image.gpu\sdl\glGetInternalformativ(input_target input_internalformat input_pname input_count input_params)
  ```

  Source: [SDL_opengl_glext.h:2451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2451) · [LMX adapter: image.lm2:13042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-13042) · [glGetInternalformat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetInternalformat.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f93326311622dc9).

  <a id="reading-method-capi_8f93326311622dc9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L16176)

  **Call shape [`glGetMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L16176):**

  ```lm2
  image.gpu\sdl\glGetMapParameterfvNV(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:10230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10230) · [LMX adapter: image.lm2:16128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16128)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_70e407c056276ac2).

  <a id="reading-method-capi_70e407c056276ac2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L16479)

  **Call shape [`glGetMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L16479):**

  ```lm2
  image.gpu\sdl\glGetMapParameterivNV(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:10229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10229) · [LMX adapter: image.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16400)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d2ec76366a54ce35).

  <a id="reading-method-capi_d2ec76366a54ce35"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMapdv`](../../docs/core_catalog/bindings/image.lm2#L15938)

  **Call shape [`glGetMapdv`](../../docs/core_catalog/bindings/image.lm2#L15938):**

  ```lm2
  image.gpu\sdl\glGetMapdv(input_target input_query input_v)
  ```

  Source: [SDL_opengl.h:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1420) · [LMX adapter: image.lm2:15925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15925) · [glGetMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_59869dbff33b80c2).

  <a id="reading-method-capi_59869dbff33b80c2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMapfv`](../../docs/core_catalog/bindings/image.lm2#L16280)

  **Call shape [`glGetMapfv`](../../docs/core_catalog/bindings/image.lm2#L16280):**

  ```lm2
  image.gpu\sdl\glGetMapfv(input_target input_query input_v)
  ```

  Source: [SDL_opengl.h:1421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1421) · [LMX adapter: image.lm2:16267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16267) · [glGetMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53a78ea1c4db4c9c).

  <a id="reading-method-capi_53a78ea1c4db4c9c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMapiv`](../../docs/core_catalog/bindings/image.lm2#L16692)

  **Call shape [`glGetMapiv`](../../docs/core_catalog/bindings/image.lm2#L16692):**

  ```lm2
  image.gpu\sdl\glGetMapiv(input_target input_query input_v)
  ```

  Source: [SDL_opengl.h:1422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-1422) · [LMX adapter: image.lm2:16679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16679) · [glGetMap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMap.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_184e9a5efd320591).

  <a id="reading-method-capi_184e9a5efd320591"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMapxvOES`](../../docs/core_catalog/bindings/image.lm2#L16008)

  **Call shape [`glGetMapxvOES`](../../docs/core_catalog/bindings/image.lm2#L16008):**

  ```lm2
  image.gpu\sdl\glGetMapxvOES(input_target input_query input_v)
  ```

  Source: [SDL_opengl_glext.h:5577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5577) · [LMX adapter: image.lm2:16000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16000) · [gl.xml:14133](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14133)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53175003e11fc451).

  <a id="reading-method-capi_53175003e11fc451"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMinmax`](../../docs/core_catalog/bindings/image.lm2#L12310)

  **Call shape [`glGetMinmax`](../../docs/core_catalog/bindings/image.lm2#L12310):**

  ```lm2
  image.gpu\sdl\glGetMinmax(input_target input_reset input_format input_types input_values)
  ```

  Source: [SDL_opengl.h:2429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2429) · [LMX adapter: image.lm2:12291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12291) · [glGetMinmax.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMinmax.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b448011cdbb7c9ef).

  <a id="reading-method-capi_b448011cdbb7c9ef"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L12263)

  **Call shape [`glGetMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L12263):**

  ```lm2
  image.gpu\sdl\glGetMinmaxEXT(input_target input_reset input_format input_type input_values)
  ```

  Source: [SDL_opengl_glext.h:7972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7972) · [LMX adapter: image.lm2:12242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12242) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bde0f2d8816c239b).

  <a id="reading-method-capi_bde0f2d8816c239b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMinmaxParameterfv`](../../docs/core_catalog/bindings/image.lm2#L16233)

  **Call shape [`glGetMinmaxParameterfv`](../../docs/core_catalog/bindings/image.lm2#L16233):**

  ```lm2
  image.gpu\sdl\glGetMinmaxParameterfv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2433) · [LMX adapter: image.lm2:16194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16194) · [glGetMinmaxParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMinmaxParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad167bcf914e6d95).

  <a id="reading-method-capi_ad167bcf914e6d95"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMinmaxParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L16183)

  **Call shape [`glGetMinmaxParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L16183):**

  ```lm2
  image.gpu\sdl\glGetMinmaxParameterfvEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7973) · [LMX adapter: image.lm2:16128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16128)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f38e407db84aa35).

  <a id="reading-method-capi_5f38e407db84aa35"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMinmaxParameteriv`](../../docs/core_catalog/bindings/image.lm2#L16615)

  **Call shape [`glGetMinmaxParameteriv`](../../docs/core_catalog/bindings/image.lm2#L16615):**

  ```lm2
  image.gpu\sdl\glGetMinmaxParameteriv(input_target input_pname input_params)
  ```

  Source: [SDL_opengl.h:2436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-2436) · [LMX adapter: image.lm2:16576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16576) · [glGetMinmaxParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetMinmaxParameter.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_395f06c24952bdd8).

  <a id="reading-method-capi_395f06c24952bdd8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetMinmaxParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L16486)

  **Call shape [`glGetMinmaxParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L16486):**

  ```lm2
  image.gpu\sdl\glGetMinmaxParameterivEXT(input_target input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:7974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7974) · [LMX adapter: image.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-16400)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76ec04a4df6fd07b).

  <a id="reading-method-capi_76ec04a4df6fd07b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetObjectParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L26107)

  **Call shape [`glGetObjectParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L26107):**

  ```lm2
  image.gpu\sdl\glGetObjectParameterfvARB(input_obj input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:4480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4480) · [LMX adapter: image.lm2:26098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26098) · [gl.xml:14529](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14529)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ef74ff3b93dc5823).

  <a id="reading-method-capi_ef74ff3b93dc5823"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetObjectParameterivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L22824)

  **Call shape [`glGetObjectParameterivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L22824):**

  ```lm2
  image.gpu\sdl\glGetObjectParameterivAPPLE(input_objectType input_name input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:6210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6210) · [LMX adapter: image.lm2:22813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22813) · [gl.xml:14535](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14535)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d02211b8814166c0).

  <a id="reading-method-capi_d02211b8814166c0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetObjectParameterivARB`](../../docs/core_catalog/bindings/image.lm2#L26121)

  **Call shape [`glGetObjectParameterivARB`](../../docs/core_catalog/bindings/image.lm2#L26121):**

  ```lm2
  image.gpu\sdl\glGetObjectParameterivARB(input_obj input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:4481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4481) · [LMX adapter: image.lm2:26112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-26112) · [gl.xml:14542](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14542)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ac79d96647af90b2).

  <a id="reading-method-capi_ac79d96647af90b2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetPerfCounterInfoINTEL`](../../docs/core_catalog/bindings/image.lm2#L41721)

  **Call shape [`glGetPerfCounterInfoINTEL`](../../docs/core_catalog/bindings/image.lm2#L41721):**

  ```lm2
  image.gpu\sdl\glGetPerfCounterInfoINTEL(input_queryId input_counterId input_counterNameLength input_counterName input_counterDescLength input_counterDesc input_counterOffset input_counterDataSize input_counterTypeEnum input_counterDataTypeEnum input_rawCounterMaxValue)
  ```

  Source: [SDL_opengl_glext.h:9652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9652) · [LMX adapter: image.lm2:41701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41701) · [gl.xml:14662](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14662)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f21b57ff3483819f).

  <a id="reading-method-capi_f21b57ff3483819f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetStageIndexNV`](../../docs/core_catalog/bindings/image.lm2#L6054)

  **Call shape [`glGetStageIndexNV`](../../docs/core_catalog/bindings/image.lm2#L6054):**

  ```lm2
  image.gpu\sdl\glGetStageIndexNV(input_shadertype)
  ```

  Source: [SDL_opengl_glext.h:10041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10041) · [LMX adapter: image.lm2:6049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6049) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e98c9e850ec58a53).

  <a id="reading-method-capi_e98c9e850ec58a53"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetUnsignedBytei_vEXT`](../../docs/core_catalog/bindings/image.lm2#L24120)

  **Call shape [`glGetUnsignedBytei_vEXT`](../../docs/core_catalog/bindings/image.lm2#L24120):**

  ```lm2
  image.gpu\sdl\glGetUnsignedBytei_vEXT(input_target input_index input_data)
  ```

  Source: [SDL_opengl_glext.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8075) · [LMX adapter: image.lm2:24111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24111) · [gl.xml:15915](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15915)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90eb663c9feb25de).

  <a id="reading-method-capi_90eb663c9feb25de"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetUnsignedBytevEXT`](../../docs/core_catalog/bindings/image.lm2#L24830)

  **Call shape [`glGetUnsignedBytevEXT`](../../docs/core_catalog/bindings/image.lm2#L24830):**

  ```lm2
  image.gpu\sdl\glGetUnsignedBytevEXT(input_pname input_data)
  ```

  Source: [SDL_opengl_glext.h:8074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8074) · [LMX adapter: image.lm2:24823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-24823) · [gl.xml:15910](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15910)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4f15e21583c74f26).

  <a id="reading-method-capi_4f15e21583c74f26"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVideoi64vNV`](../../docs/core_catalog/bindings/image.lm2#L34279)

  **Call shape [`glGetVideoi64vNV`](../../docs/core_catalog/bindings/image.lm2#L34279):**

  ```lm2
  image.gpu\sdl\glGetVideoi64vNV(input_video_slot input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11166) · [LMX adapter: image.lm2:34270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34270) · [gl.xml:16194](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16194)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_60223b5561a83f7a).

  <a id="reading-method-capi_60223b5561a83f7a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVideoivNV`](../../docs/core_catalog/bindings/image.lm2#L34193)

  **Call shape [`glGetVideoivNV`](../../docs/core_catalog/bindings/image.lm2#L34193):**

  ```lm2
  image.gpu\sdl\glGetVideoivNV(input_video_slot input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11164) · [LMX adapter: image.lm2:34184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34184) · [gl.xml:16200](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16200)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ead5e78a8955e0a).

  <a id="reading-method-capi_5ead5e78a8955e0a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVideoui64vNV`](../../docs/core_catalog/bindings/image.lm2#L34535)

  **Call shape [`glGetVideoui64vNV`](../../docs/core_catalog/bindings/image.lm2#L34535):**

  ```lm2
  image.gpu\sdl\glGetVideoui64vNV(input_video_slot input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11167) · [LMX adapter: image.lm2:34526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34526) · [gl.xml:16206](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16206)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d7d6acf832acd06).

  <a id="reading-method-capi_7d7d6acf832acd06"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVideouivNV`](../../docs/core_catalog/bindings/image.lm2#L34446)

  **Call shape [`glGetVideouivNV`](../../docs/core_catalog/bindings/image.lm2#L34446):**

  ```lm2
  image.gpu\sdl\glGetVideouivNV(input_video_slot input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11165) · [LMX adapter: image.lm2:34437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34437) · [gl.xml:16212](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16212)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e26051c6b747af55).

  <a id="reading-method-capi_e26051c6b747af55"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetVkProcAddrNV`](../../docs/core_catalog/bindings/image.lm2#L46878)

  **Call shape [`glGetVkProcAddrNV`](../../docs/core_catalog/bindings/image.lm2#L46878):**

  ```lm2
  image.gpu\sdl\glGetVkProcAddrNV(input_name)
  ```

  Source: [SDL_opengl_glext.h:10182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10182) · [LMX adapter: image.lm2:46873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46873) · [gl.xml:29710](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29710)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2fe065a8399d5f68).

  <a id="reading-method-capi_2fe065a8399d5f68"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnMapdv`](../../docs/core_catalog/bindings/image.lm2#L15243)

  **Call shape [`glGetnMapdv`](../../docs/core_catalog/bindings/image.lm2#L15243):**

  ```lm2
  image.gpu\sdl\glGetnMapdv(input_target input_query input_bufSize input_v)
  ```

  Source: [SDL_opengl_glext.h:3126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3126) · [LMX adapter: image.lm2:15233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15233) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_549289d9cf88a044).

  <a id="reading-method-capi_549289d9cf88a044"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnMapdvARB`](../../docs/core_catalog/bindings/image.lm2#L15251)

  **Call shape [`glGetnMapdvARB`](../../docs/core_catalog/bindings/image.lm2#L15251):**

  ```lm2
  image.gpu\sdl\glGetnMapdvARB(input_target input_query input_bufSize input_v)
  ```

  Source: [SDL_opengl_glext.h:4267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4267) · [LMX adapter: image.lm2:15233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15233) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5dd8429a27e5f220).

  <a id="reading-method-capi_5dd8429a27e5f220"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnMapfv`](../../docs/core_catalog/bindings/image.lm2#L15266)

  **Call shape [`glGetnMapfv`](../../docs/core_catalog/bindings/image.lm2#L15266):**

  ```lm2
  image.gpu\sdl\glGetnMapfv(input_target input_query input_bufSize input_v)
  ```

  Source: [SDL_opengl_glext.h:3127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3127) · [LMX adapter: image.lm2:15256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15256) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c4c452aaa87db29c).

  <a id="reading-method-capi_c4c452aaa87db29c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnMapfvARB`](../../docs/core_catalog/bindings/image.lm2#L15274)

  **Call shape [`glGetnMapfvARB`](../../docs/core_catalog/bindings/image.lm2#L15274):**

  ```lm2
  image.gpu\sdl\glGetnMapfvARB(input_target input_query input_bufSize input_v)
  ```

  Source: [SDL_opengl_glext.h:4268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4268) · [LMX adapter: image.lm2:15256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15256) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fea42da6e1a3ca73).

  <a id="reading-method-capi_fea42da6e1a3ca73"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnMapiv`](../../docs/core_catalog/bindings/image.lm2#L15289)

  **Call shape [`glGetnMapiv`](../../docs/core_catalog/bindings/image.lm2#L15289):**

  ```lm2
  image.gpu\sdl\glGetnMapiv(input_target input_query input_bufSize input_v)
  ```

  Source: [SDL_opengl_glext.h:3128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3128) · [LMX adapter: image.lm2:15279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15279) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f3f19c3d89a6af7).

  <a id="reading-method-capi_8f3f19c3d89a6af7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnMapivARB`](../../docs/core_catalog/bindings/image.lm2#L15297)

  **Call shape [`glGetnMapivARB`](../../docs/core_catalog/bindings/image.lm2#L15297):**

  ```lm2
  image.gpu\sdl\glGetnMapivARB(input_target input_query input_bufSize input_v)
  ```

  Source: [SDL_opengl_glext.h:4269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4269) · [LMX adapter: image.lm2:15279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-15279) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f6c8f6c9ce896898).

  <a id="reading-method-capi_f6c8f6c9ce896898"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnMinmax`](../../docs/core_catalog/bindings/image.lm2#L12227)

  **Call shape [`glGetnMinmax`](../../docs/core_catalog/bindings/image.lm2#L12227):**

  ```lm2
  image.gpu\sdl\glGetnMinmax(input_target input_reset input_format input_type input_bufSize input_values)
  ```

  Source: [SDL_opengl_glext.h:3137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3137) · [LMX adapter: image.lm2:12193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12193) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d30e321c933474f9).

  <a id="reading-method-capi_d30e321c933474f9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetnMinmaxARB`](../../docs/core_catalog/bindings/image.lm2#L12237)

  **Call shape [`glGetnMinmaxARB`](../../docs/core_catalog/bindings/image.lm2#L12237):**

  ```lm2
  image.gpu\sdl\glGetnMinmaxARB(input_target input_reset input_format input_type input_bufSize input_values)
  ```

  Source: [SDL_opengl_glext.h:4278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-4278) · [LMX adapter: image.lm2:12193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12193) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe7ae71d09c90c70).

  <a id="reading-method-capi_fe7ae71d09c90c70"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsNameAMD`](../../docs/core_catalog/bindings/image.lm2#L22209)

  **Call shape [`glIsNameAMD`](../../docs/core_catalog/bindings/image.lm2#L22209):**

  ```lm2
  image.gpu\sdl\glIsNameAMD(input_identifier input_name)
  ```

  Source: [SDL_opengl_glext.h:5935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5935) · [LMX adapter: image.lm2:22202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22202) · [gl.xml:16960](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16960)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2197c95ff40548af).

  <a id="reading-method-capi_2197c95ff40548af"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_get_context`](../../docs/core_catalog/bindings/image.lm2#L56152)

  **Call shape [`sgl_get_context`](../../docs/core_catalog/bindings/image.lm2#L56152):**

  ```lm2
  image.gpu\sokol\sgl_get_context()
  ```

  **Implementation in header:** [sokol_gl.h:3767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3767) · [LMX adapter: image.lm2:56142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56142)

  Source: [sokol_gl.h:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-843) · [LMX adapter: image.lm2:56142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56142)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_959fe8d6c4661cbd).

  <a id="reading-method-capi_959fe8d6c4661cbd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-commands-lifetime"></a>
### Context setup and shutdown

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `desc`, `view` | Graphics context, its configuration or resource view. Setup/Make takes a description; Destroy/Shutdown ends the corresponding state. |

- [`image.gpu\scb_setup`](../../docs/core_catalog/bindings/image.lm2#L56489)

  setup sokol-cmdbuf

  **Call shape [`scb_setup`](../../docs/core_catalog/bindings/image.lm2#L56489):**

  ```lm2
  image.gpu\sokol\scb_setup(input_desc)
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1254) · [LMX adapter: image.lm2:56484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56484)

  Source: [sokol_cmdbuf.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-403) · [LMX adapter: image.lm2:56484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56484) · [sokol_cmdbuf.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-404) · [LMX adapter: image.lm2:56484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56484)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f2d045ae349cc935).

  <a id="reading-method-capi_f2d045ae349cc935"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\scb_shutdown`](../../docs/core_catalog/bindings/image.lm2#L56226)

  shutdown sokol-cmdbuf

  **Call shape [`scb_shutdown`](../../docs/core_catalog/bindings/image.lm2#L56226):**

  ```lm2
  image.gpu\sokol\scb_shutdown()
  ```

  **Implementation in header:** [sokol_cmdbuf.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1263) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_cmdbuf.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-405) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185) · [sokol_cmdbuf.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-406) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2688487161835955).

  <a id="reading-method-capi_2688487161835955"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_alloc_view`](../../docs/core_catalog/bindings/image.lm2#L56139)

  **Call shape [`sg_alloc_view`](../../docs/core_catalog/bindings/image.lm2#L56139):**

  ```lm2
  image.gpu\sokol\sg_alloc_view()
  ```

  **Implementation in header:** [sokol_gfx.h:28950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28950) · [LMX adapter: image.lm2:56134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56134)

  Source: [sokol_gfx.h:6396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6396) · [LMX adapter: image.lm2:56134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56134)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_20c05f0bb70312b2).

  <a id="reading-method-capi_20c05f0bb70312b2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_dealloc_view`](../../docs/core_catalog/bindings/image.lm2#L57705)

  **Call shape [`sg_dealloc_view`](../../docs/core_catalog/bindings/image.lm2#L57705):**

  ```lm2
  image.gpu\sokol\sg_dealloc_view(input_view)
  ```

  **Implementation in header:** [sokol_gfx.h:29022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29022) · [LMX adapter: image.lm2:57701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57701)

  Source: [sokol_gfx.h:6402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6402) · [LMX adapter: image.lm2:57701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57701)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_549f65daf73ae24c).

  <a id="reading-method-capi_549f65daf73ae24c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_destroy_view`](../../docs/core_catalog/bindings/image.lm2#L57710)

  **Call shape [`sg_destroy_view`](../../docs/core_catalog/bindings/image.lm2#L57710):**

  ```lm2
  image.gpu\sokol\sg_destroy_view(input_view)
  ```

  **Implementation in header:** [sokol_gfx.h:29505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29505) · [LMX adapter: image.lm2:57701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57701)

  Source: [sokol_gfx.h:6308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6308) · [LMX adapter: image.lm2:57701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57701)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fef051df395644fd).

  <a id="reading-method-capi_fef051df395644fd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_fail_view`](../../docs/core_catalog/bindings/image.lm2#L57715)

  **Call shape [`sg_fail_view`](../../docs/core_catalog/bindings/image.lm2#L57715):**

  ```lm2
  image.gpu\sokol\sg_fail_view(input_view)
  ```

  **Implementation in header:** [sokol_gfx.h:29280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29280) · [LMX adapter: image.lm2:57701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57701)

  Source: [sokol_gfx.h:6420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6420) · [LMX adapter: image.lm2:57701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57701)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c95080c32278c875).

  <a id="reading-method-capi_c95080c32278c875"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_init_view`](../../docs/core_catalog/bindings/image.lm2#L55452)

  **Call shape [`sg_init_view`](../../docs/core_catalog/bindings/image.lm2#L55452):**

  ```lm2
  image.gpu\sokol\sg_init_view(input_view input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:29115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29115) · [LMX adapter: image.lm2:55446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55446)

  Source: [sokol_gfx.h:6408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6408) · [LMX adapter: image.lm2:55446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55446)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_500ff17eb1bddbbf).

  <a id="reading-method-capi_500ff17eb1bddbbf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_make_view`](../../docs/core_catalog/bindings/image.lm2#L56741)

  **Call shape [`sg_make_view`](../../docs/core_catalog/bindings/image.lm2#L56741):**

  ```lm2
  image.gpu\sokol\sg_make_view(input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:29410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29410) · [LMX adapter: image.lm2:56736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56736)

  Source: [sokol_gfx.h:6302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6302) · [LMX adapter: image.lm2:56736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56736)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c9ca93e6bdaa04fd).

  <a id="reading-method-capi_c9ca93e6bdaa04fd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_setup`](../../docs/core_catalog/bindings/image.lm2#L56625)

  setup and misc functions

  **Call shape [`sg_setup`](../../docs/core_catalog/bindings/image.lm2#L56625):**

  ```lm2
  image.gpu\sokol\sg_setup(input_desc)
  ```

  **Implementation in header:** [sokol_gfx.h:28793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28793) · [LMX adapter: image.lm2:56619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56619)

  Source: [sokol_gfx.h:6285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6285) · [LMX adapter: image.lm2:56619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56619) · [sokol_gfx.h:6286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6286) · [LMX adapter: image.lm2:56619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56619)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5ba4459c1b7e019e).

  <a id="reading-method-capi_5ba4459c1b7e019e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_shutdown`](../../docs/core_catalog/bindings/image.lm2#L56302)

  **Call shape [`sg_shutdown`](../../docs/core_catalog/bindings/image.lm2#L56302):**

  ```lm2
  image.gpu\sokol\sg_shutdown()
  ```

  **Implementation in header:** [sokol_gfx.h:28809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28809) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gfx.h:6287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6287) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_09a464e7d00e3bb1).

  <a id="reading-method-capi_09a464e7d00e3bb1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_uninit_view`](../../docs/core_catalog/bindings/image.lm2#L57720)

  **Call shape [`sg_uninit_view`](../../docs/core_catalog/bindings/image.lm2#L57720):**

  ```lm2
  image.gpu\sokol\sg_uninit_view(input_view)
  ```

  **Implementation in header:** [sokol_gfx.h:29201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-29201) · [LMX adapter: image.lm2:57701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57701)

  Source: [sokol_gfx.h:6414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6414) · [LMX adapter: image.lm2:57701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57701)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b2fa4220d459b45c).

  <a id="reading-method-capi_b2fa4220d459b45c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L57743)

  **Call shape [`sgl_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L57743):**

  ```lm2
  image.gpu\sokol\sgl_destroy_context(input_ctx)
  ```

  **Implementation in header:** [sokol_gl.h:3744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3744) · [LMX adapter: image.lm2:57734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57734)

  Source: [sokol_gl.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-841) · [LMX adapter: image.lm2:57734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57734)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1b036cec16ffaf27).

  <a id="reading-method-capi_1b036cec16ffaf27"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_make_context`](../../docs/core_catalog/bindings/image.lm2#L56793)

  context functions

  **Call shape [`sgl_make_context`](../../docs/core_catalog/bindings/image.lm2#L56793):**

  ```lm2
  image.gpu\sokol\sgl_make_context(input_desc)
  ```

  <a id="worked-capi_2424232952d893dd"></a>
  **LMX example · `sgl_make_context`**

  Collect the inputs of `sgl_make_context` in one method description.

  ```lm2
  ReadSglMakeContext:
      const: desc :@image.gpu\sokol\sgl_context_desc_t
      return: image.gpu\sokol\sgl_context
      run:
          return: image.gpu\sokol\sgl_make_context(desc)
  ```

  Calling `run` yields a `sgl_context` value that another method of the same input type can receive.

  **Implementation in header:** [sokol_gl.h:3739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3739) · [LMX adapter: image.lm2:56786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56786)

  Source: [sokol_gl.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-839) · [LMX adapter: image.lm2:56786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56786) · [sokol_gl.h:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-840) · [LMX adapter: image.lm2:56786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56786)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_2424232952d893dd).

  <a id="reading-method-capi_2424232952d893dd"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_setup`](../../docs/core_catalog/bindings/image.lm2#L56803)

  setup/shutdown/misc

  **Call shape [`sgl_setup`](../../docs/core_catalog/bindings/image.lm2#L56803):**

  ```lm2
  image.gpu\sokol\sgl_setup(input_desc)
  ```

  **Implementation in header:** [sokol_gl.h:3676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3676) · [LMX adapter: image.lm2:56798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56798)

  Source: [sokol_gl.h:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-831) · [LMX adapter: image.lm2:56798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56798) · [sokol_gl.h:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-832) · [LMX adapter: image.lm2:56798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56798)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a220f83c6ade6f9e).

  <a id="reading-method-capi_a220f83c6ade6f9e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_shutdown`](../../docs/core_catalog/bindings/image.lm2#L56412)

  **Call shape [`sgl_shutdown`](../../docs/core_catalog/bindings/image.lm2#L56412):**

  ```lm2
  image.gpu\sokol\sgl_shutdown()
  ```

  **Implementation in header:** [sokol_gl.h:3690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3690) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gl.h:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-833) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_92e388445e1634fc).

  <a id="reading-method-capi_92e388445e1634fc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-commands-storage"></a>
### Allowing object-storage reclamation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `objectType`, `name` | Object kind and ID. |
| `option` | Option allowing backing storage to be discarded or requesting its recovery. The returned state reports whether contents survived. |

- [`image.gpu\glObjectPurgeableAPPLE`](../../docs/core_catalog/bindings/image.lm2#L22683)

  **Call shape [`glObjectPurgeableAPPLE`](../../docs/core_catalog/bindings/image.lm2#L22683):**

  ```lm2
  image.gpu\sdl\glObjectPurgeableAPPLE(input_objectType input_name input_option)
  ```

  <a id="worked-capi_2e67777a98137c46"></a>
  **LMX example · `glObjectPurgeableAPPLE`**

  Collect the inputs of `glObjectPurgeableAPPLE` in one method description.

  ```lm2
  ReadGlObjectPurgeableAPPLE:
      objectType :image.gpu\sdl\GLenum
      name :image.gpu\sdl\GLuint
      option :image.gpu\sdl\GLenum
      return: image.gpu\sdl\GLAPI_GLenum_APIENTRY
      run:
          return: image.gpu\sdl\glObjectPurgeableAPPLE(objectType name option)
  ```

  Calling `run` yields a `GLAPI_GLenum_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl_glext.h:6208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6208) · [LMX adapter: image.lm2:22674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22674) · [gl.xml:19928](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19928)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2e67777a98137c46).

  <a id="reading-method-capi_2e67777a98137c46"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glObjectUnpurgeableAPPLE`](../../docs/core_catalog/bindings/image.lm2#L22690)

  **Call shape [`glObjectUnpurgeableAPPLE`](../../docs/core_catalog/bindings/image.lm2#L22690):**

  ```lm2
  image.gpu\sdl\glObjectUnpurgeableAPPLE(input_objectType input_name input_option)
  ```

  Source: [SDL_opengl_glext.h:6209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6209) · [LMX adapter: image.lm2:22674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-22674) · [gl.xml:19934](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19934)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bead1b42371a10a5).

  <a id="reading-method-capi_bead1b42371a10a5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-commands-submit"></a>
### Submitting recorded commands

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `cb` | Previously recorded command buffer to submit to the GPU. |

- [`image.gpu\scb_submit`](../../docs/core_catalog/bindings/image.lm2#L56941)

  submit command buffer to sokol-gfx and rewind the command buffer (call inside a sokol-gfx pass)

  **Call shape [`scb_submit`](../../docs/core_catalog/bindings/image.lm2#L56941):**

  ```lm2
  image.gpu\sokol\scb_submit(input_cb)
  ```

  <a id="worked-capi_9473501d55c3ffb2"></a>
  **LMX example · `scb_submit`**

  Count calls to `scb_submit` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sokol\scb_submit(cb)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [sokol_cmdbuf.h:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-1445) · [LMX adapter: image.lm2:56924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56924)

  Source: [sokol_cmdbuf.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-412) · [LMX adapter: image.lm2:56924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56924) · [sokol_cmdbuf.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=en#line-413) · [LMX adapter: image.lm2:56924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56924)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9473501d55c3ffb2).

  <a id="reading-method-capi_9473501d55c3ffb2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-commands-trace"></a>
### Tracing API calls

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `trace_hooks` | Sokol call-tracing callbacks. Installation returns the previous callback set. |

- [`image.gpu\sg_install_trace_hooks`](../../docs/core_catalog/bindings/image.lm2#L56731)

  **Call shape [`sg_install_trace_hooks`](../../docs/core_catalog/bindings/image.lm2#L56731):**

  ```lm2
  image.gpu\sokol\sg_install_trace_hooks(input_trace_hooks)
  ```

  <a id="worked-capi_fc707a7d40365aa3"></a>
  **LMX example · `sg_install_trace_hooks`**

  Collect the inputs of `sg_install_trace_hooks` in one method description.

  ```lm2
  ReadSgInstallTraceHooks:
      const: trace_hooks :@image.gpu\sokol\sg_trace_hooks
      return: image.gpu\sokol\sg_trace_hooks
      run:
          return: image.gpu\sokol\sg_install_trace_hooks(trace_hooks)
  ```

  Calling `run` yields a `sg_trace_hooks` value that another method of the same input type can receive.

  **Implementation in header:** [sokol_gfx.h:28901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-28901) · [LMX adapter: image.lm2:56726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56726)

  Source: [sokol_gfx.h:6290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6290) · [LMX adapter: image.lm2:56726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56726) · [sokol_gfx.h:6290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6290) · [LMX adapter: image.lm2:56726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56726)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fc707a7d40365aa3).

  <a id="reading-method-capi_fc707a7d40365aa3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-commands-native"></a>
### Native queue and command encoder

**Arguments**

No arguments: these methods return the WebGPU queue or current compute-pass encoder from the active Sokol context.

- [`image.gpu\sg_wgpu_compute_pass_encoder`](../../docs/core_catalog/bindings/image.lm2#L55704)

  WebGPU: return WGPUComputePassEncoder of current pass (returns 0 when outside pass or in a render pass)

  **Call shape [`sg_wgpu_compute_pass_encoder`](../../docs/core_catalog/bindings/image.lm2#L55704):**

  ```lm2
  image.gpu\sokol\sg_wgpu_compute_pass_encoder()
  ```

  **Implementation in header:** [sokol_gfx.h:30842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30842) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  Source: [sokol_gfx.h:6590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6590) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596) · [sokol_gfx.h:6591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6591) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_b441dc324649bf94).

  <a id="reading-method-capi_b441dc324649bf94"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_wgpu_queue`](../../docs/core_catalog/bindings/image.lm2#L55716)

  WebGPU: return WGPUQueue object

  **Call shape [`sg_wgpu_queue`](../../docs/core_catalog/bindings/image.lm2#L55716):**

  ```lm2
  image.gpu\sokol\sg_wgpu_queue()
  ```

  <a id="worked-capi_c0bac260a452ffbb"></a>
  **LMX example · `sg_wgpu_queue`**

  Save the address returned by `sg_wgpu_queue` and check it before accessing the data.

  ```lm2
  const: address :@ image.gpu\sokol\sg_wgpu_queue()
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [sokol_gfx.h:30818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30818) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  Source: [sokol_gfx.h:6584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6584) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596) · [sokol_gfx.h:6585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6585) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_c0bac260a452ffbb).

  <a id="reading-method-capi_c0bac260a452ffbb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-commands-context"></a>
### Context, layer and queue size

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `layer_id` | Context or layer index whose queue state is queried or drawing is performed. |

- [`image.gpu\sgl_default_context`](../../docs/core_catalog/bindings/image.lm2#L56147)

  **Call shape [`sgl_default_context`](../../docs/core_catalog/bindings/image.lm2#L56147):**

  ```lm2
  image.gpu\sokol\sgl_default_context()
  ```

  **Implementation in header:** [sokol_gl.h:3772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3772) · [LMX adapter: image.lm2:56142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56142)

  Source: [sokol_gl.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-844) · [LMX adapter: image.lm2:56142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56142)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1df259ab971c3aaa).

  <a id="reading-method-capi_1df259ab971c3aaa"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_defaults`](../../docs/core_catalog/bindings/image.lm2#L56339)

  render state functions

  **Call shape [`sgl_defaults`](../../docs/core_catalog/bindings/image.lm2#L56339):**

  ```lm2
  image.gpu\sokol\sgl_defaults()
  ```

  **Implementation in header:** [sokol_gl.h:3870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3870) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_gl.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-861) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185) · [sokol_gl.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-862) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ff35791416f95e1d).

  <a id="reading-method-capi_ff35791416f95e1d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_layer`](../../docs/core_catalog/bindings/image.lm2#L54649)

  **Call shape [`sgl_layer`](../../docs/core_catalog/bindings/image.lm2#L54649):**

  ```lm2
  image.gpu\sokol\sgl_layer(input_layer_id)
  ```

  **Implementation in header:** [sokol_gl.h:3891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3891) · [LMX adapter: image.lm2:54629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54629)

  Source: [sokol_gl.h:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-870) · [LMX adapter: image.lm2:54629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54629) · [sokol_gl.h:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-870) · [LMX adapter: image.lm2:54629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54629)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e7867dcf1ed726f9).

  <a id="reading-method-capi_e7867dcf1ed726f9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_num_vertices`](../../docs/core_catalog/bindings/image.lm2#L55826)

  get information about recorded vertices and commands in current context

  **Call shape [`sgl_num_vertices`](../../docs/core_catalog/bindings/image.lm2#L55826):**

  ```lm2
  image.gpu\sokol\sgl_num_vertices()
  ```

  <a id="worked-capi_1f329286b6de9c34"></a>
  **LMX example · `sgl_num_vertices`**

  Compare the result of `sgl_num_vertices` with a threshold of 16, including the boundary.

  ```lm2
  int:
      measured := image.gpu\sokol\sgl_num_vertices(), atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **Implementation in header:** [sokol_gl.h:3776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3776) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55761)

  Source: [sokol_gl.h:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-846) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55761) · [sokol_gl.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-847) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55761)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_1f329286b6de9c34).

  <a id="reading-method-capi_1f329286b6de9c34"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sgl_set_context`](../../docs/core_catalog/bindings/image.lm2#L57748)

  **Call shape [`sgl_set_context`](../../docs/core_catalog/bindings/image.lm2#L57748):**

  ```lm2
  image.gpu\sokol\sgl_set_context(input_ctx)
  ```

  **Implementation in header:** [sokol_gl.h:3756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-3756) · [LMX adapter: image.lm2:57734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57734)

  Source: [sokol_gl.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_gl.h&lang=en#line-842) · [LMX adapter: image.lm2:57734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57734)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_44240057f52ebd0d).

  <a id="reading-method-capi_44240057f52ebd0d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
