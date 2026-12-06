# GPU synchronization

GPU synchronization — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2277) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\GetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L43605)

  Get VSync of the given renderer.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  image\gpu\sdl\GetRenderVSync(renderer := input_renderer; vsync := input_vsync)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_render.h:2789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2789) · [SDL_render.h:2804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2804)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cd3ded038299ddc4).

- [`image\gpu\QueryGPUFence`](../../docs/core_catalog/bindings/image.lm2#L42270)

  Checks the status of a fence.

  **Result:** true if the fence is signaled, false if it is not.

  **Call shape:**

  ```lm2
  image\gpu\sdl\QueryGPUFence(device := input_device; fence := input_fence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.h:4479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4479) · [SDL_gpu.h:4490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4490)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d5883d15a951661).

- [`image\gpu\ReleaseGPUFence`](../../docs/core_catalog/bindings/image.lm2#L42281)

  Releases a fence obtained from SDL_SubmitGPUCommandBufferAndAcquireFence.

  **Call shape:**

  ```lm2
  image\gpu\sdl\ReleaseGPUFence(device := input_device; fence := input_fence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.h:4494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4494) · [SDL_gpu.h:4506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4506)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b507c127b1692701).

- [`image\gpu\SetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L43136)

  Toggle VSync of the given renderer.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  image\gpu\sdl\SetRenderVSync(renderer := input_renderer; vsync := input_vsync)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_render.h:2761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2761) · [SDL_render.h:2784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2784)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ec625bae9005c477).

- [`image\gpu\SubmitGPUCommandBufferAndAcquireFence`](../../docs/core_catalog/bindings/image.lm2#L44535)

  Submits a command buffer so its commands can be processed on the GPU, and acquires a fence associated with the command buffer.

  **Result:** a fence associated with the command buffer, or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape:**

  ```lm2
  image\gpu\sdl\SubmitGPUCommandBufferAndAcquireFence(command_buffer := input_command_buffer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.h:4391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4391) · [SDL_gpu.h:4415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4415)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f90c738c809e1114).

- [`image\gpu\WaitForGPUFences`](../../docs/core_catalog/bindings/image.lm2#L42117)

  Blocks the thread until the given fences are signaled.

  **Result:** true on success, false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  image\gpu\sdl\WaitForGPUFences(device := input_device; wait_all := input_wait_all; fences := input_fences; num_fences := input_num_fences)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.h:4457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4457) · [SDL_gpu.h:4473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4473)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79c4c761f353ac5f).

- [`image\gpu\WaitForGPUIdle`](../../docs/core_catalog/bindings/image.lm2#L44598)

  Blocks the thread until the GPU is completely idle.

  **Result:** true on success, false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  image\gpu\sdl\WaitForGPUIdle(device := input_device)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_gpu.h:4443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4443) · [SDL_gpu.h:4454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_gpu.h#L4454)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d8d8e63618c2377).

- [`image\gpu\glAsyncCopyBufferSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L27410)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glAsyncCopyBufferSubDataNVX(waitSemaphoreCount := input_waitSemaphoreCount; waitSemaphoreArray := input_waitSemaphoreArray; fenceValueArray := input_fenceValueArray; readGpu := input_readGpu; writeGpuMask := input_writeGpuMask; readBuffer := input_readBuffer; writeBuffer := input_writeBuffer; readOffset := input_readOffset; writeOffset := input_writeOffset; size := input_size; signalSemaphoreCount := input_signalSemaphoreCount; signalSemaphoreArray := input_signalSemaphoreArray; signalValueArray := input_signalValueArray)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9817)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c37fb1684d85df1a).

- [`image\gpu\glAsyncCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L27376)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glAsyncCopyImageSubDataNVX(waitSemaphoreCount := input_waitSemaphoreCount; waitSemaphoreArray := input_waitSemaphoreArray; waitValueArray := input_waitValueArray; srcGpu := input_srcGpu; dstGpuMask := input_dstGpuMask; srcName := input_srcName; srcTarget := input_srcTarget; srcLevel := input_srcLevel; srcX := input_srcX; srcY := input_srcY; srcZ := input_srcZ; dstName := input_dstName; dstTarget := input_dstTarget; dstLevel := input_dstLevel; dstX := input_dstX; dstY := input_dstY; dstZ := input_dstZ; srcWidth := input_srcWidth; srcHeight := input_srcHeight; srcDepth := input_srcDepth; signalSemaphoreCount := input_signalSemaphoreCount; signalSemaphoreArray := input_signalSemaphoreArray; signalValueArray := input_signalValueArray)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9818)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_01869a3192136318).

