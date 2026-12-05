# GPU synchronization

GPU synchronization — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2834) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\GetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L28087) — Get VSync of the given renderer.
- [`image\gpu\QueryGPUFence`](../../docs/core_catalog/bindings/image.lm2#L27335) — Checks the status of a fence.
- [`image\gpu\ReleaseGPUFence`](../../docs/core_catalog/bindings/image.lm2#L27340) — Releases a fence obtained from SDL_SubmitGPUCommandBufferAndAcquireFence.
- [`image\gpu\SetRenderVSync`](../../docs/core_catalog/bindings/image.lm2#L7322) — Toggle VSync of the given renderer.
- [`image\gpu\SubmitGPUCommandBufferAndAcquireFence`](../../docs/core_catalog/bindings/image.lm2#L26928) — Submits a command buffer so its commands can be processed on the GPU, and acquires a fence associated with the command buffer.
- [`image\gpu\WaitForGPUFences`](../../docs/core_catalog/bindings/image.lm2#L7161) — Blocks the thread until the given fences are signaled.
- [`image\gpu\WaitForGPUIdle`](../../docs/core_catalog/bindings/image.lm2#L27249) — Blocks the thread until the GPU is completely idle.
- [`image\gpu\glAsyncCopyBufferSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L5445)
- [`image\gpu\glAsyncCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L5478)
- [`image\gpu\glClientWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L5359)
- [`image\gpu\glClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L7097)
- [`image\gpu\glClientWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L7102)
- [`image\gpu\glCreateProgressFenceNVX`](../../docs/core_catalog/bindings/image.lm2#L24622)
- [`image\gpu\glCreateSyncFromCLeventARB`](../../docs/core_catalog/bindings/image.lm2#L8299)
- [`image\gpu\glDeleteFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L4790)
- [`image\gpu\glDeleteFencesNV`](../../docs/core_catalog/bindings/image.lm2#L4795)
- [`image\gpu\glDeleteSync`](../../docs/core_catalog/bindings/image.lm2#L26354)
- [`image\gpu\glDeleteSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L26359)
- [`image\gpu\glFenceSync`](../../docs/core_catalog/bindings/image.lm2#L29547)
- [`image\gpu\glFenceSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29552)
- [`image\gpu\glFinish`](../../docs/core_catalog/bindings/image.lm2#L24687)
- [`image\gpu\glFinishAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L27569)
- [`image\gpu\glFinishFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29764)
- [`image\gpu\glFinishFenceNV`](../../docs/core_catalog/bindings/image.lm2#L29769)
- [`image\gpu\glFinishObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L8808)
- [`image\gpu\glFinishTextureSUNX`](../../docs/core_catalog/bindings/image.lm2#L24692)
- [`image\gpu\glGenFencesAPPLE`](../../docs/core_catalog/bindings/image.lm2#L4800)
- [`image\gpu\glGenFencesNV`](../../docs/core_catalog/bindings/image.lm2#L4805)
- [`image\gpu\glGetFenceivNV`](../../docs/core_catalog/bindings/image.lm2#L20193)
- [`image\gpu\glGetSynciv`](../../docs/core_catalog/bindings/image.lm2#L7029)
- [`image\gpu\glGetSyncivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L7034)
- [`image\gpu\glImportSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L15051)
- [`image\gpu\glIsFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29774)
- [`image\gpu\glIsFenceNV`](../../docs/core_catalog/bindings/image.lm2#L29779)
- [`image\gpu\glIsSync`](../../docs/core_catalog/bindings/image.lm2#L26364)
- [`image\gpu\glIsSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L26369)
- [`image\gpu\glMulticastWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L31478)
- [`image\gpu\glPollAsyncSGIX`](../../docs/core_catalog/bindings/image.lm2#L27574)
- [`image\gpu\glSetFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29784)
- [`image\gpu\glSetFenceNV`](../../docs/core_catalog/bindings/image.lm2#L29805)
- [`image\gpu\glSignalVkFenceNV`](../../docs/core_catalog/bindings/image.lm2#L26494)
- [`image\gpu\glSyncTextureINTEL`](../../docs/core_catalog/bindings/image.lm2#L32074)
- [`image\gpu\glTestFenceAPPLE`](../../docs/core_catalog/bindings/image.lm2#L29789)
- [`image\gpu\glTestFenceNV`](../../docs/core_catalog/bindings/image.lm2#L29794)
- [`image\gpu\glWaitSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L22180)
- [`image\gpu\glWaitSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L12338)
- [`image\gpu\glWaitSync`](../../docs/core_catalog/bindings/image.lm2#L7107)
- [`image\gpu\glWaitSyncAPPLE`](../../docs/core_catalog/bindings/image.lm2#L7112)
- [`image\gpu\glWaitVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L26509)

<a id="family-synchronization-barrier"></a>
### Memory barriers

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `barriers` | Mask of subsequent access types that must observe preceding GPU writes. |

- [`image\gpu\glBlendBarrierKHR`](../../docs/core_catalog/bindings/image.lm2#L24602)
- [`image\gpu\glBlendBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L24607)
- [`image\gpu\glFramebufferFetchBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L24717)
- [`image\gpu\glFramebufferFetchBarrierQCOM`](../../docs/core_catalog/bindings/image.lm2#L24722)
- [`image\gpu\glMemoryBarrier`](../../docs/core_catalog/bindings/image.lm2#L29224)
- [`image\gpu\glMemoryBarrierByRegion`](../../docs/core_catalog/bindings/image.lm2#L29229)
- [`image\gpu\glMemoryBarrierEXT`](../../docs/core_catalog/bindings/image.lm2#L29234)
- [`image\gpu\glMulticastBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L24772)
- [`image\gpu\glTextureBarrier`](../../docs/core_catalog/bindings/image.lm2#L24872)
- [`image\gpu\glTextureBarrierNV`](../../docs/core_catalog/bindings/image.lm2#L24877)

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

- [`image\gpu\glAcquireKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L15063)
- [`image\gpu\glCreateSemaphoresNV`](../../docs/core_catalog/bindings/image.lm2#L5081)
- [`image\gpu\glDeleteSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L5086)
- [`image\gpu\glGenSemaphoresEXT`](../../docs/core_catalog/bindings/image.lm2#L5091)
- [`image\gpu\glGetSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L21022)
- [`image\gpu\glGetSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L21027)
- [`image\gpu\glImportSemaphoreFdEXT`](../../docs/core_catalog/bindings/image.lm2#L17435)
- [`image\gpu\glImportSemaphoreWin32HandleEXT`](../../docs/core_catalog/bindings/image.lm2#L20998)
- [`image\gpu\glImportSemaphoreWin32NameEXT`](../../docs/core_catalog/bindings/image.lm2#L21010)
- [`image\gpu\glIsSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L31383)
- [`image\gpu\glReleaseKeyedMutexWin32EXT`](../../docs/core_catalog/bindings/image.lm2#L13793)
- [`image\gpu\glSemaphoreParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L21032)
- [`image\gpu\glSemaphoreParameterui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L21037)
- [`image\gpu\glSignalSemaphoreEXT`](../../docs/core_catalog/bindings/image.lm2#L22165)
- [`image\gpu\glSignalSemaphoreui64NVX`](../../docs/core_catalog/bindings/image.lm2#L12325)
- [`image\gpu\glSignalVkSemaphoreNV`](../../docs/core_catalog/bindings/image.lm2#L26504)

<a id="family-synchronization-submission"></a>
### Submission and command visibility

**Arguments**

Flush submits queued commands; Finish waits for completion. These OpenGL variants take no arguments.

| Parameters | Meaning and use |
| --- | --- |
| `renderer` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `buffer`, `target`, `offset`, `size`, `length`, `pointer` | Buffer or client-memory address and range whose changes are published/checked; offsets and lengths are bytes. |

- [`image\gpu\FlushRenderer`](../../docs/core_catalog/bindings/image.lm2#L27811) — Force the rendering context to flush any pending commands and state.
- [`image\gpu\glFlush`](../../docs/core_catalog/bindings/image.lm2#L24697)
- [`image\gpu\glFlushMappedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L14810)
- [`image\gpu\glFlushMappedBufferRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L14827)
- [`image\gpu\glFlushMappedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L14815)
- [`image\gpu\glFlushMappedNamedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L14683)
- [`image\gpu\glFlushMappedNamedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L14688)
- [`image\gpu\glFlushPixelDataRangeNV`](../../docs/core_catalog/bindings/image.lm2#L31559)
- [`image\gpu\glFlushRasterSGIX`](../../docs/core_catalog/bindings/image.lm2#L24702)
- [`image\gpu\glFlushStaticDataIBM`](../../docs/core_catalog/bindings/image.lm2#L31564)
- [`image\gpu\glFlushVertexArrayRangeAPPLE`](../../docs/core_catalog/bindings/image.lm2#L4666)
- [`image\gpu\glFlushVertexArrayRangeNV`](../../docs/core_catalog/bindings/image.lm2#L24707)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
