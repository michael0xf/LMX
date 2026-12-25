# GPU synchronization

GPU synchronization — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image.gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2584) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-synchronization"></a>
## GPU synchronization

Submitting a command and completing its work are different events. A fence marks completion of preceding work; polling permits other work to continue, while waiting is needed before reading a dependent result.

For example, after SDL_DownloadFromGPUBuffer, submit the command buffer and acquire a fence. Read the downloaded data once the fence signals, then release the fence.

<a id="family-synchronization-fence"></a>
### Fences and completion waits

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `timeout`, `wait_all` | ClientWaitSync timeout bounds CPU waiting in nanoseconds; WaitSync queues GPU waiting with timeout = TIMEOUT_IGNORED. wait_all requires all SDL fences; otherwise one is sufficient. |
| `device`, `renderer` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `sync`, `fence`, `fences`, `semaphore`, `object`, `name`, `event`, `context`, `external_sync` | Synchronization object: a fence marks completion of preceding commands, while a semaphore connects queues. Arrays specify multiple wait/signal objects. |
| `command_buffer`, `condition`, `flags` | Submitted command buffer, signal condition and wait/creation flags. |
| `n`, `count`, `num_fences`, `fenceObjectCount`, `fenceValueArray`, `semaphoreArray`, `values` | Object count and timeline/semaphore value array. |
| `buffers`, `textures`, `numBufferBarriers`, `numTextureBarriers`, `srcLayouts` | Resources ordered by the semaphore, their counts and source texture layouts. |
| `waitSemaphoreArray`, `waitSemaphoreCount`, `waitValueArray`, `signalSemaphoreArray`, `signalSemaphoreCount`, `signalValueArray` | Semaphores/values to wait on before submission, followed by semaphores/values to signal afterwards. |
| `vkFence`, `vkSemaphore`, `external_sync_type` | Native Vulkan fence/semaphore and imported synchronization-object type. |
| `readGpu`, `srcGpu`, `signalGpu`, `waitGpu`, `waitGpuMask`, `dstGpuMask`, `writeGpuMask` | Read, signal or wait GPU; masks select multiple GPUs. |
| `readBuffer`, `writeBuffer`, `readOffset`, `writeOffset`, `size`, `length`, `markerp` | Copied buffer ranges in bytes and output storage for a completion marker. |
| `srcName`, `dstName`, `texture`, `srcTarget`, `dstTarget`, `srcLevel`, `dstLevel`, `srcX`, `srcY`, `srcZ`, `dstX`, `dstY`, `dstZ`, `srcWidth`, `srcHeight`, `srcDepth` | Source/destination textures, mip levels and copied 3D regions. |
| `pname`, `params`, `vsync` | Selected sync property or frame-swap synchronization interval. |