- [`image\gpu\glClientWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L27465)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClientWaitSemaphoreui64NVX(fenceObjectCount := input_fenceObjectCount; semaphoreArray := input_semaphoreArray; fenceValueArray := input_fenceValueArray)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9846)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1dde78b7df065e27).

- [`image\gpu\glClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L28021)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClientWaitSync(sync := input_sync; flags := input_flags; timeout := input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1777)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2d8287ad84c6b8f2).

- [`image\gpu\glClientWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28047)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glClientWaitSyncAPPLE(sync := input_sync; flags := input_flags; timeout := input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1015)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e2baadba56e1526).

- [`image\gpu\glCreateProgressFenceNVX`](../../docs/core_catalog/bindings/image.lm2#L44130)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glCreateProgressFenceNVX()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:9843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9843)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b38b9560601b3d9e).

- [`image\gpu\glCreateSyncFromCLeventARB`](../../docs/core_catalog/bindings/image.lm2#L41575)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glCreateSyncFromCLeventARB(context := input_context; event := input_event; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3265)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f3845514b233af51).

- [`image\gpu\glDeleteFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L27125)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDeleteFencesAPPLE(n := input_n; fences := input_fences)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6156)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7e5b24e08c02e939).

- [`image\gpu\glDeleteFencesNV`](../../docs/core_catalog/bindings/image.lm2#L27131)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDeleteFencesNV(n := input_n; fences := input_fences)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10272)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed45d876d7b71662).

- [`image\gpu\glDeleteSync`](../../docs/core_catalog/bindings/image.lm2#L6287)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDeleteSync(sync := input_sync)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1776)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24f7c1b582165854).

- [`image\gpu\glDeleteSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L6305)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDeleteSyncAPPLE(sync := input_sync)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1014)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8944a9cbdbcdc032).

- [`image\gpu\glFenceSync`](../../docs/core_catalog/bindings/image.lm2#L11337)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFenceSync(condition := input_condition; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1774)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6416908feadfea1d).

- [`image\gpu\glFenceSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L11348)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFenceSyncAPPLE(condition := input_condition; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1012](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1012)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e629a654f2c1acac).

- [`image\gpu\glFinish`](../../docs/core_catalog/bindings/image.lm2#L44341)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFinish()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl.h:872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L872)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d225714ffc798553).

- [`image\gpu\glFinishAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L44478)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFinishAsyncSGIX(markerp := input_markerp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12582)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7a69bb1e6d17610).

- [`image\gpu\glFinishFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L6615)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFinishFenceAPPLE(fence := input_fence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6160)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f6ea32787d580d6).

- [`image\gpu\glFinishFenceNV`](../../docs/core_catalog/bindings/image.lm2#L6620)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFinishFenceNV(fence := input_fence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10277)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c6556beed8b0bf24).

- [`image\gpu\glFinishObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L16916)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFinishObjectAPPLE(object := input_object; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6162)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33e9e1963239aacf).

- [`image\gpu\glFinishTextureSUNX`](../../docs/core_catalog/bindings/image.lm2#L44213)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFinishTextureSUNX()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:13027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L13027)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e3f9d4a2a494d007).

- [`image\gpu\glGenFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L27746)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGenFencesAPPLE(n := input_n; fences := input_fences)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6155)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_be6be9148e3d64d8).

