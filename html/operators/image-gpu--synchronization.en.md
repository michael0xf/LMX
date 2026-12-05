# GPU synchronization

GPU synchronization — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L3117) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\GetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L78010) — Get VSync of the given renderer.
- [`image\gpu\QueryGPUFence`](../../docs/core_catalog/bindings/image.lm2#L78038) — Checks the status of a fence.
- [`image\gpu\ReleaseGPUFence`](../../docs/core_catalog/bindings/image.lm2#L78041) — Releases a fence obtained from SDL_SubmitGPUCommandBufferAndAcquireFence.
- [`image\gpu\SetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L78093) — Toggle VSync of the given renderer.
- [`image\gpu\SubmitGPUCommandBufferAndAcquireFence`](../../docs/core_catalog/bindings/image.lm2#L78103) — Submits a command buffer so its commands can be processed on the GPU, and acquires a fence associated with the command buffer.
- [`image\gpu\WaitForGPUFences`](../../docs/core_catalog/bindings/image.lm2#L78119) — Blocks the thread until the given fences are signaled.
- [`image\gpu\WaitForGPUIdle`](../../docs/core_catalog/bindings/image.lm2#L78120) — Blocks the thread until the GPU is completely idle.
- [`image\gpu\glAsyncCopyBufferSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L78306)
- [`image\gpu\glAsyncCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L78307)
- [`image\gpu\glClientWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L78492)
- [`image\gpu\glClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L78493)
- [`image\gpu\glClientWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78494)
- [`image\gpu\glCreateProgressFenceNVX`](../../docs/core_catalog/bindings/image.lm2#L78690)
- [`image\gpu\glCreateSyncFromCLeventARB`](../../docs/core_catalog/bindings/image.lm2#L78701)
- [`image\gpu\glDeleteFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78728)
- [`image\gpu\glDeleteFencesNV`](../../docs/core_catalog/bindings/image.lm2#L78729)
- [`image\gpu\glDeleteSync`](../../docs/core_catalog/bindings/image.lm2#L78757)
- [`image\gpu\glDeleteSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78758)
- [`image\gpu\glFenceSync`](../../docs/core_catalog/bindings/image.lm2#L78951)
- [`image\gpu\glFenceSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78952)
- [`image\gpu\glFinish`](../../docs/core_catalog/bindings/image.lm2#L78954)
- [`image\gpu\glFinishAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L78955)
- [`image\gpu\glFinishFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78956)
- [`image\gpu\glFinishFenceNV`](../../docs/core_catalog/bindings/image.lm2#L78957)
- [`image\gpu\glFinishObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78958)
- [`image\gpu\glFinishTextureSUNX`](../../docs/core_catalog/bindings/image.lm2#L78959)
- [`image\gpu\glGenFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79054)
- [`image\gpu\glGenFencesNV`](../../docs/core_catalog/bindings/image.lm2#L79055)
- [`image\gpu\glGetFenceivNV`](../../docs/core_catalog/bindings/image.lm2#L79165)
- [`image\gpu\glGetSynciv`](../../docs/core_catalog/bindings/image.lm2#L79421)
- [`image\gpu\glGetSyncivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79422)
- [`image\gpu\glImportSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L79608)
- [`image\gpu\glIsFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79653)
- [`image\gpu\glIsFenceNV`](../../docs/core_catalog/bindings/image.lm2#L79654)
- [`image\gpu\glIsSync`](../../docs/core_catalog/bindings/image.lm2#L79683)
- [`image\gpu\glIsSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79684)
- [`image\gpu\glMulticastWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L79995)
- [`image\gpu\glPollAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L80160)
- [`image\gpu\glSetFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L80570)
- [`image\gpu\glSetFenceNV`](../../docs/core_catalog/bindings/image.lm2#L80571)
- [`image\gpu\glSignalVkFenceNV`](../../docs/core_catalog/bindings/image.lm2#L80594)
- [`image\gpu\glSyncTextureINTEL`](../../docs/core_catalog/bindings/image.lm2#L80627)
- [`image\gpu\glTestFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L80643)
- [`image\gpu\glTestFenceNV`](../../docs/core_catalog/bindings/image.lm2#L80644)
- [`image\gpu\glWaitSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L81411)
- [`image\gpu\glWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L81412)
- [`image\gpu\glWaitSync`](../../docs/core_catalog/bindings/image.lm2#L81413)
- [`image\gpu\glWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L81414)
- [`image\gpu\glWaitVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L81415)

<a id="family-synchronization-barrier"></a>
### Memory barriers

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `barriers` | Mask of subsequent access types that must observe preceding GPU writes. |

- [`image\gpu\glBlendBarrierKHR`](../../docs/core_catalog/bindings/image.lm2#L78394)
- [`image\gpu\glBlendBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L78395)
- [`image\gpu\glFramebufferFetchBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L79010)
- [`image\gpu\glFramebufferFetchBarrierQCOM`](../../docs/core_catalog/bindings/image.lm2#L79011)
- [`image\gpu\glMemoryBarrier`](../../docs/core_catalog/bindings/image.lm2#L79818)
- [`image\gpu\glMemoryBarrierByRegion`](../../docs/core_catalog/bindings/image.lm2#L79819)
- [`image\gpu\glMemoryBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L79820)
- [`image\gpu\glMulticastBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L79982)
- [`image\gpu\glTextureBarrier`](../../docs/core_catalog/bindings/image.lm2#L80808)
- [`image\gpu\glTextureBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L80809)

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

- [`image\gpu\glAcquireKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L78283)
- [`image\gpu\glCreateSemaphoresNV`](../../docs/core_catalog/bindings/image.lm2#L78694)
- [`image\gpu\glDeleteSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L78754)
- [`image\gpu\glGenSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L79075)
- [`image\gpu\glGetSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L79404)
- [`image\gpu\glGetSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L79405)
- [`image\gpu\glImportSemaphoreFdEXT`](../../docs/core_catalog/bindings/image.lm2#L79605)
- [`image\gpu\glImportSemaphoreWin32HandleEXT`](../../docs/core_catalog/bindings/image.lm2#L79606)
- [`image\gpu\glImportSemaphoreWin32NameEXT`](../../docs/core_catalog/bindings/image.lm2#L79607)
- [`image\gpu\glIsSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L79680)
- [`image\gpu\glReleaseKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L80439)
- [`image\gpu\glSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L80566)
- [`image\gpu\glSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L80567)
- [`image\gpu\glSignalSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L80592)
- [`image\gpu\glSignalSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L80593)
- [`image\gpu\glSignalVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L80595)

<a id="family-synchronization-submission"></a>
### Submission and command visibility

**Arguments**

Flush submits queued commands; Finish waits for completion. These OpenGL variants take no arguments.

| Parameters | Meaning and use |
| --- | --- |
| `renderer` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `buffer`, `target`, `offset`, `size`, `length`, `pointer` | Buffer or client-memory address and range whose changes are published/checked; offsets and lengths are bytes. |

- [`image\gpu\FlushRenderer`](../../docs/core_catalog/bindings/image.lm2#L77974) — Force the rendering context to flush any pending commands and state.
- [`image\gpu\glFlush`](../../docs/core_catalog/bindings/image.lm2#L78960)
- [`image\gpu\glFlushMappedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L78961)
- [`image\gpu\glFlushMappedBufferRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78962)
- [`image\gpu\glFlushMappedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L78963)
- [`image\gpu\glFlushMappedNamedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L78964)
- [`image\gpu\glFlushMappedNamedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L78965)
- [`image\gpu\glFlushPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L78966)
- [`image\gpu\glFlushRasterSGIX`](../../docs/core_catalog/bindings/image.lm2#L78967)
- [`image\gpu\glFlushStaticDataIBM`](../../docs/core_catalog/bindings/image.lm2#L78968)
- [`image\gpu\glFlushVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78969)
- [`image\gpu\glFlushVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L78970)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