- [`image.gpu\GetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L45271)

  Get VSync of the given renderer.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L45271):**

  ```lm2
  image.gpu\sdl\GetRenderVSync(input_renderer input_vsync)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetRenderVSync

  </details>

  **C implementation:** [SDL_render.c:5905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-5905)

  Source: [SDL_render.h:2789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2789) · [LMX adapter: image.lm2:45261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45261) · [SDL_render.h:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2804) · [LMX adapter: image.lm2:45261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45261)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cd3ded038299ddc4).

  <a id="reading-method-capi_cd3ded038299ddc4"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\QueryGPUFence`](../../docs/core_catalog/bindings/image.lm2#L43883)

  Checks the status of a fence.

  **Result:** true if the fence is signaled, false if it is not.

  **Call shape [`SDL_QueryGPUFence`](../../docs/core_catalog/bindings/image.lm2#L43883):**

  ```lm2
  image.gpu\sdl\QueryGPUFence(input_device input_fence)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_SubmitGPUCommandBufferAndAcquireFence

  </details>

  **C implementation:** [SDL_gpu.c:3530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3530)

  Source: [SDL_gpu.h:4479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4479) · [LMX adapter: image.lm2:43874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43874) · [SDL_gpu.h:4490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4490) · [LMX adapter: image.lm2:43874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43874)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d5883d15a951661).

  <a id="reading-method-capi_9d5883d15a951661"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\ReleaseGPUFence`](../../docs/core_catalog/bindings/image.lm2#L43894)

  Releases a fence obtained from SDL_SubmitGPUCommandBufferAndAcquireFence.

  **Call shape [`SDL_ReleaseGPUFence`](../../docs/core_catalog/bindings/image.lm2#L43894):**

  ```lm2
  image.gpu\sdl\ReleaseGPUFence(input_device input_fence)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You must not reference the fence after calling this function.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SubmitGPUCommandBufferAndAcquireFence

  </details>

  **C implementation:** [SDL_gpu.c:3546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3546)

  Source: [SDL_gpu.h:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4494) · [LMX adapter: image.lm2:43887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43887) · [SDL_gpu.h:4506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4506) · [LMX adapter: image.lm2:43887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43887)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b507c127b1692701).

  <a id="reading-method-capi_b507c127b1692701"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\SetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L44700)

  Toggle VSync of the given renderer.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L44700):**

  ```lm2
  image.gpu\sdl\SetRenderVSync(input_renderer input_vsync)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When a renderer is created, vsync defaults to SDL_RENDERER_VSYNC_DISABLED.

  The `vsync` parameter can be 1 to synchronize present with every vertical
  refresh, 2 to synchronize present with every second vertical refresh, etc.,
  SDL_RENDERER_VSYNC_ADAPTIVE for late swap tearing (adaptive vsync), or
  SDL_RENDERER_VSYNC_DISABLED to disable. Not every value is supported by
  every driver, so you should check the return value to see whether the
  requested setting is supported.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetRenderVSync

  </details>

  **C implementation:** [SDL_render.c:5865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-5865)

  Source: [SDL_render.h:2761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2761) · [LMX adapter: image.lm2:44691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44691) · [SDL_render.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2784) · [LMX adapter: image.lm2:44691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-44691)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ec625bae9005c477).

  <a id="reading-method-capi_ec625bae9005c477"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\SubmitGPUCommandBufferAndAcquireFence`](../../docs/core_catalog/bindings/image.lm2#L46409)

  Submits a command buffer so its commands can be processed on the GPU, and acquires a fence associated with the command buffer.

  **Result:** a fence associated with the command buffer, or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_SubmitGPUCommandBufferAndAcquireFence`](../../docs/core_catalog/bindings/image.lm2#L46409):**

  ```lm2
  image.gpu\sdl\SubmitGPUCommandBufferAndAcquireFence(input_command_buffer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You must release this fence when it is no longer needed or it will cause a
  leak. It is invalid to use the command buffer after this is called.

  This must be called from the thread the command buffer was acquired on.

  All commands in the submission are guaranteed to begin executing before any
  command in a subsequent submission begins executing.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AcquireGPUCommandBuffer
  sa: SDL_WaitAndAcquireGPUSwapchainTexture
  sa: SDL_AcquireGPUSwapchainTexture
  sa: SDL_SubmitGPUCommandBuffer
  sa: SDL_ReleaseGPUFence

  </details>

  **C implementation:** [SDL_gpu.c:3449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3449)

  Source: [SDL_gpu.h:4391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4391) · [LMX adapter: image.lm2:46400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46400) · [SDL_gpu.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4415) · [LMX adapter: image.lm2:46400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46400)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f90c738c809e1114).

  <a id="reading-method-capi_f90c738c809e1114"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\WaitForGPUFences`](../../docs/core_catalog/bindings/image.lm2#L43831)

  Blocks the thread until the given fences are signaled.

  **Result:** true on success, false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_WaitForGPUFences`](../../docs/core_catalog/bindings/image.lm2#L43831):**

  ```lm2
  image.gpu\sdl\WaitForGPUFences(input_device input_wait_all input_fences input_num_fences)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_SubmitGPUCommandBufferAndAcquireFence
  sa: SDL_WaitForGPUIdle

  </details>

  **C implementation:** [SDL_gpu.c:3506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3506)

  Source: [SDL_gpu.h:4457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4457) · [LMX adapter: image.lm2:43818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43818) · [SDL_gpu.h:4473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4473) · [LMX adapter: image.lm2:43818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43818)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79c4c761f353ac5f).

  <a id="reading-method-capi_79c4c761f353ac5f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\WaitForGPUIdle`](../../docs/core_catalog/bindings/image.lm2#L46483)

  Blocks the thread until the GPU is completely idle.

  **Result:** true on success, false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_WaitForGPUIdle`](../../docs/core_catalog/bindings/image.lm2#L46483):**

  ```lm2
  image.gpu\sdl\WaitForGPUIdle(input_device)
  ```

  <a id="worked-capi_9d8d8e63618c2377"></a>
  **LMX example · `SDL_WaitForGPUIdle`**

  Record the answer from `WaitForGPUIdle` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sdl\WaitForGPUIdle(device)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_WaitForGPUFences

  </details>

  **C implementation:** [SDL_gpu.c:3497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3497)

  Source: [SDL_gpu.h:4443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4443) · [LMX adapter: image.lm2:46476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46476) · [SDL_gpu.h:4454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4454) · [LMX adapter: image.lm2:46476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46476)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d8d8e63618c2377).

  <a id="reading-method-capi_9d8d8e63618c2377"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glAsyncCopyBufferSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L29683)

  **Call shape [`glAsyncCopyBufferSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L29683):**

  ```lm2
  image.gpu\sdl\glAsyncCopyBufferSubDataNVX(input_waitSemaphoreCount input_waitSemaphoreArray input_fenceValueArray input_readGpu input_writeGpuMask input_readBuffer input_writeBuffer input_readOffset input_writeOffset input_size input_signalSemaphoreCount input_signalSemaphoreArray input_signalValueArray)
  ```

  Source: [SDL_opengl_glext.h:9817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9817) · [LMX adapter: image.lm2:29656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29656) · [gl.xml:7375](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7375)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c37fb1684d85df1a).

  <a id="reading-method-capi_c37fb1684d85df1a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glAsyncCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L29728)

  **Call shape [`glAsyncCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L29728):**

  ```lm2
  image.gpu\sdl\glAsyncCopyImageSubDataNVX(input_waitSemaphoreCount input_waitSemaphoreArray input_waitValueArray input_srcGpu input_dstGpuMask input_srcName input_srcTarget input_srcLevel input_srcX input_srcY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_srcWidth input_srcHeight input_srcDepth input_signalSemaphoreCount input_signalSemaphoreArray input_signalValueArray)
  ```

  Source: [SDL_opengl_glext.h:9818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9818) · [LMX adapter: image.lm2:29688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29688) · [gl.xml:7391](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7391)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_01869a3192136318).

  <a id="reading-method-capi_01869a3192136318"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glClientWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L29651)

  **Call shape [`glClientWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L29651):**

  ```lm2
  image.gpu\sdl\glClientWaitSemaphoreui64NVX(input_fenceObjectCount input_semaphoreArray input_fenceValueArray)
  ```

  Source: [SDL_opengl_glext.h:9846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9846) · [LMX adapter: image.lm2:29642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29642) · [gl.xml:8718](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8718)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1dde78b7df065e27).

  <a id="reading-method-capi_1dde78b7df065e27"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L29780)

  **Call shape [`glClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L29780):**

  ```lm2
  image.gpu\sdl\glClientWaitSync(input_sync input_flags input_timeout)
  ```

  Source: [SDL_opengl_glext.h:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1777) · [LMX adapter: image.lm2:29769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29769) · [glClientWaitSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClientWaitSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d8287ad84c6b8f2).

  <a id="reading-method-capi_2d8287ad84c6b8f2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glClientWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29809)

  **Call shape [`glClientWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29809):**

  ```lm2
  image.gpu\sdl\glClientWaitSyncAPPLE(input_sync input_flags input_timeout)
  ```

  Source: [SDL_opengles2_gl2ext.h:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1015) · [LMX adapter: image.lm2:29798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29798) · [glClientWaitSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClientWaitSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e2baadba56e1526).

  <a id="reading-method-capi_9e2baadba56e1526"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCreateProgressFenceNVX`](../../docs/core_catalog/bindings/image.lm2#L45993)

  **Call shape [`glCreateProgressFenceNVX`](../../docs/core_catalog/bindings/image.lm2#L45993):**

  ```lm2
  image.gpu\sdl\glCreateProgressFenceNVX()
  ```

  Source: [SDL_opengl_glext.h:9843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9843) · [LMX adapter: image.lm2:45983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45983)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b38b9560601b3d9e).

  <a id="reading-method-capi_b38b9560601b3d9e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCreateSyncFromCLeventARB`](../../docs/core_catalog/bindings/image.lm2#L45879)

  **Call shape [`glCreateSyncFromCLeventARB`](../../docs/core_catalog/bindings/image.lm2#L45879):**

  ```lm2
  image.gpu\sdl\glCreateSyncFromCLeventARB(input_context input_event input_flags)
  ```

  Source: [SDL_opengl_glext.h:3265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3265) · [LMX adapter: image.lm2:45870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45870) · [gl.xml:10527](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10527)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3845514b233af51).

  <a id="reading-method-capi_f3845514b233af51"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29337)

  **Call shape [`glDeleteFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29337):**

  ```lm2
  image.gpu\sdl\glDeleteFencesAPPLE(input_n input_fences)
  ```

  Source: [SDL_opengl_glext.h:6156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6156) · [LMX adapter: image.lm2:29330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29330) · [gl.xml:10731](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10731)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e5b24e08c02e939).

  <a id="reading-method-capi_7e5b24e08c02e939"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteFencesNV`](../../docs/core_catalog/bindings/image.lm2#L29343)

  **Call shape [`glDeleteFencesNV`](../../docs/core_catalog/bindings/image.lm2#L29343):**

  ```lm2
  image.gpu\sdl\glDeleteFencesNV(input_n input_fences)
  ```

  Source: [SDL_opengl_glext.h:10272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10272) · [LMX adapter: image.lm2:29330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29330) · [gl.xml:10736](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10736)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed45d876d7b71662).

  <a id="reading-method-capi_ed45d876d7b71662"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteSync`](../../docs/core_catalog/bindings/image.lm2#L8464)

  **Call shape [`glDeleteSync`](../../docs/core_catalog/bindings/image.lm2#L8464):**

  ```lm2
  image.gpu\sdl\glDeleteSync(input_sync)
  ```

  Source: [SDL_opengl_glext.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1776) · [LMX adapter: image.lm2:8459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8459) · [glDeleteSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24f7c1b582165854).

  <a id="reading-method-capi_24f7c1b582165854"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8482)

  **Call shape [`glDeleteSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8482):**

  ```lm2
  image.gpu\sdl\glDeleteSyncAPPLE(input_sync)
  ```

  Source: [SDL_opengles2_gl2ext.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1014) · [LMX adapter: image.lm2:8477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8477) · [glDeleteSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8944a9cbdbcdc032).

  <a id="reading-method-capi_8944a9cbdbcdc032"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFenceSync`](../../docs/core_catalog/bindings/image.lm2#L12174)

  **Call shape [`glFenceSync`](../../docs/core_catalog/bindings/image.lm2#L12174):**

  ```lm2
  image.gpu\sdl\glFenceSync(input_condition input_flags)
  ```

  Source: [SDL_opengl_glext.h:1774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1774) · [LMX adapter: image.lm2:12164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12164) · [glFenceSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFenceSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6416908feadfea1d).

  <a id="reading-method-capi_6416908feadfea1d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFenceSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L12188)

  **Call shape [`glFenceSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L12188):**

  ```lm2
  image.gpu\sdl\glFenceSyncAPPLE(input_condition input_flags)
  ```

  Source: [SDL_opengles2_gl2ext.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1012) · [LMX adapter: image.lm2:12178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12178) · [glFenceSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFenceSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e629a654f2c1acac).

  <a id="reading-method-capi_e629a654f2c1acac"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFinish`](../../docs/core_catalog/bindings/image.lm2#L46204)

  **Call shape [`glFinish`](../../docs/core_catalog/bindings/image.lm2#L46204):**

  ```lm2
  image.gpu\sdl\glFinish()
  ```

  Source: [SDL_opengl.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-872) · [LMX adapter: image.lm2:46189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46189)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d225714ffc798553).

  <a id="reading-method-capi_d225714ffc798553"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFinishAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L46352)

  **Call shape [`glFinishAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L46352):**

  ```lm2
  image.gpu\sdl\glFinishAsyncSGIX(input_markerp)
  ```

  Source: [SDL_opengl_glext.h:12582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12582) · [LMX adapter: image.lm2:46347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46347) · [gl.xml:12155](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12155)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7a69bb1e6d17610).

  <a id="reading-method-capi_b7a69bb1e6d17610"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFinishFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8869)

  **Call shape [`glFinishFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8869):**

  ```lm2
  image.gpu\sdl\glFinishFenceAPPLE(input_fence)
  ```

  Source: [SDL_opengl_glext.h:6160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6160) · [LMX adapter: image.lm2:8864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8864) · [gl.xml:12159](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12159)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f6ea32787d580d6).

  <a id="reading-method-capi_3f6ea32787d580d6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFinishFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8874)

  **Call shape [`glFinishFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8874):**

  ```lm2
  image.gpu\sdl\glFinishFenceNV(input_fence)
  ```

  Source: [SDL_opengl_glext.h:10277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10277) · [LMX adapter: image.lm2:8864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8864) · [gl.xml:12163](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12163)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c6556beed8b0bf24).

  <a id="reading-method-capi_c6556beed8b0bf24"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFinishObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L18097)

  **Call shape [`glFinishObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L18097):**

  ```lm2
  image.gpu\sdl\glFinishObjectAPPLE(input_object input_name)
  ```

  Source: [SDL_opengl_glext.h:6162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6162) · [LMX adapter: image.lm2:18090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-18090) · [gl.xml:12168](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12168)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33e9e1963239aacf).

  <a id="reading-method-capi_33e9e1963239aacf"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFinishTextureSUNX`](../../docs/core_catalog/bindings/image.lm2#L46076)

  **Call shape [`glFinishTextureSUNX`](../../docs/core_catalog/bindings/image.lm2#L46076):**

  ```lm2
  image.gpu\sdl\glFinishTextureSUNX()
  ```

  Source: [SDL_opengl_glext.h:13027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13027) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3f9d4a2a494d007).

  <a id="reading-method-capi_e3f9d4a2a494d007"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28875)

  **Call shape [`glGenFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28875):**

  ```lm2
  image.gpu\sdl\glGenFencesAPPLE(input_n input_fences)
  ```

  Source: [SDL_opengl_glext.h:6155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6155) · [LMX adapter: image.lm2:28868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28868) · [gl.xml:12832](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12832)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be6be9148e3d64d8).

  <a id="reading-method-capi_be6be9148e3d64d8"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenFencesNV`](../../docs/core_catalog/bindings/image.lm2#L28881)

  **Call shape [`glGenFencesNV`](../../docs/core_catalog/bindings/image.lm2#L28881):**

  ```lm2
  image.gpu\sdl\glGenFencesNV(input_n input_fences)
  ```

  Source: [SDL_opengl_glext.h:10273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10273) · [LMX adapter: image.lm2:28868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28868) · [gl.xml:12837](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12837)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56c366f9bbe60d83).

  <a id="reading-method-capi_56c366f9bbe60d83"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetFenceivNV`](../../docs/core_catalog/bindings/image.lm2#L33733)

  **Call shape [`glGetFenceivNV`](../../docs/core_catalog/bindings/image.lm2#L33733):**

  ```lm2
  image.gpu\sdl\glGetFenceivNV(input_fence input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:10276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10276) · [LMX adapter: image.lm2:33724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33724) · [gl.xml:13620](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13620)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3fc74e398218621b).

  <a id="reading-method-capi_3fc74e398218621b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetSynciv`](../../docs/core_catalog/bindings/image.lm2#L29841)

  **Call shape [`glGetSynciv`](../../docs/core_catalog/bindings/image.lm2#L29841):**

  ```lm2
  image.gpu\sdl\glGetSynciv(input_sync input_pname input_count input_length input_values)
  ```

  Source: [SDL_opengl_glext.h:1780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1780) · [LMX adapter: image.lm2:29828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29828) · [glGetSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80b959c6c7a899c2).

  <a id="reading-method-capi_80b959c6c7a899c2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetSyncivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29858)

  **Call shape [`glGetSyncivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29858):**

  ```lm2
  image.gpu\sdl\glGetSyncivAPPLE(input_sync input_pname input_count input_length input_values)
  ```

  Source: [SDL_opengles2_gl2ext.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1018) · [LMX adapter: image.lm2:29845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29845) · [glGetSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8eff852814ab9549).

  <a id="reading-method-capi_8eff852814ab9549"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glImportSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L20323)

  **Call shape [`glImportSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L20323):**

  ```lm2
  image.gpu\sdl\glImportSyncEXT(input_external_sync_type input_external_sync input_flags)
  ```

  Source: [SDL_opengl_glext.h:9384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9384) · [LMX adapter: image.lm2:20314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20314) · [gl.xml:16667](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16667)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2e96a99b126750c).

  <a id="reading-method-capi_a2e96a99b126750c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8845)

  **Call shape [`glIsFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8845):**

  ```lm2
  image.gpu\sdl\glIsFenceAPPLE(input_fence)
  ```

  Source: [SDL_opengl_glext.h:6158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6158) · [LMX adapter: image.lm2:8840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8840) · [gl.xml:16919](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16919)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53ce13ac3fb14291).

  <a id="reading-method-capi_53ce13ac3fb14291"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8850)

  **Call shape [`glIsFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8850):**

  ```lm2
  image.gpu\sdl\glIsFenceNV(input_fence)
  ```

  Source: [SDL_opengl_glext.h:10274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10274) · [LMX adapter: image.lm2:8840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8840) · [gl.xml:16923](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16923)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33e416d268568d58).

  <a id="reading-method-capi_33e416d268568d58"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsSync`](../../docs/core_catalog/bindings/image.lm2#L8455)

  **Call shape [`glIsSync`](../../docs/core_catalog/bindings/image.lm2#L8455):**

  ```lm2
  image.gpu\sdl\glIsSync(input_sync)
  ```

  Source: [SDL_opengl_glext.h:1775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1775) · [LMX adapter: image.lm2:8450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8450) · [glIsSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84985c32d295f3c1).

  <a id="reading-method-capi_84985c32d295f3c1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8473)

  **Call shape [`glIsSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8473):**

  ```lm2
  image.gpu\sdl\glIsSyncAPPLE(input_sync)
  ```

  Source: [SDL_opengles2_gl2ext.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1013) · [LMX adapter: image.lm2:8468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8468) · [glIsSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f4c2a04cd4932c5).

  <a id="reading-method-capi_1f4c2a04cd4932c5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMulticastWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L29965)

  **Call shape [`glMulticastWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L29965):**

  ```lm2
  image.gpu\sdl\glMulticastWaitSyncNV(input_signalGpu input_waitGpuMask)
  ```

  Source: [SDL_opengl_glext.h:10454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10454) · [LMX adapter: image.lm2:29958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29958) · [gl.xml:19290](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19290)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd4c90ec1b73805a).

  <a id="reading-method-capi_bd4c90ec1b73805a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glPollAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L46357)

  **Call shape [`glPollAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L46357):**

  ```lm2
  image.gpu\sdl\glPollAsyncSGIX(input_markerp)
  ```

  Source: [SDL_opengl_glext.h:12583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12583) · [LMX adapter: image.lm2:46347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46347) · [gl.xml:20461](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20461)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e82c255be715d5b2).

  <a id="reading-method-capi_e82c255be715d5b2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSetFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8879)

  **Call shape [`glSetFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8879):**

  ```lm2
  image.gpu\sdl\glSetFenceAPPLE(input_fence)
  ```

  Source: [SDL_opengl_glext.h:6157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6157) · [LMX adapter: image.lm2:8864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8864) · [gl.xml:23402](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23402)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_afe76d1cad5a88fb).

  <a id="reading-method-capi_afe76d1cad5a88fb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSetFenceNV`](../../docs/core_catalog/bindings/image.lm2#L30471)

  **Call shape [`glSetFenceNV`](../../docs/core_catalog/bindings/image.lm2#L30471):**

  ```lm2
  image.gpu\sdl\glSetFenceNV(input_fence input_condition)
  ```

  Source: [SDL_opengl_glext.h:10278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10278) · [LMX adapter: image.lm2:30464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30464) · [gl.xml:23406](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23406)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56381e6ac0a47750).

  <a id="reading-method-capi_56381e6ac0a47750"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSignalVkFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8622)

  **Call shape [`glSignalVkFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8622):**

  ```lm2
  image.gpu\sdl\glSignalVkFenceNV(input_vkFence)
  ```

  Source: [SDL_opengl_glext.h:10185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10185) · [LMX adapter: image.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8617) · [gl.xml:29722](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29722)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d4becd43e1c41a7).

  <a id="reading-method-capi_3d4becd43e1c41a7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSyncTextureINTEL`](../../docs/core_catalog/bindings/image.lm2#L9755)

  **Call shape [`glSyncTextureINTEL`](../../docs/core_catalog/bindings/image.lm2#L9755):**

  ```lm2
  image.gpu\sdl\glSyncTextureINTEL(input_texture)
  ```

  Source: [SDL_opengl_glext.h:9588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9588) · [LMX adapter: image.lm2:9740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9740) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53fcc9646a66f113).

  <a id="reading-method-capi_53fcc9646a66f113"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTestFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8855)

  **Call shape [`glTestFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8855):**

  ```lm2
  image.gpu\sdl\glTestFenceAPPLE(input_fence)
  ```

  Source: [SDL_opengl_glext.h:6159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6159) · [LMX adapter: image.lm2:8840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8840) · [gl.xml:23845](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23845)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8e63d464b67cca4f).

  <a id="reading-method-capi_8e63d464b67cca4f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTestFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8860)

  **Call shape [`glTestFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8860):**

  ```lm2
  image.gpu\sdl\glTestFenceNV(input_fence)
  ```

  Source: [SDL_opengl_glext.h:10275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10275) · [LMX adapter: image.lm2:8840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8840) · [gl.xml:23849](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23849)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3b6640c9167d1aa).

  <a id="reading-method-capi_d3b6640c9167d1aa"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glWaitSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L41897)

  **Call shape [`glWaitSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L41897):**

  ```lm2
  image.gpu\sdl\glWaitSemaphoreEXT(input_semaphore input_numBufferBarriers input_buffers input_numTextureBarriers input_textures input_srcLayouts)
  ```

  Source: [SDL_opengl_glext.h:8401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8401) · [LMX adapter: image.lm2:41883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41883) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5cbf25ce73fe466).

  <a id="reading-method-capi_d5cbf25ce73fe466"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L40013)

  **Call shape [`glWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L40013):**

  ```lm2
  image.gpu\sdl\glWaitSemaphoreui64NVX(input_waitGpu input_fenceObjectCount input_semaphoreArray input_fenceValueArray)
  ```

  Source: [SDL_opengl_glext.h:9845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9845) · [LMX adapter: image.lm2:40002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40002) · [gl.xml:29244](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29244)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4966baa44c527f79).

  <a id="reading-method-capi_4966baa44c527f79"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glWaitSync`](../../docs/core_catalog/bindings/image.lm2#L29794)

  **Call shape [`glWaitSync`](../../docs/core_catalog/bindings/image.lm2#L29794):**

  ```lm2
  image.gpu\sdl\glWaitSync(input_sync input_flags input_timeout)
  ```

  Source: [SDL_opengl_glext.h:1778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1778) · [LMX adapter: image.lm2:29784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29784) · [glWaitSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glWaitSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7315b8b59e423072).

  <a id="reading-method-capi_7315b8b59e423072"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29823)

  **Call shape [`glWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29823):**

  ```lm2
  image.gpu\sdl\glWaitSyncAPPLE(input_sync input_flags input_timeout)
  ```

  Source: [SDL_opengles2_gl2ext.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1016) · [LMX adapter: image.lm2:29813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29813) · [glWaitSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glWaitSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb87643589046db5).

  <a id="reading-method-capi_fb87643589046db5"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glWaitVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L8636)

  **Call shape [`glWaitVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L8636):**

  ```lm2
  image.gpu\sdl\glWaitVkSemaphoreNV(input_vkSemaphore)
  ```

  Source: [SDL_opengl_glext.h:10183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10183) · [LMX adapter: image.lm2:8626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8626) · [gl.xml:29714](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29714)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f5f74bab6a4f836).

  <a id="reading-method-capi_1f5f74bab6a4f836"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-synchronization-barrier"></a>
### Memory barriers

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `barriers` | Mask of subsequent access types that must observe preceding GPU writes. |

- [`image.gpu\glBlendBarrierKHR`](../../docs/core_catalog/bindings/image.lm2#L46016)

  **Call shape [`glBlendBarrierKHR`](../../docs/core_catalog/bindings/image.lm2#L46016):**

  ```lm2
  image.gpu\sdl\glBlendBarrierKHR()
  ```

  Source: [SDL_opengl_glext.h:5256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5256) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ecd3bc43c6586b68).

  <a id="reading-method-capi_ecd3bc43c6586b68"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glBlendBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L46021)

  **Call shape [`glBlendBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L46021):**

  ```lm2
  image.gpu\sdl\glBlendBarrierNV()
  ```

  <a id="worked-capi_b02965e9348bc565"></a>
  **LMX example · `glBlendBarrierNV`**

  Count calls to `glBlendBarrierNV` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sdl\glBlendBarrierNV()
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:9969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9969) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b02965e9348bc565).

  <a id="reading-method-capi_b02965e9348bc565"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFramebufferFetchBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L46096)

  **Call shape [`glFramebufferFetchBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L46096):**

  ```lm2
  image.gpu\sdl\glFramebufferFetchBarrierEXT()
  ```

  Source: [SDL_opengl_glext.h:8455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8455) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_db0899450df1e82a).

  <a id="reading-method-capi_db0899450df1e82a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFramebufferFetchBarrierQCOM`](../../docs/core_catalog/bindings/image.lm2#L46266)

  **Call shape [`glFramebufferFetchBarrierQCOM`](../../docs/core_catalog/bindings/image.lm2#L46266):**

  ```lm2
  image.gpu\sdl\glFramebufferFetchBarrierQCOM()
  ```

  Source: [SDL_opengles2_gl2ext.h:3929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3929) · [LMX adapter: image.lm2:46261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46261)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f8ae60448c461adb).

  <a id="reading-method-capi_f8ae60448c461adb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMemoryBarrier`](../../docs/core_catalog/bindings/image.lm2#L4695)

  **Call shape [`glMemoryBarrier`](../../docs/core_catalog/bindings/image.lm2#L4695):**

  ```lm2
  image.gpu\sdl\glMemoryBarrier(input_barriers)
  ```

  Source: [SDL_opengl_glext.h:2454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2454) · [LMX adapter: image.lm2:4690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4690) · [glMemoryBarrier.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMemoryBarrier.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e51c87c76b9a82e1).

  <a id="reading-method-capi_e51c87c76b9a82e1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMemoryBarrierByRegion`](../../docs/core_catalog/bindings/image.lm2#L4700)

  **Call shape [`glMemoryBarrierByRegion`](../../docs/core_catalog/bindings/image.lm2#L4700):**

  ```lm2
  image.gpu\sdl\glMemoryBarrierByRegion(input_barriers)
  ```

  Source: [SDL_opengl_glext.h:3115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3115) · [LMX adapter: image.lm2:4690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4690) · [glMemoryBarrier.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMemoryBarrier.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24e9b54b4cdf9eca).

  <a id="reading-method-capi_24e9b54b4cdf9eca"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMemoryBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L4705)

  **Call shape [`glMemoryBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L4705):**

  ```lm2
  image.gpu\sdl\glMemoryBarrierEXT(input_barriers)
  ```

  Source: [SDL_opengl_glext.h:8524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8524) · [LMX adapter: image.lm2:4690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-4690) · [glMemoryBarrier.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMemoryBarrier.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ead26341cc29adfe).

  <a id="reading-method-capi_ead26341cc29adfe"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glMulticastBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L46106)

  **Call shape [`glMulticastBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L46106):**

  ```lm2
  image.gpu\sdl\glMulticastBarrierNV()
  ```

  Source: [SDL_opengl_glext.h:10453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10453) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c49fa53cf0fd73de).

  <a id="reading-method-capi_c49fa53cf0fd73de"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTextureBarrier`](../../docs/core_catalog/bindings/image.lm2#L46171)

  **Call shape [`glTextureBarrier`](../../docs/core_catalog/bindings/image.lm2#L46171):**

  ```lm2
  image.gpu\sdl\glTextureBarrier()
  ```

  Source: [SDL_opengl_glext.h:3138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3138) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d8c659e83f2c5bc).

  <a id="reading-method-capi_7d8c659e83f2c5bc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glTextureBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L46176)

  **Call shape [`glTextureBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L46176):**

  ```lm2
  image.gpu\sdl\glTextureBarrierNV()
  ```

  Source: [SDL_opengl_glext.h:11508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11508) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c48597817695082).

  <a id="reading-method-capi_0c48597817695082"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-synchronization-interop"></a>