- [`image\gpu\glGenFencesNV`](../../docs/core_catalog/bindings/image.lm2#L27752)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGenFencesNV(n := input_n; fences := input_fences)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10273)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56c366f9bbe60d83).

- [`image\gpu\glGetFenceivNV`](../../docs/core_catalog/bindings/image.lm2#L32269)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetFenceivNV(fence := input_fence; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10276)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3fc74e398218621b).

- [`image\gpu\glGetSynciv`](../../docs/core_catalog/bindings/image.lm2#L28078)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetSynciv(sync := input_sync; pname := input_pname; count := input_count; length := input_length; values := input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1780)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_80b959c6c7a899c2).

- [`image\gpu\glGetSyncivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28095)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetSyncivAPPLE(sync := input_sync; pname := input_pname; count := input_count; length := input_length; values := input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1018)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8eff852814ab9549).

- [`image\gpu\glImportSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L18969)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glImportSyncEXT(external_sync_type := input_external_sync_type; external_sync := input_external_sync; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9384)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a2e96a99b126750c).

- [`image\gpu\glIsFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L6591)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glIsFenceAPPLE(fence := input_fence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6158)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53ce13ac3fb14291).

- [`image\gpu\glIsFenceNV`](../../docs/core_catalog/bindings/image.lm2#L6596)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glIsFenceNV(fence := input_fence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10274)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_33e416d268568d58).

- [`image\gpu\glIsSync`](../../docs/core_catalog/bindings/image.lm2#L6278)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glIsSync(sync := input_sync)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1775)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84985c32d295f3c1).

- [`image\gpu\glIsSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L6296)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glIsSyncAPPLE(sync := input_sync)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1013)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f4c2a04cd4932c5).

- [`image\gpu\glMulticastWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L28219)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMulticastWaitSyncNV(signalGpu := input_signalGpu; waitGpuMask := input_waitGpuMask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10454)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd4c90ec1b73805a).

- [`image\gpu\glPollAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L44483)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glPollAsyncSGIX(markerp := input_markerp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:12583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12583)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e82c255be715d5b2).

- [`image\gpu\glSetFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L6625)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSetFenceAPPLE(fence := input_fence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6157)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_afe76d1cad5a88fb).

- [`image\gpu\glSetFenceNV`](../../docs/core_catalog/bindings/image.lm2#L28728)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSetFenceNV(fence := input_fence; condition := input_condition)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10278)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56381e6ac0a47750).

- [`image\gpu\glSignalVkFenceNV`](../../docs/core_catalog/bindings/image.lm2#L7769)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSignalVkFenceNV(vkFence := input_vkFence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10185)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d4becd43e1c41a7).

- [`image\gpu\glSyncTextureINTEL`](../../docs/core_catalog/bindings/image.lm2#L7539)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSyncTextureINTEL(texture := input_texture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9588)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53fcc9646a66f113).

- [`image\gpu\glTestFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L6601)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTestFenceAPPLE(fence := input_fence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6159)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8e63d464b67cca4f).

- [`image\gpu\glTestFenceNV`](../../docs/core_catalog/bindings/image.lm2#L6606)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTestFenceNV(fence := input_fence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10275)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3b6640c9167d1aa).

- [`image\gpu\glWaitSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L39969)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glWaitSemaphoreEXT(semaphore := input_semaphore; numBufferBarriers := input_numBufferBarriers; buffers := input_buffers; numTextureBarriers := input_numTextureBarriers; textures := input_textures; srcLayouts := input_srcLayouts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8401)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5cbf25ce73fe466).

- [`image\gpu\glWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L37752)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glWaitSemaphoreui64NVX(waitGpu := input_waitGpu; fenceObjectCount := input_fenceObjectCount; semaphoreArray := input_semaphoreArray; fenceValueArray := input_fenceValueArray)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9845)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4966baa44c527f79).

- [`image\gpu\glWaitSync`](../../docs/core_catalog/bindings/image.lm2#L28034)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glWaitSync(sync := input_sync; flags := input_flags; timeout := input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1778)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7315b8b59e423072).

- [`image\gpu\glWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L28060)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glWaitSyncAPPLE(sync := input_sync; flags := input_flags; timeout := input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1016)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fb87643589046db5).

- [`image\gpu\glWaitVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L7783)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glWaitVkSemaphoreNV(vkSemaphore := input_vkSemaphore)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10183)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f5f74bab6a4f836).

<a id="family-synchronization-barrier"></a>
### Memory barriers

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `barriers` | Mask of subsequent access types that must observe preceding GPU writes. |

