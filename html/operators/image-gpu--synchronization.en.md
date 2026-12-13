# GPU synchronization

GPU synchronization — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2633) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\GetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L47431)

  Get VSync of the given renderer.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L47431):**

  ```lm2
  image\gpu\sdl\GetRenderVSync(input_renderer input_vsync)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetRenderVSync

  </details>

  **C implementation:** [SDL_render.c:5905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=en#line-5905)

  Source: [SDL_render.h:2789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2789) · [LMX adapter: image.lm2:47421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47421) · [SDL_render.h:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2804) · [LMX adapter: image.lm2:47421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-47421)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cd3ded038299ddc4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRenderVSync](https://wiki.libsdl.org/SDL3/SDL_GetRenderVSync) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\QueryGPUFence`](../../docs/core_catalog/bindings/image.lm2#L45995)

  Checks the status of a fence.

  **Result:** true if the fence is signaled, false if it is not.

  **Call shape [`SDL_QueryGPUFence`](../../docs/core_catalog/bindings/image.lm2#L45995):**

  ```lm2
  image\gpu\sdl\QueryGPUFence(input_device input_fence)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_SubmitGPUCommandBufferAndAcquireFence

  </details>

  **C implementation:** [SDL_gpu.c:3530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3530)

  Source: [SDL_gpu.h:4479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4479) · [LMX adapter: image.lm2:45986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45986) · [SDL_gpu.h:4490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4490) · [LMX adapter: image.lm2:45986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45986)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d5883d15a951661).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_QueryGPUFence](https://wiki.libsdl.org/SDL3/SDL_QueryGPUFence) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\ReleaseGPUFence`](../../docs/core_catalog/bindings/image.lm2#L46006)

  Releases a fence obtained from SDL_SubmitGPUCommandBufferAndAcquireFence.

  **Call shape [`SDL_ReleaseGPUFence`](../../docs/core_catalog/bindings/image.lm2#L46006):**

  ```lm2
  image\gpu\sdl\ReleaseGPUFence(input_device input_fence)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You must not reference the fence after calling this function.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SubmitGPUCommandBufferAndAcquireFence

  </details>

  **C implementation:** [SDL_gpu.c:3546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3546)

  Source: [SDL_gpu.h:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4494) · [LMX adapter: image.lm2:45999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45999) · [SDL_gpu.h:4506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4506) · [LMX adapter: image.lm2:45999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45999)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b507c127b1692701).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_ReleaseGPUFence](https://wiki.libsdl.org/SDL3/SDL_ReleaseGPUFence) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L46837)

  Toggle VSync of the given renderer.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L46837):**

  ```lm2
  image\gpu\sdl\SetRenderVSync(input_renderer input_vsync)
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

  Source: [SDL_render.h:2761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2761) · [LMX adapter: image.lm2:46828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46828) · [SDL_render.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2784) · [LMX adapter: image.lm2:46828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-46828)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ec625bae9005c477).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetRenderVSync](https://wiki.libsdl.org/SDL3/SDL_SetRenderVSync) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SubmitGPUCommandBufferAndAcquireFence`](../../docs/core_catalog/bindings/image.lm2#L48591)

  Submits a command buffer so its commands can be processed on the GPU, and acquires a fence associated with the command buffer.

  **Result:** a fence associated with the command buffer, or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_SubmitGPUCommandBufferAndAcquireFence`](../../docs/core_catalog/bindings/image.lm2#L48591):**

  ```lm2
  image\gpu\sdl\SubmitGPUCommandBufferAndAcquireFence(input_command_buffer)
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

  Source: [SDL_gpu.h:4391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4391) · [LMX adapter: image.lm2:48582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48582) · [SDL_gpu.h:4415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4415) · [LMX adapter: image.lm2:48582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48582)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f90c738c809e1114).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_SubmitGPUCommandBufferAndAcquireFence](https://wiki.libsdl.org/SDL3/SDL_SubmitGPUCommandBufferAndAcquireFence) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\WaitForGPUFences`](../../docs/core_catalog/bindings/image.lm2#L45943)

  Blocks the thread until the given fences are signaled.

  **Result:** true on success, false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_WaitForGPUFences`](../../docs/core_catalog/bindings/image.lm2#L45943):**

  ```lm2
  image\gpu\sdl\WaitForGPUFences(input_device input_wait_all input_fences input_num_fences)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_SubmitGPUCommandBufferAndAcquireFence
  sa: SDL_WaitForGPUIdle

  </details>

  **C implementation:** [SDL_gpu.c:3506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=en#line-3506)

  Source: [SDL_gpu.h:4457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4457) · [LMX adapter: image.lm2:45930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45930) · [SDL_gpu.h:4473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4473) · [LMX adapter: image.lm2:45930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-45930)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79c4c761f353ac5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_WaitForGPUFences](https://wiki.libsdl.org/SDL3/SDL_WaitForGPUFences) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\WaitForGPUIdle`](../../docs/core_catalog/bindings/image.lm2#L48665)

  Blocks the thread until the GPU is completely idle.

  **Result:** true on success, false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_WaitForGPUIdle`](../../docs/core_catalog/bindings/image.lm2#L48665):**

  ```lm2
  image\gpu\sdl\WaitForGPUIdle(input_device)
  ```

  <a id="worked-capi_9d8d8e63618c2377"></a>
  **LMX example · `SDL_WaitForGPUIdle`**

  Record the answer from `WaitForGPUIdle` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\WaitForGPUIdle(device)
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

  Source: [SDL_gpu.h:4443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4443) · [LMX adapter: image.lm2:48658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48658) · [SDL_gpu.h:4454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=en#line-4454) · [LMX adapter: image.lm2:48658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48658)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d8d8e63618c2377).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Documentation: SDL_WaitForGPUIdle](https://wiki.libsdl.org/SDL3/SDL_WaitForGPUIdle) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAsyncCopyBufferSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L31135)

  **Call shape [`glAsyncCopyBufferSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L31135):**

  ```lm2
  image\gpu\sdl\glAsyncCopyBufferSubDataNVX(input_waitSemaphoreCount input_waitSemaphoreArray input_fenceValueArray input_readGpu input_writeGpuMask input_readBuffer input_writeBuffer input_readOffset input_writeOffset input_size input_signalSemaphoreCount input_signalSemaphoreArray input_signalValueArray)
  ```

  Source: [SDL_opengl_glext.h:9817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9817) · [LMX adapter: image.lm2:31106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31106) · [gl.xml:7375](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7375)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c37fb1684d85df1a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAsyncCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L31189)

  **Call shape [`glAsyncCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L31189):**

  ```lm2
  image\gpu\sdl\glAsyncCopyImageSubDataNVX(input_waitSemaphoreCount input_waitSemaphoreArray input_waitValueArray input_srcGpu input_dstGpuMask input_srcName input_srcTarget input_srcLevel input_srcX input_srcY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_srcWidth input_srcHeight input_srcDepth input_signalSemaphoreCount input_signalSemaphoreArray input_signalValueArray)
  ```

  Source: [SDL_opengl_glext.h:9818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9818) · [LMX adapter: image.lm2:31140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31140) · [gl.xml:7391](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7391)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_01869a3192136318).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClientWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L31101)

  **Call shape [`glClientWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L31101):**

  ```lm2
  image\gpu\sdl\glClientWaitSemaphoreui64NVX(input_fenceObjectCount input_semaphoreArray input_fenceValueArray)
  ```

  Source: [SDL_opengl_glext.h:9846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9846) · [LMX adapter: image.lm2:31092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31092) · [gl.xml:8718](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8718)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1dde78b7df065e27).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L31241)

  **Call shape [`glClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L31241):**

  ```lm2
  image\gpu\sdl\glClientWaitSync(input_sync input_flags input_timeout)
  ```

  Source: [SDL_opengl_glext.h:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1777) · [LMX adapter: image.lm2:31230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31230) · [glClientWaitSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClientWaitSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d8287ad84c6b8f2).

  **Further reading:** [DevDocs: glClientWaitSync](https://devdocs.io/opengl~4/glclientwaitsync.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClientWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L31270)

  **Call shape [`glClientWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L31270):**

  ```lm2
  image\gpu\sdl\glClientWaitSyncAPPLE(input_sync input_flags input_timeout)
  ```

  Source: [SDL_opengles2_gl2ext.h:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1015) · [LMX adapter: image.lm2:31259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31259) · [glClientWaitSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClientWaitSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e2baadba56e1526).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateProgressFenceNVX`](../../docs/core_catalog/bindings/image.lm2#L48175)

  **Call shape [`glCreateProgressFenceNVX`](../../docs/core_catalog/bindings/image.lm2#L48175):**

  ```lm2
  image\gpu\sdl\glCreateProgressFenceNVX()
  ```

  Source: [SDL_opengl_glext.h:9843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9843) · [LMX adapter: image.lm2:48165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48165)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b38b9560601b3d9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateSyncFromCLeventARB`](../../docs/core_catalog/bindings/image.lm2#L48061)

  **Call shape [`glCreateSyncFromCLeventARB`](../../docs/core_catalog/bindings/image.lm2#L48061):**

  ```lm2
  image\gpu\sdl\glCreateSyncFromCLeventARB(input_context input_event input_flags)
  ```

  Source: [SDL_opengl_glext.h:3265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3265) · [LMX adapter: image.lm2:48052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48052) · [gl.xml:10527](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10527)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3845514b233af51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30787)

  **Call shape [`glDeleteFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30787):**

  ```lm2
  image\gpu\sdl\glDeleteFencesAPPLE(input_n input_fences)
  ```

  Source: [SDL_opengl_glext.h:6156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6156) · [LMX adapter: image.lm2:30780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30780) · [gl.xml:10731](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10731)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e5b24e08c02e939).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteFencesNV`](../../docs/core_catalog/bindings/image.lm2#L30793)

  **Call shape [`glDeleteFencesNV`](../../docs/core_catalog/bindings/image.lm2#L30793):**

  ```lm2
  image\gpu\sdl\glDeleteFencesNV(input_n input_fences)
  ```

  Source: [SDL_opengl_glext.h:10272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10272) · [LMX adapter: image.lm2:30780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30780) · [gl.xml:10736](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10736)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed45d876d7b71662).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteSync`](../../docs/core_catalog/bindings/image.lm2#L8046)

  **Call shape [`glDeleteSync`](../../docs/core_catalog/bindings/image.lm2#L8046):**

  ```lm2
  image\gpu\sdl\glDeleteSync(input_sync)
  ```

  Source: [SDL_opengl_glext.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1776) · [LMX adapter: image.lm2:8041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8041) · [glDeleteSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24f7c1b582165854).

  **Further reading:** [DevDocs: glDeleteSync](https://devdocs.io/opengl~4/gldeletesync.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8064)

  **Call shape [`glDeleteSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8064):**

  ```lm2
  image\gpu\sdl\glDeleteSyncAPPLE(input_sync)
  ```

  Source: [SDL_opengles2_gl2ext.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1014) · [LMX adapter: image.lm2:8059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8059) · [glDeleteSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8944a9cbdbcdc032).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFenceSync`](../../docs/core_catalog/bindings/image.lm2#L12723)

  **Call shape [`glFenceSync`](../../docs/core_catalog/bindings/image.lm2#L12723):**

  ```lm2
  image\gpu\sdl\glFenceSync(input_condition input_flags)
  ```

  Source: [SDL_opengl_glext.h:1774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1774) · [LMX adapter: image.lm2:12713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12713) · [glFenceSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFenceSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6416908feadfea1d).

  **Further reading:** [DevDocs: glFenceSync](https://devdocs.io/opengl~4/glfencesync.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFenceSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L12737)

  **Call shape [`glFenceSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L12737):**

  ```lm2
  image\gpu\sdl\glFenceSyncAPPLE(input_condition input_flags)
  ```

  Source: [SDL_opengles2_gl2ext.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1012) · [LMX adapter: image.lm2:12727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-12727) · [glFenceSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFenceSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e629a654f2c1acac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFinish`](../../docs/core_catalog/bindings/image.lm2#L48386)

  **Call shape [`glFinish`](../../docs/core_catalog/bindings/image.lm2#L48386):**

  ```lm2
  image\gpu\sdl\glFinish()
  ```

  Source: [SDL_opengl.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-872) · [LMX adapter: image.lm2:48371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48371)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d225714ffc798553).

  **Further reading:** [DevDocs: glFinish](https://devdocs.io/opengl~4/glfinish.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFinishAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L48534)

  **Call shape [`glFinishAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L48534):**

  ```lm2
  image\gpu\sdl\glFinishAsyncSGIX(input_markerp)
  ```

  Source: [SDL_opengl_glext.h:12582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12582) · [LMX adapter: image.lm2:48529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48529) · [gl.xml:12155](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12155)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7a69bb1e6d17610).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFinishFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8500)

  **Call shape [`glFinishFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8500):**

  ```lm2
  image\gpu\sdl\glFinishFenceAPPLE(input_fence)
  ```

  Source: [SDL_opengl_glext.h:6160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6160) · [LMX adapter: image.lm2:8495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8495) · [gl.xml:12159](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12159)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f6ea32787d580d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFinishFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8505)

  **Call shape [`glFinishFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8505):**

  ```lm2
  image\gpu\sdl\glFinishFenceNV(input_fence)
  ```

  Source: [SDL_opengl_glext.h:10277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10277) · [LMX adapter: image.lm2:8495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8495) · [gl.xml:12163](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12163)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c6556beed8b0bf24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFinishObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L19116)

  **Call shape [`glFinishObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L19116):**

  ```lm2
  image\gpu\sdl\glFinishObjectAPPLE(input_object input_name)
  ```

  Source: [SDL_opengl_glext.h:6162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6162) · [LMX adapter: image.lm2:19109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-19109) · [gl.xml:12168](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12168)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33e9e1963239aacf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFinishTextureSUNX`](../../docs/core_catalog/bindings/image.lm2#L48258)

  **Call shape [`glFinishTextureSUNX`](../../docs/core_catalog/bindings/image.lm2#L48258):**

  ```lm2
  image\gpu\sdl\glFinishTextureSUNX()
  ```

  Source: [SDL_opengl_glext.h:13027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-13027) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3f9d4a2a494d007).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30325)

  **Call shape [`glGenFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30325):**

  ```lm2
  image\gpu\sdl\glGenFencesAPPLE(input_n input_fences)
  ```

  Source: [SDL_opengl_glext.h:6155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6155) · [LMX adapter: image.lm2:30318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30318) · [gl.xml:12832](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12832)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be6be9148e3d64d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenFencesNV`](../../docs/core_catalog/bindings/image.lm2#L30331)

  **Call shape [`glGenFencesNV`](../../docs/core_catalog/bindings/image.lm2#L30331):**

  ```lm2
  image\gpu\sdl\glGenFencesNV(input_n input_fences)
  ```

  Source: [SDL_opengl_glext.h:10273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10273) · [LMX adapter: image.lm2:30318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30318) · [gl.xml:12837](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12837)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56c366f9bbe60d83).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetFenceivNV`](../../docs/core_catalog/bindings/image.lm2#L35396)

  **Call shape [`glGetFenceivNV`](../../docs/core_catalog/bindings/image.lm2#L35396):**

  ```lm2
  image\gpu\sdl\glGetFenceivNV(input_fence input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:10276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10276) · [LMX adapter: image.lm2:35387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35387) · [gl.xml:13620](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13620)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3fc74e398218621b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSynciv`](../../docs/core_catalog/bindings/image.lm2#L31302)

  **Call shape [`glGetSynciv`](../../docs/core_catalog/bindings/image.lm2#L31302):**

  ```lm2
  image\gpu\sdl\glGetSynciv(input_sync input_pname input_count input_length input_values)
  ```

  Source: [SDL_opengl_glext.h:1780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1780) · [LMX adapter: image.lm2:31289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31289) · [glGetSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80b959c6c7a899c2).

  **Further reading:** [DevDocs: glGetSynciv](https://devdocs.io/opengl~4/glgetsync.xhtml#glGetSynciv) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSyncivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L31319)

  **Call shape [`glGetSyncivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L31319):**

  ```lm2
  image\gpu\sdl\glGetSyncivAPPLE(input_sync input_pname input_count input_length input_values)
  ```

  Source: [SDL_opengles2_gl2ext.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1018) · [LMX adapter: image.lm2:31306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31306) · [glGetSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8eff852814ab9549).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glImportSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L21521)

  **Call shape [`glImportSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L21521):**

  ```lm2
  image\gpu\sdl\glImportSyncEXT(input_external_sync_type input_external_sync input_flags)
  ```

  Source: [SDL_opengl_glext.h:9384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9384) · [LMX adapter: image.lm2:21512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21512) · [gl.xml:16667](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16667)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2e96a99b126750c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8476)

  **Call shape [`glIsFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8476):**

  ```lm2
  image\gpu\sdl\glIsFenceAPPLE(input_fence)
  ```

  Source: [SDL_opengl_glext.h:6158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6158) · [LMX adapter: image.lm2:8471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8471) · [gl.xml:16919](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16919)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53ce13ac3fb14291).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8481)

  **Call shape [`glIsFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8481):**

  ```lm2
  image\gpu\sdl\glIsFenceNV(input_fence)
  ```

  Source: [SDL_opengl_glext.h:10274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10274) · [LMX adapter: image.lm2:8471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8471) · [gl.xml:16923](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16923)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33e416d268568d58).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsSync`](../../docs/core_catalog/bindings/image.lm2#L8037)

  **Call shape [`glIsSync`](../../docs/core_catalog/bindings/image.lm2#L8037):**

  ```lm2
  image\gpu\sdl\glIsSync(input_sync)
  ```

  Source: [SDL_opengl_glext.h:1775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1775) · [LMX adapter: image.lm2:8032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8032) · [glIsSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84985c32d295f3c1).

  **Further reading:** [DevDocs: glIsSync](https://devdocs.io/opengl~4/glissync.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8055)

  **Call shape [`glIsSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8055):**

  ```lm2
  image\gpu\sdl\glIsSyncAPPLE(input_sync)
  ```

  Source: [SDL_opengles2_gl2ext.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1013) · [LMX adapter: image.lm2:8050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8050) · [glIsSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f4c2a04cd4932c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L31443)

  **Call shape [`glMulticastWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L31443):**

  ```lm2
  image\gpu\sdl\glMulticastWaitSyncNV(input_signalGpu input_waitGpuMask)
  ```

  Source: [SDL_opengl_glext.h:10454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10454) · [LMX adapter: image.lm2:31436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31436) · [gl.xml:19290](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19290)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd4c90ec1b73805a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPollAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L48539)

  **Call shape [`glPollAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L48539):**

  ```lm2
  image\gpu\sdl\glPollAsyncSGIX(input_markerp)
  ```

  Source: [SDL_opengl_glext.h:12583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12583) · [LMX adapter: image.lm2:48529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48529) · [gl.xml:20461](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20461)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e82c255be715d5b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSetFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8510)

  **Call shape [`glSetFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8510):**

  ```lm2
  image\gpu\sdl\glSetFenceAPPLE(input_fence)
  ```

  Source: [SDL_opengl_glext.h:6157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6157) · [LMX adapter: image.lm2:8495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8495) · [gl.xml:23402](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23402)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_afe76d1cad5a88fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSetFenceNV`](../../docs/core_catalog/bindings/image.lm2#L31980)

  **Call shape [`glSetFenceNV`](../../docs/core_catalog/bindings/image.lm2#L31980):**

  ```lm2
  image\gpu\sdl\glSetFenceNV(input_fence input_condition)
  ```

  Source: [SDL_opengl_glext.h:10278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10278) · [LMX adapter: image.lm2:31973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31973) · [gl.xml:23406](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23406)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56381e6ac0a47750).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSignalVkFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8251)

  **Call shape [`glSignalVkFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8251):**

  ```lm2
  image\gpu\sdl\glSignalVkFenceNV(input_vkFence)
  ```

  Source: [SDL_opengl_glext.h:10185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10185) · [LMX adapter: image.lm2:8246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8246) · [gl.xml:29722](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29722)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d4becd43e1c41a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSyncTextureINTEL`](../../docs/core_catalog/bindings/image.lm2#L9434)

  **Call shape [`glSyncTextureINTEL`](../../docs/core_catalog/bindings/image.lm2#L9434):**

  ```lm2
  image\gpu\sdl\glSyncTextureINTEL(input_texture)
  ```

  Source: [SDL_opengl_glext.h:9588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9588) · [LMX adapter: image.lm2:9419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9419) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53fcc9646a66f113).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTestFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8486)

  **Call shape [`glTestFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8486):**

  ```lm2
  image\gpu\sdl\glTestFenceAPPLE(input_fence)
  ```

  Source: [SDL_opengl_glext.h:6159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6159) · [LMX adapter: image.lm2:8471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8471) · [gl.xml:23845](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23845)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8e63d464b67cca4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTestFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8491)

  **Call shape [`glTestFenceNV`](../../docs/core_catalog/bindings/image.lm2#L8491):**

  ```lm2
  image\gpu\sdl\glTestFenceNV(input_fence)
  ```

  Source: [SDL_opengl_glext.h:10275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10275) · [LMX adapter: image.lm2:8471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8471) · [gl.xml:23849](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23849)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3b6640c9167d1aa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWaitSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L43994)

  **Call shape [`glWaitSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L43994):**

  ```lm2
  image\gpu\sdl\glWaitSemaphoreEXT(input_semaphore input_numBufferBarriers input_buffers input_numTextureBarriers input_textures input_srcLayouts)
  ```

  Source: [SDL_opengl_glext.h:8401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8401) · [LMX adapter: image.lm2:43979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43979) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5cbf25ce73fe466).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L41935)

  **Call shape [`glWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L41935):**

  ```lm2
  image\gpu\sdl\glWaitSemaphoreui64NVX(input_waitGpu input_fenceObjectCount input_semaphoreArray input_fenceValueArray)
  ```

  Source: [SDL_opengl_glext.h:9845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9845) · [LMX adapter: image.lm2:41924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41924) · [gl.xml:29244](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29244)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4966baa44c527f79).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWaitSync`](../../docs/core_catalog/bindings/image.lm2#L31255)

  **Call shape [`glWaitSync`](../../docs/core_catalog/bindings/image.lm2#L31255):**

  ```lm2
  image\gpu\sdl\glWaitSync(input_sync input_flags input_timeout)
  ```

  Source: [SDL_opengl_glext.h:1778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1778) · [LMX adapter: image.lm2:31245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31245) · [glWaitSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glWaitSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7315b8b59e423072).

  **Further reading:** [DevDocs: glWaitSync](https://devdocs.io/opengl~4/glwaitsync.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L31284)

  **Call shape [`glWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L31284):**

  ```lm2
  image\gpu\sdl\glWaitSyncAPPLE(input_sync input_flags input_timeout)
  ```

  Source: [SDL_opengles2_gl2ext.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1016) · [LMX adapter: image.lm2:31274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-31274) · [glWaitSync.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glWaitSync.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb87643589046db5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWaitVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L8265)

  **Call shape [`glWaitVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L8265):**

  ```lm2
  image\gpu\sdl\glWaitVkSemaphoreNV(input_vkSemaphore)
  ```

  Source: [SDL_opengl_glext.h:10183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10183) · [LMX adapter: image.lm2:8255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8255) · [gl.xml:29714](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29714)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f5f74bab6a4f836).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-synchronization-barrier"></a>
### Memory barriers

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `barriers` | Mask of subsequent access types that must observe preceding GPU writes. |

- [`image\gpu\glBlendBarrierKHR`](../../docs/core_catalog/bindings/image.lm2#L48198)

  **Call shape [`glBlendBarrierKHR`](../../docs/core_catalog/bindings/image.lm2#L48198):**

  ```lm2
  image\gpu\sdl\glBlendBarrierKHR()
  ```

  Source: [SDL_opengl_glext.h:5256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-5256) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ecd3bc43c6586b68).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L48203)

  **Call shape [`glBlendBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L48203):**

  ```lm2
  image\gpu\sdl\glBlendBarrierNV()
  ```

  <a id="worked-capi_b02965e9348bc565"></a>
  **LMX example · `glBlendBarrierNV`**

  Count calls to `glBlendBarrierNV` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sdl\glBlendBarrierNV()
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  Source: [SDL_opengl_glext.h:9969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9969) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b02965e9348bc565).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferFetchBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L48278)

  **Call shape [`glFramebufferFetchBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L48278):**

  ```lm2
  image\gpu\sdl\glFramebufferFetchBarrierEXT()
  ```

  Source: [SDL_opengl_glext.h:8455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8455) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_db0899450df1e82a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFramebufferFetchBarrierQCOM`](../../docs/core_catalog/bindings/image.lm2#L48448)

  **Call shape [`glFramebufferFetchBarrierQCOM`](../../docs/core_catalog/bindings/image.lm2#L48448):**

  ```lm2
  image\gpu\sdl\glFramebufferFetchBarrierQCOM()
  ```

  Source: [SDL_opengles2_gl2ext.h:3929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-3929) · [LMX adapter: image.lm2:48443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48443)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f8ae60448c461adb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMemoryBarrier`](../../docs/core_catalog/bindings/image.lm2#L3646)

  **Call shape [`glMemoryBarrier`](../../docs/core_catalog/bindings/image.lm2#L3646):**

  ```lm2
  image\gpu\sdl\glMemoryBarrier(input_barriers)
  ```

  Source: [SDL_opengl_glext.h:2454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-2454) · [LMX adapter: image.lm2:3641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3641) · [glMemoryBarrier.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMemoryBarrier.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e51c87c76b9a82e1).

  **Further reading:** [DevDocs: glMemoryBarrier](https://devdocs.io/opengl~4/glmemorybarrier.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMemoryBarrierByRegion`](../../docs/core_catalog/bindings/image.lm2#L3651)

  **Call shape [`glMemoryBarrierByRegion`](../../docs/core_catalog/bindings/image.lm2#L3651):**

  ```lm2
  image\gpu\sdl\glMemoryBarrierByRegion(input_barriers)
  ```

  Source: [SDL_opengl_glext.h:3115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3115) · [LMX adapter: image.lm2:3641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3641) · [glMemoryBarrier.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMemoryBarrier.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24e9b54b4cdf9eca).

  **Further reading:** [DevDocs: glMemoryBarrierByRegion](https://devdocs.io/opengl~4/glmemorybarrier.xhtml#glMemoryBarrierByRegion) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMemoryBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L3656)

  **Call shape [`glMemoryBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L3656):**

  ```lm2
  image\gpu\sdl\glMemoryBarrierEXT(input_barriers)
  ```

  Source: [SDL_opengl_glext.h:8524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8524) · [LMX adapter: image.lm2:3641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-3641) · [glMemoryBarrier.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMemoryBarrier.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ead26341cc29adfe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMulticastBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L48288)

  **Call shape [`glMulticastBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L48288):**

  ```lm2
  image\gpu\sdl\glMulticastBarrierNV()
  ```

  Source: [SDL_opengl_glext.h:10453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10453) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c49fa53cf0fd73de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureBarrier`](../../docs/core_catalog/bindings/image.lm2#L48353)

  **Call shape [`glTextureBarrier`](../../docs/core_catalog/bindings/image.lm2#L48353):**

  ```lm2
  image\gpu\sdl\glTextureBarrier()
  ```

  Source: [SDL_opengl_glext.h:3138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3138) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d8c659e83f2c5bc).

  **Further reading:** [DevDocs: glTextureBarrier](https://devdocs.io/opengl~4/gltexturebarrier.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTextureBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L48358)

  **Call shape [`glTextureBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L48358):**

  ```lm2
  image\gpu\sdl\glTextureBarrierNV()
  ```

  Source: [SDL_opengl_glext.h:11508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11508) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c48597817695082).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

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

- [`image\gpu\glAcquireKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L42272)

  **Call shape [`glAcquireKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L42272):**

  ```lm2
  image\gpu\sdl\glAcquireKeyedMutexWin32EXT(input_memory input_key input_timeout)
  ```

  Source: [SDL_opengl_glext.h:9360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9360) · [LMX adapter: image.lm2:42263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42263) · [gl.xml:7330](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7330)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b8fdf1ecdac58bf9).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateSemaphoresNV`](../../docs/core_catalog/bindings/image.lm2#L30535)

  **Call shape [`glCreateSemaphoresNV`](../../docs/core_catalog/bindings/image.lm2#L30535):**

  ```lm2
  image\gpu\sdl\glCreateSemaphoresNV(input_n input_semaphores)
  ```

  Source: [SDL_opengl_glext.h:11676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11676) · [LMX adapter: image.lm2:30528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30528) · [gl.xml:10491](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10491)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e2513879ee732df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L30951)

  **Call shape [`glDeleteSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L30951):**

  ```lm2
  image\gpu\sdl\glDeleteSemaphoresEXT(input_n input_semaphores)
  ```

  Source: [SDL_opengl_glext.h:8397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8397) · [LMX adapter: image.lm2:30944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30944) · [gl.xml:10882](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10882)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7cf12405fe89ac66).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L30541)

  **Call shape [`glGenSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L30541):**

  ```lm2
  image\gpu\sdl\glGenSemaphoresEXT(input_n input_semaphores)
  ```

  Source: [SDL_opengl_glext.h:8396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8396) · [LMX adapter: image.lm2:30528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30528) · [gl.xml:12958](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12958)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28598cf4a4153ac3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L35760)

  **Call shape [`glGetSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L35760):**

  ```lm2
  image\gpu\sdl\glGetSemaphoreParameterivNV(input_semaphore input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11678) · [LMX adapter: image.lm2:35751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35751) · [gl.xml:15266](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15266)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e41868ab01f308b1).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L36151)

  **Call shape [`glGetSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L36151):**

  ```lm2
  image\gpu\sdl\glGetSemaphoreParameterui64vEXT(input_semaphore input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8400) · [LMX adapter: image.lm2:36142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36142) · [gl.xml:15272](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15272)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87bcf554adc2be08).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glImportSemaphoreFdEXT`](../../docs/core_catalog/bindings/image.lm2#L33124)

  **Call shape [`glImportSemaphoreFdEXT`](../../docs/core_catalog/bindings/image.lm2#L33124):**

  ```lm2
  image\gpu\sdl\glImportSemaphoreFdEXT(input_semaphore input_handleType input_fd)
  ```

  Source: [SDL_opengl_glext.h:8410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8410) · [LMX adapter: image.lm2:33115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-33115) · [gl.xml:16649](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16649)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d21d9a0612e4fb2).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glImportSemaphoreWin32HandleEXT`](../../docs/core_catalog/bindings/image.lm2#L35085)

  **Call shape [`glImportSemaphoreWin32HandleEXT`](../../docs/core_catalog/bindings/image.lm2#L35085):**

  ```lm2
  image\gpu\sdl\glImportSemaphoreWin32HandleEXT(input_semaphore input_handleType input_handle)
  ```

  Source: [SDL_opengl_glext.h:8421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8421) · [LMX adapter: image.lm2:35076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-35076) · [gl.xml:16655](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16655)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95094755149e0b87).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glImportSemaphoreWin32NameEXT`](../../docs/core_catalog/bindings/image.lm2#L34961)

  **Call shape [`glImportSemaphoreWin32NameEXT`](../../docs/core_catalog/bindings/image.lm2#L34961):**

  ```lm2
  image\gpu\sdl\glImportSemaphoreWin32NameEXT(input_semaphore input_handleType input_name)
  ```

  Source: [SDL_opengl_glext.h:8422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8422) · [LMX adapter: image.lm2:34952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-34952) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d72f1f47f959040).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L9314)

  **Call shape [`glIsSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L9314):**

  ```lm2
  image\gpu\sdl\glIsSemaphoreEXT(input_semaphore)
  ```

  <a id="worked-capi_30020007aced7bd3"></a>
  **LMX example · `glIsSemaphoreEXT`**

  Collect the inputs of `glIsSemaphoreEXT` in one method description.

  ```lm2
  ReadGlIsSemaphoreEXT:
      image\gpu\sdl\GLuint: semaphore
      return: image\gpu\sdl\GLAPI_GLboolean_APIENTRY
      run:
          return: image\gpu\sdl\glIsSemaphoreEXT(semaphore)
  ```

  Calling `run` yields a `GLAPI_GLboolean_APIENTRY` value that another method of the same input type can receive.

  Source: [SDL_opengl_glext.h:8398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8398) · [LMX adapter: image.lm2:9309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-9309) · [gl.xml:17052](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17052)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_30020007aced7bd3).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glReleaseKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L42080)

  **Call shape [`glReleaseKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L42080):**

  ```lm2
  image\gpu\sdl\glReleaseKeyedMutexWin32EXT(input_memory input_key)
  ```

  Source: [SDL_opengl_glext.h:9361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9361) · [LMX adapter: image.lm2:42073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-42073) · [gl.xml:22419](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22419)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_00f568cabd94ab34).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L36446)

  **Call shape [`glSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L36446):**

  ```lm2
  image\gpu\sdl\glSemaphoreParameterivNV(input_semaphore input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:11677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11677) · [LMX adapter: image.lm2:36437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36437) · [gl.xml:23364](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23364)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_093e54cdb1684882).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L36560)

  **Call shape [`glSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L36560):**

  ```lm2
  image\gpu\sdl\glSemaphoreParameterui64vEXT(input_semaphore input_pname input_params)
  ```

  Source: [SDL_opengl_glext.h:8399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8399) · [LMX adapter: image.lm2:36551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-36551) · [gl.xml:23370](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23370)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_20c3784b6f26dc46).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSignalSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L43975)

  **Call shape [`glSignalSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L43975):**

  ```lm2
  image\gpu\sdl\glSignalSemaphoreEXT(input_semaphore input_numBufferBarriers input_buffers input_numTextureBarriers input_textures input_dstLayouts)
  ```

  Source: [SDL_opengl_glext.h:8402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-8402) · [LMX adapter: image.lm2:43960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-43960) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_782e294fe186541f).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSignalSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L41920)

  **Call shape [`glSignalSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L41920):**

  ```lm2
  image\gpu\sdl\glSignalSemaphoreui64NVX(input_signalGpu input_fenceObjectCount input_semaphoreArray input_fenceValueArray)
  ```

  Source: [SDL_opengl_glext.h:9844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9844) · [LMX adapter: image.lm2:41909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-41909) · [gl.xml:23539](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23539)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d644db5c588b16c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glSignalVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L8260)

  **Call shape [`glSignalVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L8260):**

  ```lm2
  image\gpu\sdl\glSignalVkSemaphoreNV(input_vkSemaphore)
  ```

  Source: [SDL_opengl_glext.h:10184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-10184) · [LMX adapter: image.lm2:8255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-8255) · [gl.xml:29718](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29718)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e6b0a46e1b176619).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-synchronization-submission"></a>
