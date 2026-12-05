# GPU synchronization

GPU synchronization — the SDL 3 library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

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

- `image\gpu\SDL_GetRenderVSync` — Get VSync of the given renderer.
- `image\gpu\SDL_QueryGPUFence` — Checks the status of a fence.
- `image\gpu\SDL_ReleaseGPUFence` — Releases a fence obtained from SDL_SubmitGPUCommandBufferAndAcquireFence.
- `image\gpu\SDL_SetRenderVSync` — Toggle VSync of the given renderer.
- `image\gpu\SDL_SubmitGPUCommandBufferAndAcquireFence` — Submits a command buffer so its commands can be processed on the GPU, and acquires a fence associated with the command buffer.
- `image\gpu\SDL_WaitForGPUFences` — Blocks the thread until the given fences are signaled.
- `image\gpu\SDL_WaitForGPUIdle` — Blocks the thread until the GPU is completely idle.
- `image\gpu\glAsyncCopyBufferSubDataNVX`
- `image\gpu\glAsyncCopyImageSubDataNVX`
- `image\gpu\glClientWaitSemaphoreui64NVX`
- `image\gpu\glClientWaitSync`
- `image\gpu\glClientWaitSyncAPPLE`
- `image\gpu\glCreateProgressFenceNVX`
- `image\gpu\glCreateSyncFromCLeventARB`
- `image\gpu\glDeleteFencesAPPLE`
- `image\gpu\glDeleteFencesNV`
- `image\gpu\glDeleteSync`
- `image\gpu\glDeleteSyncAPPLE`
- `image\gpu\glFenceSync`
- `image\gpu\glFenceSyncAPPLE`
- `image\gpu\glFinish`
- `image\gpu\glFinishAsyncSGIX`
- `image\gpu\glFinishFenceAPPLE`
- `image\gpu\glFinishFenceNV`
- `image\gpu\glFinishObjectAPPLE`
- `image\gpu\glFinishTextureSUNX`
- `image\gpu\glGenFencesAPPLE`
- `image\gpu\glGenFencesNV`
- `image\gpu\glGetFenceivNV`
- `image\gpu\glGetSynciv`
- `image\gpu\glGetSyncivAPPLE`
- `image\gpu\glImportSyncEXT`
- `image\gpu\glIsFenceAPPLE`
- `image\gpu\glIsFenceNV`
- `image\gpu\glIsSync`
- `image\gpu\glIsSyncAPPLE`
- `image\gpu\glMulticastWaitSyncNV`
- `image\gpu\glPollAsyncSGIX`
- `image\gpu\glSetFenceAPPLE`
- `image\gpu\glSetFenceNV`
- `image\gpu\glSignalVkFenceNV`
- `image\gpu\glSyncTextureINTEL`
- `image\gpu\glTestFenceAPPLE`
- `image\gpu\glTestFenceNV`
- `image\gpu\glWaitSemaphoreEXT`
- `image\gpu\glWaitSemaphoreui64NVX`
- `image\gpu\glWaitSync`
- `image\gpu\glWaitSyncAPPLE`
- `image\gpu\glWaitVkSemaphoreNV`

<a id="family-synchronization-barrier"></a>
### Memory barriers

- `image\gpu\glBlendBarrierKHR`
- `image\gpu\glBlendBarrierNV`
- `image\gpu\glFramebufferFetchBarrierEXT`
- `image\gpu\glFramebufferFetchBarrierQCOM`
- `image\gpu\glMemoryBarrier`
- `image\gpu\glMemoryBarrierByRegion`
- `image\gpu\glMemoryBarrierEXT`
- `image\gpu\glMulticastBarrierNV`
- `image\gpu\glTextureBarrier`
- `image\gpu\glTextureBarrierNV`

<a id="family-synchronization-interop"></a>
### External memory and semaphores

- `image\gpu\glAcquireKeyedMutexWin32EXT`
- `image\gpu\glCreateSemaphoresNV`
- `image\gpu\glDeleteSemaphoresEXT`
- `image\gpu\glGenSemaphoresEXT`
- `image\gpu\glGetSemaphoreParameterivNV`
- `image\gpu\glGetSemaphoreParameterui64vEXT`
- `image\gpu\glImportSemaphoreFdEXT`
- `image\gpu\glImportSemaphoreWin32HandleEXT`
- `image\gpu\glImportSemaphoreWin32NameEXT`
- `image\gpu\glIsSemaphoreEXT`
- `image\gpu\glReleaseKeyedMutexWin32EXT`
- `image\gpu\glSemaphoreParameterivNV`
- `image\gpu\glSemaphoreParameterui64vEXT`
- `image\gpu\glSignalSemaphoreEXT`
- `image\gpu\glSignalSemaphoreui64NVX`
- `image\gpu\glSignalVkSemaphoreNV`

<a id="family-synchronization-submission"></a>
### Submission and command visibility

- `image\gpu\SDL_FlushRenderer` — Force the rendering context to flush any pending commands and state.
- `image\gpu\glFlush`
- `image\gpu\glFlushMappedBufferRange`
- `image\gpu\glFlushMappedBufferRangeAPPLE`
- `image\gpu\glFlushMappedBufferRangeEXT`
- `image\gpu\glFlushMappedNamedBufferRange`
- `image\gpu\glFlushMappedNamedBufferRangeEXT`
- `image\gpu\glFlushPixelDataRangeNV`
- `image\gpu\glFlushRasterSGIX`
- `image\gpu\glFlushStaticDataIBM`
- `image\gpu\glFlushVertexArrayRangeAPPLE`
- `image\gpu\glFlushVertexArrayRangeNV`

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