- [`image\gpu\glBlendBarrierKHR`](../../docs/core_catalog/bindings/image.lm2#L44153)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glBlendBarrierKHR()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:5256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5256)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ecd3bc43c6586b68).

- [`image\gpu\glBlendBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L44158)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glBlendBarrierNV()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:9969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9969)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b02965e9348bc565).

- [`image\gpu\glFramebufferFetchBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L44233)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFramebufferFetchBarrierEXT()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:8455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8455)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_db0899450df1e82a).

- [`image\gpu\glFramebufferFetchBarrierQCOM`](../../docs/core_catalog/bindings/image.lm2#L44403)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFramebufferFetchBarrierQCOM()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengles2_gl2ext.h:3929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L3929)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f8ae60448c461adb).

- [`image\gpu\glMemoryBarrier`](../../docs/core_catalog/bindings/image.lm2#L2400)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMemoryBarrier(barriers := input_barriers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:2454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2454)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e51c87c76b9a82e1).

- [`image\gpu\glMemoryBarrierByRegion`](../../docs/core_catalog/bindings/image.lm2#L2405)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMemoryBarrierByRegion(barriers := input_barriers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3115)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24e9b54b4cdf9eca).

- [`image\gpu\glMemoryBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L2410)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMemoryBarrierEXT(barriers := input_barriers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8524)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ead26341cc29adfe).

- [`image\gpu\glMulticastBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L44243)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glMulticastBarrierNV()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:10453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10453)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c49fa53cf0fd73de).

- [`image\gpu\glTextureBarrier`](../../docs/core_catalog/bindings/image.lm2#L44308)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTextureBarrier()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:3138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3138)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7d8c659e83f2c5bc).

- [`image\gpu\glTextureBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L44313)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glTextureBarrierNV()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:11508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11508)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c48597817695082).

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

- [`image\gpu\glAcquireKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L38367)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glAcquireKeyedMutexWin32EXT(memory := input_memory; key := input_key; timeout := input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9360)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b8fdf1ecdac58bf9).

- [`image\gpu\glCreateSemaphoresNV`](../../docs/core_catalog/bindings/image.lm2#L27956)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glCreateSemaphoresNV(n := input_n; semaphores := input_semaphores)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11676)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e2513879ee732df).

- [`image\gpu\glDeleteSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L27289)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glDeleteSemaphoresEXT(n := input_n; semaphores := input_semaphores)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8397)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7cf12405fe89ac66).

- [`image\gpu\glGenSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L27962)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGenSemaphoresEXT(n := input_n; semaphores := input_semaphores)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8396)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28598cf4a4153ac3).

- [`image\gpu\glGetSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L32582)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetSemaphoreParameterivNV(semaphore := input_semaphore; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11678)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e41868ab01f308b1).

- [`image\gpu\glGetSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L32903)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glGetSemaphoreParameterui64vEXT(semaphore := input_semaphore; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8400)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_87bcf554adc2be08).

- [`image\gpu\glImportSemaphoreFdEXT`](../../docs/core_catalog/bindings/image.lm2#L29763)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glImportSemaphoreFdEXT(semaphore := input_semaphore; handleType := input_handleType; fd := input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8410)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9d21d9a0612e4fb2).

- [`image\gpu\glImportSemaphoreWin32HandleEXT`](../../docs/core_catalog/bindings/image.lm2#L32002)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glImportSemaphoreWin32HandleEXT(semaphore := input_semaphore; handleType := input_handleType; handle := input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8421)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95094755149e0b87).

- [`image\gpu\glImportSemaphoreWin32NameEXT`](../../docs/core_catalog/bindings/image.lm2#L31878)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glImportSemaphoreWin32NameEXT(semaphore := input_semaphore; handleType := input_handleType; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8422)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d72f1f47f959040).

- [`image\gpu\glIsSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L7419)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glIsSemaphoreEXT(semaphore := input_semaphore)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8398)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_30020007aced7bd3).

- [`image\gpu\glReleaseKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L38175)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glReleaseKeyedMutexWin32EXT(memory := input_memory; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9361)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_00f568cabd94ab34).

- [`image\gpu\glSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L31757)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSemaphoreParameterivNV(semaphore := input_semaphore; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11677)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_093e54cdb1684882).

- [`image\gpu\glSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L31797)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSemaphoreParameterui64vEXT(semaphore := input_semaphore; pname := input_pname; params := input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8399)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_20c3784b6f26dc46).

- [`image\gpu\glSignalSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L39950)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSignalSemaphoreEXT(semaphore := input_semaphore; numBufferBarriers := input_numBufferBarriers; buffers := input_buffers; numTextureBarriers := input_numTextureBarriers; textures := input_textures; dstLayouts := input_dstLayouts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:8402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8402)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_782e294fe186541f).

- [`image\gpu\glSignalSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L37737)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSignalSemaphoreui64NVX(signalGpu := input_signalGpu; fenceObjectCount := input_fenceObjectCount; semaphoreArray := input_semaphoreArray; fenceValueArray := input_fenceValueArray)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9844)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d644db5c588b16c3).

