# Buffers and data transfer

Buffers and data transfer — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-buffers"></a>
## Buffers and data transfer

Buffers store vertices, indices and other GPU data. Allocating storage, filling it and binding it to commands are separate steps. SDL transfer buffers stage transfers between application memory and the GPU.

Triangle data: three coordinate pairs and three indices. The vertex buffer contains six floats; the index buffer contains three u16 values.

```lmx
Triangle:
    [3][2]float: position [[-1.0 -1.0] [1.0 -1.0] [0.0 1.0]]
    [3]u16: index [0 1 2]
```

<a id="family-buffers-lifetime"></a>
### Storage lifetime

- `image\gpu\SDL_CreateGPUBuffer` — Creates a buffer object to be used in graphics or compute workflows.
- `image\gpu\SDL_CreateGPUTransferBuffer` — Creates a transfer buffer to be used when uploading to or downloading from graphics resources.
- `image\gpu\SDL_ReleaseGPUBuffer` — Frees the given buffer as soon as it is safe to do so.
- `image\gpu\SDL_ReleaseGPUTransferBuffer` — Frees the given transfer buffer as soon as it is safe to do so.
- `image\gpu\glBindBufferRangeNV`
- `image\gpu\glBufferAddressRangeNV`
- `image\gpu\glCreateBuffers`
- `image\gpu\glCreateMemoryObjectsEXT`
- `image\gpu\glDeleteBuffers`
- `image\gpu\glDeleteBuffersARB`
- `image\gpu\glDeleteMemoryObjectsEXT`
- `image\gpu\glGenBuffers`
- `image\gpu\glGenBuffersARB`
- `image\gpu\glMakeBufferNonResidentNV`
- `image\gpu\glMakeBufferResidentNV`
- `image\gpu\glMakeNamedBufferNonResidentNV`
- `image\gpu\glMakeNamedBufferResidentNV`
- `image\gpu\sg_alloc_buffer`
- `image\gpu\sg_dealloc_buffer`
- `image\gpu\sg_destroy_buffer`
- `image\gpu\sg_fail_buffer`
- `image\gpu\sg_init_buffer`
- `image\gpu\sg_make_buffer`
- `image\gpu\sg_uninit_buffer`
- `image\gpu\smemtrack_alloc`

<a id="family-buffers-mapping"></a>
### Memory mapping and write visibility

- `image\gpu\SDL_MapGPUTransferBuffer`
- `image\gpu\SDL_UnmapGPUTransferBuffer` — Unmaps a previously mapped transfer buffer.
- `image\gpu\glMapBuffer`
- `image\gpu\glMapBufferARB`
- `image\gpu\glMapBufferOES`
- `image\gpu\glMapBufferRange`
- `image\gpu\glMapBufferRangeEXT`
- `image\gpu\glMapNamedBuffer`
- `image\gpu\glMapNamedBufferEXT`
- `image\gpu\glMapNamedBufferRange`
- `image\gpu\glMapNamedBufferRangeEXT`
- `image\gpu\glMapObjectBufferATI`
- `image\gpu\glUnmapBuffer`
- `image\gpu\glUnmapBufferARB`
- `image\gpu\glUnmapBufferOES`
- `image\gpu\glUnmapNamedBuffer`
- `image\gpu\glUnmapNamedBufferEXT`
- `image\gpu\glUnmapObjectBufferATI`

<a id="family-buffers-transfer"></a>
### Uploading, copying and reading data

- `image\gpu\SDL_CopyGPUBufferToBuffer` — Performs a buffer-to-buffer copy.
- `image\gpu\SDL_DownloadFromGPUBuffer` — Copies data from a buffer to a transfer buffer on the GPU timeline.
- `image\gpu\SDL_UploadToGPUBuffer` — Uploads data from a transfer buffer to a buffer.
- `image\gpu\glBufferData`
- `image\gpu\glBufferDataARB`
- `image\gpu\glBufferSubData`
- `image\gpu\glBufferSubDataARB`
- `image\gpu\glClearBufferData`
- `image\gpu\glClearBufferSubData`
- `image\gpu\glClearBufferfi`
- `image\gpu\glClearBufferfv`
- `image\gpu\glClearBufferiv`
- `image\gpu\glClearBufferuiv`
- `image\gpu\glClearNamedBufferData`
- `image\gpu\glClearNamedBufferDataEXT`
- `image\gpu\glClearNamedBufferSubData`
- `image\gpu\glClearNamedBufferSubDataEXT`
- `image\gpu\glCopyBufferSubData`
- `image\gpu\glCopyBufferSubDataNV`
- `image\gpu\glCopyNamedBufferSubData`
- `image\gpu\glGetBufferSubData`
- `image\gpu\glGetBufferSubDataARB`
- `image\gpu\glGetNamedBufferSubData`
- `image\gpu\glGetNamedBufferSubDataEXT`
- `image\gpu\glInvalidateBufferData`
- `image\gpu\glInvalidateBufferSubData`
- `image\gpu\glLGPUNamedBufferSubDataNVX`
- `image\gpu\glMulticastBufferSubDataNV`
- `image\gpu\glMulticastCopyBufferSubDataNV`
- `image\gpu\glNamedBufferData`
- `image\gpu\glNamedBufferDataEXT`
- `image\gpu\glNamedBufferSubData`
- `image\gpu\glNamedBufferSubDataEXT`
- `image\gpu\glNamedCopyBufferSubDataEXT`
- `image\gpu\glUpdateObjectBufferATI`
- `image\gpu\glUploadGpuMaskNVX`
- `image\gpu\sg_copy_buffer_to_buffer`