### External memory and semaphores

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `semaphore`, `semaphores`, `name` | Synchronization object: a fence marks completion of preceding commands, while a semaphore connects queues. Arrays specify multiple wait/signal objects. |
| `memory`, `fd`, `handle`, `handleType`, `key`, `vkSemaphore` | Imported memory/semaphore: native descriptor/handle, handle type and keyed-mutex key. |
| `buffers`, `textures`, `numBufferBarriers`, `numTextureBarriers`, `dstLayouts` | Buffers/textures ordered by a semaphore, counts and required texture layouts after signaling. |
| `n`, `fenceObjectCount`, `semaphoreArray`, `fenceValueArray` | Semaphore count and corresponding timeline values. |
| `timeout` | Keyed-mutex wait limit in milliseconds. |
| `signalGpu`, `pname`, `params` | Signaling GPU, or selected semaphore property and value. |

- [`image.gpu\glAcquireKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L40330)

  **Call shape [`glAcquireKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L40330):**

  ```lm2
  image.gpu\sdl\glAcquireKeyedMutexWin32EXT(input_memory input_key input_timeout)
  ```

  Source: [SDL_opengl_glext.h:9360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9360) · [LMX adapter: image.lm2:40321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40321) · [gl.xml:7330](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7330)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b8fdf1ecdac58bf9).

  <a id="reading-method-capi_b8fdf1ecdac58bf9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glCreateSemaphoresNV`](../../docs/core_catalog/bindings/image.lm2#L29085)

  **Call shape [`glCreateSemaphoresNV`](../../docs/core_catalog/bindings/image.lm2#L29085):**

  ```lm2
  image.gpu\sdl\glCreateSemaphoresNV(input_n input_semaphores)
  ```

  Source: [SDL_opengl_glext.h:11676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11676) · [LMX adapter: image.lm2:29078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29078) · [gl.xml:10491](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10491)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e2513879ee732df).

  <a id="reading-method-capi_6e2513879ee732df"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glDeleteSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L29501)

  **Call shape [`glDeleteSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L29501):**

  ```lm2
  image.gpu\sdl\glDeleteSemaphoresEXT(input_n input_semaphores)
  ```

  Source: [SDL_opengl_glext.h:8397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8397) · [LMX adapter: image.lm2:29494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29494) · [gl.xml:10882](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10882)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7cf12405fe89ac66).

  <a id="reading-method-capi_7cf12405fe89ac66"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGenSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L29091)

  **Call shape [`glGenSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L29091):**

  ```lm2
  image.gpu\sdl\glGenSemaphoresEXT(input_n input_semaphores)
  ```

  Source: [SDL_opengl_glext.h:8396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8396) · [LMX adapter: image.lm2:29078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-29078) · [gl.xml:12958](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12958)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28598cf4a4153ac3).

  <a id="reading-method-capi_28598cf4a4153ac3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L34097)

  **Call shape [`glGetSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L34097):**

  ```lm2
  image.gpu\sdl\glGetSemaphoreParameterivNV(input_semaphore input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11678) · [LMX adapter: image.lm2:34088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34088) · [gl.xml:15266](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15266)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e41868ab01f308b1).

  <a id="reading-method-capi_e41868ab01f308b1"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glGetSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L34488)

  **Call shape [`glGetSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L34488):**

  ```lm2
  image.gpu\sdl\glGetSemaphoreParameterui64vEXT(input_semaphore input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8400) · [LMX adapter: image.lm2:34479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34479) · [gl.xml:15272](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15272)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87bcf554adc2be08).

  <a id="reading-method-capi_87bcf554adc2be08"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glImportSemaphoreFdEXT`](../../docs/core_catalog/bindings/image.lm2#L31576)

  **Call shape [`glImportSemaphoreFdEXT`](../../docs/core_catalog/bindings/image.lm2#L31576):**

  ```lm2
  image.gpu\sdl\glImportSemaphoreFdEXT(input_semaphore input_handleType input_fd)
  ```

  Source: [SDL_opengl_glext.h:8410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8410) · [LMX adapter: image.lm2:31567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31567) · [gl.xml:16649](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16649)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d21d9a0612e4fb2).

  <a id="reading-method-capi_9d21d9a0612e4fb2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glImportSemaphoreWin32HandleEXT`](../../docs/core_catalog/bindings/image.lm2#L33422)

  **Call shape [`glImportSemaphoreWin32HandleEXT`](../../docs/core_catalog/bindings/image.lm2#L33422):**

  ```lm2
  image.gpu\sdl\glImportSemaphoreWin32HandleEXT(input_semaphore input_handleType input_handle)
  ```

  Source: [SDL_opengl_glext.h:8421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8421) · [LMX adapter: image.lm2:33413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33413) · [gl.xml:16655](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16655)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95094755149e0b87).

  <a id="reading-method-capi_95094755149e0b87"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glImportSemaphoreWin32NameEXT`](../../docs/core_catalog/bindings/image.lm2#L33298)

  **Call shape [`glImportSemaphoreWin32NameEXT`](../../docs/core_catalog/bindings/image.lm2#L33298):**

  ```lm2
  image.gpu\sdl\glImportSemaphoreWin32NameEXT(input_semaphore input_handleType input_name)
  ```

  Source: [SDL_opengl_glext.h:8422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8422) · [LMX adapter: image.lm2:33289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33289) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d72f1f47f959040).

  <a id="reading-method-capi_3d72f1f47f959040"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glIsSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L9637)

  **Call shape [`glIsSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L9637):**

  ```lm2
  image.gpu\sdl\glIsSemaphoreEXT(input_semaphore)
  ```

  <a id="worked-capi_30020007aced7bd3"></a>
  **LMX example · `glIsSemaphoreEXT`**

  Collect the inputs of `glIsSemaphoreEXT` in one method description.

  ```lm2
  ReadGlIsSemaphoreEXT:
      semaphore :image.gpu\sdl\GLuint
      return: image.gpu\sdl\GLAPI_GLboolean_APIENTRY
      run:
          return: image.gpu\sdl\glIsSemaphoreEXT(semaphore)
  ```

  Calling `run` yields a `GLAPI_GLboolean_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl_glext.h:8398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8398) · [LMX adapter: image.lm2:9632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9632) · [gl.xml:17052](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17052)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_30020007aced7bd3).

  <a id="reading-method-capi_30020007aced7bd3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glReleaseKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L40150)

  **Call shape [`glReleaseKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L40150):**

  ```lm2
  image.gpu\sdl\glReleaseKeyedMutexWin32EXT(input_memory input_key)
  ```

  Source: [SDL_opengl_glext.h:9361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9361) · [LMX adapter: image.lm2:40143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40143) · [gl.xml:22419](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22419)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_00f568cabd94ab34).

  <a id="reading-method-capi_00f568cabd94ab34"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L34783)

  **Call shape [`glSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L34783):**

  ```lm2
  image.gpu\sdl\glSemaphoreParameterivNV(input_semaphore input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11677) · [LMX adapter: image.lm2:34774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34774) · [gl.xml:23364](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23364)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_093e54cdb1684882).

  <a id="reading-method-capi_093e54cdb1684882"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L34897)

  **Call shape [`glSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L34897):**

  ```lm2
  image.gpu\sdl\glSemaphoreParameterui64vEXT(input_semaphore input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8399) · [LMX adapter: image.lm2:34888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34888) · [gl.xml:23370](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23370)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_20c3784b6f26dc46).

  <a id="reading-method-capi_20c3784b6f26dc46"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSignalSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L41879)

  **Call shape [`glSignalSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L41879):**

  ```lm2
  image.gpu\sdl\glSignalSemaphoreEXT(input_semaphore input_numBufferBarriers input_buffers input_numTextureBarriers input_textures input_dstLayouts)
  ```

  Source: [SDL_opengl_glext.h:8402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8402) · [LMX adapter: image.lm2:41865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41865) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_782e294fe186541f).

  <a id="reading-method-capi_782e294fe186541f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSignalSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L39998)

  **Call shape [`glSignalSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L39998):**

  ```lm2
  image.gpu\sdl\glSignalSemaphoreui64NVX(input_signalGpu input_fenceObjectCount input_semaphoreArray input_fenceValueArray)
  ```

  Source: [SDL_opengl_glext.h:9844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9844) · [LMX adapter: image.lm2:39987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-39987) · [gl.xml:23539](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23539)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d644db5c588b16c3).

  <a id="reading-method-capi_d644db5c588b16c3"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glSignalVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L8631)

  **Call shape [`glSignalVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L8631):**

  ```lm2
  image.gpu\sdl\glSignalVkSemaphoreNV(input_vkSemaphore)
  ```

  Source: [SDL_opengl_glext.h:10184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10184) · [LMX adapter: image.lm2:8626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8626) · [gl.xml:29718](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29718)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e6b0a46e1b176619).

  <a id="reading-method-capi_e6b0a46e1b176619"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-synchronization-submission"></a>
### Submission and command visibility

**Arguments**

Flush submits queued commands; Finish waits for completion. These OpenGL variants take no arguments.

| Parameters | Meaning and use |
| --- | --- |
| `renderer` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `buffer`, `target`, `offset`, `size`, `length`, `pointer` | Buffer or client-memory address and range whose changes are published/checked; offsets and lengths are bytes. |

- [`image.gpu\FlushRenderer`](../../docs/core_catalog/bindings/image.lm2#L46569)

  Force the rendering context to flush any pending commands and state.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_FlushRenderer`](../../docs/core_catalog/bindings/image.lm2#L46569):**

  ```lm2
  image.gpu\sdl\FlushRenderer(input_renderer)
  ```

  <a id="worked-capi_2e2474d3ab74699b"></a>
  **LMX example · `SDL_FlushRenderer`**

  Record the answer from `FlushRenderer` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sdl\FlushRenderer(renderer)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  You do not need to (and in fact, shouldn't) call this function unless you
  are planning to call into OpenGL/Direct3D/Metal/whatever directly, in
  addition to using an SDL_Renderer.

  This is for a very-specific case: if you are using SDL's render API, and
  you plan to make OpenGL/D3D/whatever calls in addition to SDL render API
  calls. If this applies, you should call this function between calls to
  SDL's render API and the low-level API you're using in cooperation.

  In all other cases, you can ignore this function.

  This call makes SDL flush any pending rendering work it was queueing up to
  do later in a single batch, and marks any internal cached state as invalid,
  so it'll prepare all its state again later, from scratch.

  This means you do not need to save state in your rendering code to protect
  the SDL renderer. However, there lots of arbitrary pieces of Direct3D and
  OpenGL state that can confuse things; you should use your best judgment and
  be prepared to make changes if specific state needs to be protected.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_render.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-375)

  Source: [SDL_render.h:2656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2656) · [LMX adapter: image.lm2:46562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46562) · [SDL_render.h:2687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2687) · [LMX adapter: image.lm2:46562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46562)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2e2474d3ab74699b).

  <a id="reading-method-capi_2e2474d3ab74699b"></a>

  [Explore: How pixels, colour and file formats form a digital image](../read.html?doc=html/reading/pixels.en.md&lang=en)