- [`image\gpu\glSignalVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L7778)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glSignalVkSemaphoreNV(vkSemaphore := input_vkSemaphore)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:10184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10184)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e6b0a46e1b176619).

<a id="family-synchronization-submission"></a>
### Submission and command visibility

**Arguments**

Flush submits queued commands; Finish waits for completion. These OpenGL variants take no arguments.

| Parameters | Meaning and use |
| --- | --- |
| `renderer` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `buffer`, `target`, `offset`, `size`, `length`, `pointer` | Buffer or client-memory address and range whose changes are published/checked; offsets and lengths are bytes. |

- [`image\gpu\FlushRenderer`](../../docs/core_catalog/bindings/image.lm2#L44684)

  Force the rendering context to flush any pending commands and state.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape:**

  ```lm2
  image\gpu\sdl\FlushRenderer(renderer := input_renderer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_render.h:2656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2656) · [SDL_render.h:2687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_render.h#L2687)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2e2474d3ab74699b).

- [`image\gpu\glFlush`](../../docs/core_catalog/bindings/image.lm2#L44346)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFlush()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl.h:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L874)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4af6b23e50ed69e7).

- [`image\gpu\glFlushMappedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L18983)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFlushMappedBufferRange(target := input_target; offset := input_offset; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:1581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1581)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b170830eb9645a5d).

- [`image\gpu\glFlushMappedBufferRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L19009)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFlushMappedBufferRangeAPPLE(target := input_target; offset := input_offset; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6192)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_35963741760eaf5e).

- [`image\gpu\glFlushMappedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L18996)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFlushMappedBufferRangeEXT(target := input_target; offset := input_offset; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengles2_gl2ext.h:1532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1532)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_22013129cd879b93).

- [`image\gpu\glFlushMappedNamedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L36437)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFlushMappedNamedBufferRange(buffer := input_buffer; offset := input_offset; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:3034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3034)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8c42385f957c2b4).

- [`image\gpu\glFlushMappedNamedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L36444)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFlushMappedNamedBufferRangeEXT(buffer := input_buffer; offset := input_offset; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:7572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L7572)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_704e8e9b5dc342c2).

- [`image\gpu\glFlushPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L3897)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFlushPixelDataRangeNV(target := input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:11130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11130)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ac3348e1e62e2af0).

- [`image\gpu\glFlushRasterSGIX`](../../docs/core_catalog/bindings/image.lm2#L44218)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFlushRasterSGIX()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:12653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12653)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_188c49e1b698065a).

- [`image\gpu\glFlushStaticDataIBM`](../../docs/core_catalog/bindings/image.lm2#L3902)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFlushStaticDataIBM(target := input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:9484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f4c4c8351e1a8aa).

- [`image\gpu\glFlushVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L27607)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFlushVertexArrayRangeAPPLE(length := input_length; pointer := input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_opengl_glext.h:6281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6281)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_97afc7ed6ae92b43).

- [`image\gpu\glFlushVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L44223)

  **Call shape:**

  ```lm2
  image\gpu\sdl\glFlushVertexArrayRangeNV()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_opengl_glext.h:11823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11823)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a362c2a3d1df91d).

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
