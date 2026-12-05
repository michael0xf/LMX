# GPU synchronization

GPU synchronization — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\SDL_GetRenderVSync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49508) — Get VSync of the given renderer.
- [`image\gpu\SDL_QueryGPUFence`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52515) — Checks the status of a fence.
- [`image\gpu\SDL_ReleaseGPUFence`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52972) — Releases a fence obtained from SDL_SubmitGPUCommandBufferAndAcquireFence.
- [`image\gpu\SDL_SetRenderVSync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55031) — Toggle VSync of the given renderer.
- [`image\gpu\SDL_SubmitGPUCommandBufferAndAcquireFence`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56149) — Submits a command buffer so its commands can be processed on the GPU, and acquires a fence associated with the command buffer.
- [`image\gpu\SDL_WaitForGPUFences`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56811) — Blocks the thread until the given fences are signaled.
- [`image\gpu\SDL_WaitForGPUIdle`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56826) — Blocks the thread until the GPU is completely idle.
- [`image\gpu\glAsyncCopyBufferSubDataNVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61370)
- [`image\gpu\glAsyncCopyImageSubDataNVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61394)
- [`image\gpu\glClientWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64024)
- [`image\gpu\glClientWaitSync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64038)
- [`image\gpu\glClientWaitSyncAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L64052)
- [`image\gpu\glCreateProgressFenceNVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67191)
- [`image\gpu\glCreateSyncFromCLeventARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67333)
- [`image\gpu\glDeleteFencesAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67737)
- [`image\gpu\glDeleteFencesNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67750)
- [`image\gpu\glDeleteSync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68110)
- [`image\gpu\glDeleteSyncAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68122)
- [`image\gpu\glFenceSync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70762)
- [`image\gpu\glFenceSyncAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70775)
- [`image\gpu\glFinish`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70803)
- [`image\gpu\glFinishAsyncSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70814)
- [`image\gpu\glFinishFenceAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70826)
- [`image\gpu\glFinishFenceNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70838)
- [`image\gpu\glFinishObjectAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70850)
- [`image\gpu\glFinishTextureSUNX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70863)
- [`image\gpu\glGenFencesAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72197)
- [`image\gpu\glGenFencesNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72210)
- [`image\gpu\glGetFenceivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73779)
- [`image\gpu\glGetSynciv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77459)
- [`image\gpu\glGetSyncivAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77475)
- [`image\gpu\glImportSyncEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80154)
- [`image\gpu\glIsFenceAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80746)
- [`image\gpu\glIsFenceNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80758)
- [`image\gpu\glIsSync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81113)
- [`image\gpu\glIsSyncAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81125)
- [`image\gpu\glMulticastWaitSyncNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85566)
- [`image\gpu\glPollAsyncSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87941)
- [`image\gpu\glSetFenceAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93893)
- [`image\gpu\glSetFenceNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93905)
- [`image\gpu\glSignalVkFenceNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94226)
- [`image\gpu\glSyncTextureINTEL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94704)
- [`image\gpu\glTestFenceAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94907)
- [`image\gpu\glTestFenceNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94919)
- [`image\gpu\glWaitSemaphoreEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105972)
- [`image\gpu\glWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L105989)
- [`image\gpu\glWaitSync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106004)
- [`image\gpu\glWaitSyncAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106018)
- [`image\gpu\glWaitVkSemaphoreNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106032)

<a id="family-synchronization-barrier"></a>
### Memory barriers

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `barriers` | Mask of subsequent access types that must observe preceding GPU writes. |

- [`image\gpu\glBlendBarrierKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62590)
- [`image\gpu\glBlendBarrierNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62601)
- [`image\gpu\glFramebufferFetchBarrierEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71520)
- [`image\gpu\glFramebufferFetchBarrierQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71531)
- [`image\gpu\glMemoryBarrier`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82989)
- [`image\gpu\glMemoryBarrierByRegion`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83001)
- [`image\gpu\glMemoryBarrierEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83013)
- [`image\gpu\glMulticastBarrierNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85349)
- [`image\gpu\glTextureBarrier`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97376)
- [`image\gpu\glTextureBarrierNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L97387)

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

- [`image\gpu\glAcquireKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61052)
- [`image\gpu\glCreateSemaphoresNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67242)
- [`image\gpu\glDeleteSemaphoresEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68072)
- [`image\gpu\glGenSemaphoresEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72468)
- [`image\gpu\glGetSemaphoreParameterivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77216)
- [`image\gpu\glGetSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77230)
- [`image\gpu\glImportSemaphoreFdEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80112)
- [`image\gpu\glImportSemaphoreWin32HandleEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80126)
- [`image\gpu\glImportSemaphoreWin32NameEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80140)
- [`image\gpu\glIsSemaphoreEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81077)
- [`image\gpu\glReleaseKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92063)
- [`image\gpu\glSemaphoreParameterivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93827)
- [`image\gpu\glSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L93841)
- [`image\gpu\glSignalSemaphoreEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94194)
- [`image\gpu\glSignalSemaphoreui64NVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94211)
- [`image\gpu\glSignalVkSemaphoreNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94238)

<a id="family-synchronization-submission"></a>
### Submission and command visibility

**Arguments**

Flush submits queued commands; Finish waits for completion. These OpenGL variants take no arguments.

| Parameters | Meaning and use |
| --- | --- |
| `renderer` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `buffer`, `target`, `offset`, `size`, `length`, `pointer` | Buffer or client-memory address and range whose changes are published/checked; offsets and lengths are bytes. |

- [`image\gpu\SDL_FlushRenderer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45927) — Force the rendering context to flush any pending commands and state.
- [`image\gpu\glFlush`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70874)
- [`image\gpu\glFlushMappedBufferRange`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70885)
- [`image\gpu\glFlushMappedBufferRangeAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70899)
- [`image\gpu\glFlushMappedBufferRangeEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70913)
- [`image\gpu\glFlushMappedNamedBufferRange`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70927)
- [`image\gpu\glFlushMappedNamedBufferRangeEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70941)
- [`image\gpu\glFlushPixelDataRangeNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70955)
- [`image\gpu\glFlushRasterSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70967)
- [`image\gpu\glFlushStaticDataIBM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70978)
- [`image\gpu\glFlushVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70990)
- [`image\gpu\glFlushVertexArrayRangeNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L71003)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