- [`image.gpu\glFlush`](../../docs/core_catalog/bindings/image.lm2#L46209)

  **Call shape [`glFlush`](../../docs/core_catalog/bindings/image.lm2#L46209):**

  ```lm2
  image.gpu\sdl\glFlush()
  ```

  Source: [SDL_opengl.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-874) · [LMX adapter: image.lm2:46189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46189)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4af6b23e50ed69e7).

  <a id="reading-method-capi_4af6b23e50ed69e7"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFlushMappedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L20338)

  **Call shape [`glFlushMappedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L20338):**

  ```lm2
  image.gpu\sdl\glFlushMappedBufferRange(input_target input_offset input_length)
  ```

  Source: [SDL_opengl_glext.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1581) · [LMX adapter: image.lm2:20328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20328) · [glFlushMappedBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFlushMappedBufferRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b170830eb9645a5d).

  <a id="reading-method-capi_b170830eb9645a5d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFlushMappedBufferRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L20366)

  **Call shape [`glFlushMappedBufferRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L20366):**

  ```lm2
  image.gpu\sdl\glFlushMappedBufferRangeAPPLE(input_target input_offset input_size)
  ```

  Source: [SDL_opengl_glext.h:6192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6192) · [LMX adapter: image.lm2:20356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20356) · [glFlushMappedBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFlushMappedBufferRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35963741760eaf5e).

  <a id="reading-method-capi_35963741760eaf5e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFlushMappedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L20352)

  **Call shape [`glFlushMappedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L20352):**

  ```lm2
  image.gpu\sdl\glFlushMappedBufferRangeEXT(input_target input_offset input_length)
  ```

  Source: [SDL_opengles2_gl2ext.h:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1532) · [LMX adapter: image.lm2:20342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-20342) · [glFlushMappedBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFlushMappedBufferRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_22013129cd879b93).

  <a id="reading-method-capi_22013129cd879b93"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFlushMappedNamedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L38420)

  **Call shape [`glFlushMappedNamedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L38420):**

  ```lm2
  image.gpu\sdl\glFlushMappedNamedBufferRange(input_buffer input_offset input_length)
  ```

  Source: [SDL_opengl_glext.h:3034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3034) · [LMX adapter: image.lm2:38411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38411) · [glFlushMappedBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFlushMappedBufferRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8c42385f957c2b4).

  <a id="reading-method-capi_d8c42385f957c2b4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFlushMappedNamedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L38427)

  **Call shape [`glFlushMappedNamedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L38427):**

  ```lm2
  image.gpu\sdl\glFlushMappedNamedBufferRangeEXT(input_buffer input_offset input_length)
  ```

  Source: [SDL_opengl_glext.h:7572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7572) · [LMX adapter: image.lm2:38411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-38411) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_704e8e9b5dc342c2).

  <a id="reading-method-capi_704e8e9b5dc342c2"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFlushPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L6218)

  **Call shape [`glFlushPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L6218):**

  ```lm2
  image.gpu\sdl\glFlushPixelDataRangeNV(input_target)
  ```

  Source: [SDL_opengl_glext.h:11130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11130) · [LMX adapter: image.lm2:6201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6201)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ac3348e1e62e2af0).

  <a id="reading-method-capi_ac3348e1e62e2af0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFlushRasterSGIX`](../../docs/core_catalog/bindings/image.lm2#L46081)

  **Call shape [`glFlushRasterSGIX`](../../docs/core_catalog/bindings/image.lm2#L46081):**

  ```lm2
  image.gpu\sdl\glFlushRasterSGIX()
  ```

  Source: [SDL_opengl_glext.h:12653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12653) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_188c49e1b698065a).

  <a id="reading-method-capi_188c49e1b698065a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFlushStaticDataIBM`](../../docs/core_catalog/bindings/image.lm2#L6223)

  **Call shape [`glFlushStaticDataIBM`](../../docs/core_catalog/bindings/image.lm2#L6223):**

  ```lm2
  image.gpu\sdl\glFlushStaticDataIBM(input_target)
  ```

  Source: [SDL_opengl_glext.h:9484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9484) · [LMX adapter: image.lm2:6201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-6201)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f4c4c8351e1a8aa).

  <a id="reading-method-capi_9f4c4c8351e1a8aa"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFlushVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28736)

  **Call shape [`glFlushVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28736):**

  ```lm2
  image.gpu\sdl\glFlushVertexArrayRangeAPPLE(input_length input_pointer)
  ```

  Source: [SDL_opengl_glext.h:6281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6281) · [LMX adapter: image.lm2:28729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-28729) · [gl.xml:12224](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12224)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_97afc7ed6ae92b43).

  <a id="reading-method-capi_97afc7ed6ae92b43"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\glFlushVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L46086)

  **Call shape [`glFlushVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L46086):**

  ```lm2
  image.gpu\sdl\glFlushVertexArrayRangeNV()
  ```

  Source: [SDL_opengl_glext.h:11823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11823) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a362c2a3d1df91d).

  <a id="reading-method-capi_6a362c2a3d1df91d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