<a id="family-buffers-binding"></a>
### Buffer bindings

- `image\gpu\SDL_BindGPUComputeStorageBuffers` — Binds storage buffers as readonly for use on the compute pipeline.
- `image\gpu\SDL_BindGPUFragmentStorageBuffers` — Binds storage buffers for use on the fragment shader.
- `image\gpu\SDL_BindGPUIndexBuffer` — Binds an index buffer on a command buffer for use with subsequent draw calls.
- `image\gpu\SDL_BindGPUVertexBuffers` — Binds vertex buffers on a command buffer for use with subsequent draw calls.
- `image\gpu\SDL_BindGPUVertexStorageBuffers` — Binds storage buffers for use on the vertex shader.
- `image\gpu\glBindBuffer`
- `image\gpu\glBindBufferARB`
- `image\gpu\glBindBufferBase`
- `image\gpu\glBindBufferBaseEXT`
- `image\gpu\glBindBufferBaseNV`
- `image\gpu\glBindBufferOffsetEXT`
- `image\gpu\glBindBufferOffsetNV`
- `image\gpu\glBindBufferRange`
- `image\gpu\glBindBufferRangeEXT`
- `image\gpu\glBindBuffersBase`
- `image\gpu\glBindBuffersRange`
- `image\gpu\glBindVertexBuffer`
- `image\gpu\glBindVertexBuffers`
- `image\gpu\glVertexArrayBindVertexBufferEXT`

<a id="family-buffers-query"></a>
### Buffer parameters and state

- `image\gpu\glExtGetBufferPointervQCOM`
- `image\gpu\glExtGetBuffersQCOM`
- `image\gpu\glGetActiveAtomicCounterBufferiv`
- `image\gpu\glGetBufferParameteri64v`
- `image\gpu\glGetBufferParameteriv`
- `image\gpu\glGetBufferParameterivARB`
- `image\gpu\glGetBufferParameterui64vNV`
- `image\gpu\glGetBufferPointerv`
- `image\gpu\glGetBufferPointervARB`
- `image\gpu\glGetBufferPointervOES`
- `image\gpu\glGetMemoryObjectDetachedResourcesuivNV`
- `image\gpu\glGetMemoryObjectParameterivEXT`
- `image\gpu\glGetNamedBufferParameteri64v`
- `image\gpu\glGetNamedBufferParameteriv`
- `image\gpu\glGetNamedBufferParameterivEXT`
- `image\gpu\glGetNamedBufferParameterui64vNV`
- `image\gpu\glGetNamedBufferPointerv`
- `image\gpu\glGetNamedBufferPointervEXT`
- `image\gpu\glGetObjectBufferfvATI`
- `image\gpu\glGetObjectBufferivATI`
- `image\gpu\glIsBuffer`
- `image\gpu\glIsBufferARB`
- `image\gpu\glIsBufferResidentNV`
- `image\gpu\glIsMemoryObjectEXT`
- `image\gpu\glIsNamedBufferResidentNV`
- `image\gpu\glIsObjectBufferATI`

<a id="family-buffers-storage"></a>
### Buffer storage, placement and parameters

- `image\gpu\glBufferAttachMemoryNV`
- `image\gpu\glBufferPageCommitmentARB`
- `image\gpu\glBufferPageCommitmentMemNV`
- `image\gpu\glBufferParameteriAPPLE`
- `image\gpu\glBufferStorage`
- `image\gpu\glBufferStorageEXT`
- `image\gpu\glBufferStorageExternalEXT`
- `image\gpu\glBufferStorageMemEXT`
- `image\gpu\glFreeObjectBufferATI`
- `image\gpu\glMemoryObjectParameterivEXT`
- `image\gpu\glNamedBufferAttachMemoryNV`
- `image\gpu\glNamedBufferPageCommitmentARB`
- `image\gpu\glNamedBufferPageCommitmentEXT`
- `image\gpu\glNamedBufferPageCommitmentMemNV`
- `image\gpu\glNamedBufferStorage`
- `image\gpu\glNamedBufferStorageEXT`
- `image\gpu\glNamedBufferStorageExternalEXT`
- `image\gpu\glNamedBufferStorageMemEXT`
- `image\gpu\glNewObjectBufferATI`
- `image\gpu\glResetMemoryObjectParameterNV`
- `image\gpu\glResizeBuffersMESA`

<a id="family-buffers-external"></a>
### Importing external memory

- `image\gpu\glImportMemoryFdEXT`
- `image\gpu\glImportMemoryWin32HandleEXT`
- `image\gpu\glImportMemoryWin32NameEXT`

<a id="family-buffers-layout"></a>
### Vertex-array buffers

- `image\gpu\glVertexArrayElementBuffer`
- `image\gpu\glVertexArrayVertexBuffer`
- `image\gpu\glVertexArrayVertexBuffers`

<a id="family-buffers-samples"></a>
### Sample-buffer settings

- `image\gpu\glTagSampleBufferSGIX`
- `image\gpu\glTbufferMask3DFX`

<a id="family-buffers-paths"></a>
### Glyph data in memory

- `image\gpu\glPathMemoryGlyphIndexArrayNV`

<a id="family-buffers-transient"></a>
### Transient-buffer writes

- `image\gpu\sg_seal_buffer`
- `image\gpu\sg_write_buffer_transient`
- `image\gpu\sg_write_buffer_unsealed`

<a id="family-buffers-tracking"></a>
### Memory-allocation tracking

- `image\gpu\smemtrack_free`
- `image\gpu\smemtrack_info`

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