### Submission and command visibility

**Arguments**

Flush submits queued commands; Finish waits for completion. These OpenGL variants take no arguments.

| Parameters | Meaning and use |
| --- | --- |
| `renderer` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `buffer`, `target`, `offset`, `size`, `length`, `pointer` | Buffer or client-memory address and range whose changes are published/checked; offsets and lengths are bytes. |

- [`image\gpu\FlushRenderer`](../../docs/core_catalog/bindings/image.lm2#L48751)

  Force the rendering context to flush any pending commands and state.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_FlushRenderer`](../../docs/core_catalog/bindings/image.lm2#L48751):**

  ```lm2
  image\gpu\sdl\FlushRenderer(input_renderer)
  ```

  <a id="worked-capi_2e2474d3ab74699b"></a>
  **LMX example · `SDL_FlushRenderer`**

  Record the answer from `FlushRenderer` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\FlushRenderer(renderer)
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

  Source: [SDL_render.h:2656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2656) · [LMX adapter: image.lm2:48744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48744) · [SDL_render.h:2687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=en#line-2687) · [LMX adapter: image.lm2:48744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48744)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2e2474d3ab74699b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_FlushRenderer](https://wiki.libsdl.org/SDL3/SDL_FlushRenderer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlush`](../../docs/core_catalog/bindings/image.lm2#L48391)

  **Call shape [`glFlush`](../../docs/core_catalog/bindings/image.lm2#L48391):**

  ```lm2
  image\gpu\sdl\glFlush()
  ```

  Source: [SDL_opengl.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=en#line-874) · [LMX adapter: image.lm2:48371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48371)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4af6b23e50ed69e7).

  **Further reading:** [DevDocs: glFlush](https://devdocs.io/opengl~4/glflush.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlushMappedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L21536)

  **Call shape [`glFlushMappedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L21536):**

  ```lm2
  image\gpu\sdl\glFlushMappedBufferRange(input_target input_offset input_length)
  ```

  Source: [SDL_opengl_glext.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-1581) · [LMX adapter: image.lm2:21526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21526) · [glFlushMappedBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFlushMappedBufferRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b170830eb9645a5d).

  **Further reading:** [DevDocs: glFlushMappedBufferRange](https://devdocs.io/opengl~4/glflushmappedbufferrange.xhtml) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlushMappedBufferRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L21564)

  **Call shape [`glFlushMappedBufferRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L21564):**

  ```lm2
  image\gpu\sdl\glFlushMappedBufferRangeAPPLE(input_target input_offset input_size)
  ```

  Source: [SDL_opengl_glext.h:6192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6192) · [LMX adapter: image.lm2:21554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21554) · [glFlushMappedBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFlushMappedBufferRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35963741760eaf5e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlushMappedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L21550)

  **Call shape [`glFlushMappedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L21550):**

  ```lm2
  image\gpu\sdl\glFlushMappedBufferRangeEXT(input_target input_offset input_length)
  ```

  Source: [SDL_opengles2_gl2ext.h:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=en#line-1532) · [LMX adapter: image.lm2:21540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-21540) · [glFlushMappedBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFlushMappedBufferRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_22013129cd879b93).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlushMappedNamedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L40300)

  **Call shape [`glFlushMappedNamedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L40300):**

  ```lm2
  image\gpu\sdl\glFlushMappedNamedBufferRange(input_buffer input_offset input_length)
  ```

  Source: [SDL_opengl_glext.h:3034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-3034) · [LMX adapter: image.lm2:40291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40291) · [glFlushMappedBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFlushMappedBufferRange.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8c42385f957c2b4).

  **Further reading:** [DevDocs: glFlushMappedNamedBufferRange](https://devdocs.io/opengl~4/glflushmappedbufferrange.xhtml#glFlushMappedNamedBufferRange) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlushMappedNamedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L40307)

  **Call shape [`glFlushMappedNamedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L40307):**

  ```lm2
  image\gpu\sdl\glFlushMappedNamedBufferRangeEXT(input_buffer input_offset input_length)
  ```

  Source: [SDL_opengl_glext.h:7572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-7572) · [LMX adapter: image.lm2:40291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-40291) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_704e8e9b5dc342c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlushPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L5380)

  **Call shape [`glFlushPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L5380):**

  ```lm2
  image\gpu\sdl\glFlushPixelDataRangeNV(input_target)
  ```

  Source: [SDL_opengl_glext.h:11130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11130) · [LMX adapter: image.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5363)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ac3348e1e62e2af0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlushRasterSGIX`](../../docs/core_catalog/bindings/image.lm2#L48263)

  **Call shape [`glFlushRasterSGIX`](../../docs/core_catalog/bindings/image.lm2#L48263):**

  ```lm2
  image\gpu\sdl\glFlushRasterSGIX()
  ```

  Source: [SDL_opengl_glext.h:12653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-12653) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_188c49e1b698065a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlushStaticDataIBM`](../../docs/core_catalog/bindings/image.lm2#L5385)

  **Call shape [`glFlushStaticDataIBM`](../../docs/core_catalog/bindings/image.lm2#L5385):**

  ```lm2
  image\gpu\sdl\glFlushStaticDataIBM(input_target)
  ```

  Source: [SDL_opengl_glext.h:9484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-9484) · [LMX adapter: image.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-5363)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f4c4c8351e1a8aa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlushVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30186)

  **Call shape [`glFlushVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30186):**

  ```lm2
  image\gpu\sdl\glFlushVertexArrayRangeAPPLE(input_length input_pointer)
  ```

  Source: [SDL_opengl_glext.h:6281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-6281) · [LMX adapter: image.lm2:30179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-30179) · [gl.xml:12224](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12224)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_97afc7ed6ae92b43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glFlushVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L48268)

  **Call shape [`glFlushVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L48268):**

  ```lm2
  image\gpu\sdl\glFlushVertexArrayRangeNV()
  ```

  Source: [SDL_opengl_glext.h:11823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=en#line-11823) · [LMX adapter: image.lm2:48178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-48178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a362c2a3d1df91d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
