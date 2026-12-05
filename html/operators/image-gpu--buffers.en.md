# Buffers and data transfer

Buffers and data transfer — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L62738) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2834) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `buffer`, `buffers`, `buf`, `transfer_buffer`, `memoryObjects`, `target` | Buffer or memory object. target selects a bound OpenGL buffer; buffer/buf identifies an object. transfer_buffer handles CPU↔GPU transfers. |
| `createinfo`, `desc` | Description of buffer size, usage and initial contents. |
| `offset`, `length`, `size` | Buffer offset and range length in bytes. offsets/sizes arrays specify one range per bound buffer. |
| `access`, `address`, `index`, `pname`, `n`, `user_data` | Access mode, address/binding index, selected property or object count. user_data is forwarded to the allocator. |

- [`image\gpu\CreateGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L27294) — Creates a buffer object to be used in graphics or compute workflows.
- [`image\gpu\CreateGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L27324) — Creates a transfer buffer to be used when uploading to or downloading from graphics resources.
- [`image\gpu\ReleaseGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L27260) — Frees the given buffer as soon as it is safe to do so.
- [`image\gpu\ReleaseGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L27407) — Frees the given transfer buffer as soon as it is safe to do so.
- [`image\gpu\glBindBufferRangeNV`](../../docs/core_catalog/bindings/image.lm2#L23262)
- [`image\gpu\glBufferAddressRangeNV`](../../docs/core_catalog/bindings/image.lm2#L19792)
- [`image\gpu\glCreateBuffers`](../../docs/core_catalog/bindings/image.lm2#L4728)
- [`image\gpu\glCreateMemoryObjectsEXT`](../../docs/core_catalog/bindings/image.lm2#L4934)
- [`image\gpu\glDeleteBuffers`](../../docs/core_catalog/bindings/image.lm2#L4733)
- [`image\gpu\glDeleteBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L4738)
- [`image\gpu\glDeleteMemoryObjectsEXT`](../../docs/core_catalog/bindings/image.lm2#L4939)
- [`image\gpu\glGenBuffers`](../../docs/core_catalog/bindings/image.lm2#L4743)
- [`image\gpu\glGenBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L4748)
- [`image\gpu\glMakeBufferNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L31589)
- [`image\gpu\glMakeBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L31635)
- [`image\gpu\glMakeNamedBufferNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L29424)
- [`image\gpu\glMakeNamedBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L29455)
- [`image\gpu\sg_alloc_buffer`](../../docs/core_catalog/bindings/image.lm2#L64362)
- [`image\gpu\sg_dealloc_buffer`](../../docs/core_catalog/bindings/image.lm2#L64724)
- [`image\gpu\sg_destroy_buffer`](../../docs/core_catalog/bindings/image.lm2#L64729)
- [`image\gpu\sg_fail_buffer`](../../docs/core_catalog/bindings/image.lm2#L64734)
- [`image\gpu\sg_init_buffer`](../../docs/core_catalog/bindings/image.lm2#L63786)
- [`image\gpu\sg_make_buffer`](../../docs/core_catalog/bindings/image.lm2#L65443)
- [`image\gpu\sg_uninit_buffer`](../../docs/core_catalog/bindings/image.lm2#L64779)
- [`image\gpu\smemtrack_alloc`](../../docs/core_catalog/bindings/image.lm2#L63990)

<a id="family-buffers-mapping"></a>
### Memory mapping and write visibility

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `buffer`, `transfer_buffer`, `target` | Buffer or memory object. target selects a bound OpenGL buffer; buffer/buf identifies an object. transfer_buffer handles CPU↔GPU transfers. |
| `offset`, `length` | Buffer offset and range length in bytes. offsets/sizes arrays specify one range per bound buffer. |
| `access` | Read/write and mapping-behavior flags. |
| `cycle` | Permission for SDL to use fresh backing storage if the current storage is still in use by the GPU. |

- [`image\gpu\MapGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L7904)
- [`image\gpu\UnmapGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L27412) — Unmaps a previously mapped transfer buffer.
- [`image\gpu\glMapBuffer`](../../docs/core_catalog/bindings/image.lm2#L31640)
- [`image\gpu\glMapBufferARB`](../../docs/core_catalog/bindings/image.lm2#L31645)
- [`image\gpu\glMapBufferOES`](../../docs/core_catalog/bindings/image.lm2#L31650)
- [`image\gpu\glMapBufferRange`](../../docs/core_catalog/bindings/image.lm2#L14935)
- [`image\gpu\glMapBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L14940)
- [`image\gpu\glMapNamedBuffer`](../../docs/core_catalog/bindings/image.lm2#L29460)
- [`image\gpu\glMapNamedBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L29465)
- [`image\gpu\glMapNamedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L14917)
- [`image\gpu\glMapNamedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L14922)
- [`image\gpu\glMapObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L29429)
- [`image\gpu\glUnmapBuffer`](../../docs/core_catalog/bindings/image.lm2#L31614)
- [`image\gpu\glUnmapBufferARB`](../../docs/core_catalog/bindings/image.lm2#L31619)
- [`image\gpu\glUnmapBufferOES`](../../docs/core_catalog/bindings/image.lm2#L31624)
- [`image\gpu\glUnmapNamedBuffer`](../../docs/core_catalog/bindings/image.lm2#L29434)
- [`image\gpu\glUnmapNamedBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L29439)
- [`image\gpu\glUnmapObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L29444)

<a id="family-buffers-transfer"></a>
### Uploading, copying and reading data

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buffer`, `target` | Buffer or memory object. target selects a bound OpenGL buffer; buffer/buf identifies an object. transfer_buffer handles CPU↔GPU transfers. |
| `offset`, `length`, `size`, `readOffset`, `writeOffset` | Buffer offset and range length in bytes. offsets/sizes arrays specify one range per bound buffer. |
| `data`, `pointer`, `value` | Input upload bytes, output readback storage or fill value. |
| `copy_pass`, `source`, `destination`, `readBuffer`, `writeBuffer`, `readTarget`, `writeTarget` | Copy pass and source/destination region descriptions, or two OpenGL buffers. |
| `desc`, `usage`, `format`, `internalformat`, `type` | Update description, expected memory usage and element format for buffer clearing. |
| `drawbuffer`, `depth`, `stencil`, `mask`, `preserve` | Clear destination, depth/stencil values and masks of cleared/preserved components. |
| `cycle`, `gpuMask`, `readGpu`, `writeGpuMask` | Permission to cycle busy SDL storage, or source GPU and destination GPU mask. |

- [`image\gpu\CopyGPUBufferToBuffer`](../../docs/core_catalog/bindings/image.lm2#L8102) — Performs a buffer-to-buffer copy.
- [`image\gpu\DownloadFromGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L27189) — Copies data from a buffer to a transfer buffer on the GPU timeline.
- [`image\gpu\UploadToGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L8002) — Uploads data from a transfer buffer to a buffer.
- [`image\gpu\glBufferData`](../../docs/core_catalog/bindings/image.lm2#L15033)
- [`image\gpu\glBufferDataARB`](../../docs/core_catalog/bindings/image.lm2#L15038)
- [`image\gpu\glBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L14137)
- [`image\gpu\glBufferSubDataARB`](../../docs/core_catalog/bindings/image.lm2#L14142)
- [`image\gpu\glClearBufferData`](../../docs/core_catalog/bindings/image.lm2#L24403)
- [`image\gpu\glClearBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L19830)
- [`image\gpu\glClearBufferfi`](../../docs/core_catalog/bindings/image.lm2#L11098)
- [`image\gpu\glClearBufferfv`](../../docs/core_catalog/bindings/image.lm2#L11258)
- [`image\gpu\glClearBufferiv`](../../docs/core_catalog/bindings/image.lm2#L11263)
- [`image\gpu\glClearBufferuiv`](../../docs/core_catalog/bindings/image.lm2#L11268)
- [`image\gpu\glClearNamedBufferData`](../../docs/core_catalog/bindings/image.lm2#L24337)
- [`image\gpu\glClearNamedBufferDataEXT`](../../docs/core_catalog/bindings/image.lm2#L24342)
- [`image\gpu\glClearNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L19809)
- [`image\gpu\glClearNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L19814)
- [`image\gpu\glCopyBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L19952)
- [`image\gpu\glCopyBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L19957)
- [`image\gpu\glCopyNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L19933)
- [`image\gpu\glGetBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L14147)
- [`image\gpu\glGetBufferSubDataARB`](../../docs/core_catalog/bindings/image.lm2#L14152)
- [`image\gpu\glGetNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L14109)
- [`image\gpu\glGetNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L14114)
- [`image\gpu\glInvalidateBufferData`](../../docs/core_catalog/bindings/image.lm2#L29399)
- [`image\gpu\glInvalidateBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L14693)
- [`image\gpu\glLGPUNamedBufferSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L19913)
- [`image\gpu\glMulticastBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L19918)
- [`image\gpu\glMulticastCopyBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L24306)
- [`image\gpu\glNamedBufferData`](../../docs/core_catalog/bindings/image.lm2#L14997)
- [`image\gpu\glNamedBufferDataEXT`](../../docs/core_catalog/bindings/image.lm2#L15002)
- [`image\gpu\glNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L14119)
- [`image\gpu\glNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L14124)
- [`image\gpu\glNamedCopyBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L19938)
- [`image\gpu\glUpdateObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L18945)
- [`image\gpu\glUploadGpuMaskNVX`](../../docs/core_catalog/bindings/image.lm2#L30387)
- [`image\gpu\sg_copy_buffer_to_buffer`](../../docs/core_catalog/bindings/image.lm2#L65428)

<a id="family-buffers-binding"></a>
### Buffer bindings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buffer`, `buffers`, `target` | Buffer or memory object. target selects a bound OpenGL buffer; buffer/buf identifies an object. transfer_buffer handles CPU↔GPU transfers. |
| `offset`, `offsets`, `size`, `sizes` | Buffer offset and range length in bytes. offsets/sizes arrays specify one range per bound buffer. |
| `compute_pass`, `render_pass`, `vaobj` | Compute/render pass or vertex array whose bindings are changed. |
| `binding`, `bindingindex`, `bindings`, `index`, `first`, `first_slot`, `count`, `num_bindings` | Binding index, first slot and consecutive binding count. bindings contains the binding descriptions. |
| `storage_buffers` | Storage-buffer array to bind. |
| `stride`, `strides`, `index_element_size` | Vertex-record stride in bytes; index_element_size selects index width for indexed drawing. |

- [`image\gpu\BindGPUComputeStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L7647) — Binds storage buffers as readonly for use on the compute pipeline.
- [`image\gpu\BindGPUFragmentStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L7699) — Binds storage buffers for use on the fragment shader.
- [`image\gpu\BindGPUIndexBuffer`](../../docs/core_catalog/bindings/image.lm2#L7988) — Binds an index buffer on a command buffer for use with subsequent draw calls.
- [`image\gpu\BindGPUVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L7686) — Binds vertex buffers on a command buffer for use with subsequent draw calls.
- [`image\gpu\BindGPUVertexStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L7704) — Binds storage buffers for use on the vertex shader.
- [`image\gpu\glBindBuffer`](../../docs/core_catalog/bindings/image.lm2#L31692)
- [`image\gpu\glBindBufferARB`](../../docs/core_catalog/bindings/image.lm2#L31697)
- [`image\gpu\glBindBufferBase`](../../docs/core_catalog/bindings/image.lm2#L31876)
- [`image\gpu\glBindBufferBaseEXT`](../../docs/core_catalog/bindings/image.lm2#L31881)
- [`image\gpu\glBindBufferBaseNV`](../../docs/core_catalog/bindings/image.lm2#L31886)
- [`image\gpu\glBindBufferOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L23120)
- [`image\gpu\glBindBufferOffsetNV`](../../docs/core_catalog/bindings/image.lm2#L23125)
- [`image\gpu\glBindBufferRange`](../../docs/core_catalog/bindings/image.lm2#L23252)
- [`image\gpu\glBindBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L23257)
- [`image\gpu\glBindBuffersBase`](../../docs/core_catalog/bindings/image.lm2#L18519)
- [`image\gpu\glBindBuffersRange`](../../docs/core_catalog/bindings/image.lm2#L18842)
- [`image\gpu\glBindVertexBuffer`](../../docs/core_catalog/bindings/image.lm2#L19752)
- [`image\gpu\glBindVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L12023)
- [`image\gpu\glVertexArrayBindVertexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L23197)

<a id="family-buffers-query"></a>
### Buffer parameters and state

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buffer`, `buffers`, `memoryObject`, `memory`, `target` | Buffer or memory object. target selects a bound OpenGL buffer; buffer/buf identifies an object. transfer_buffer handles CPU↔GPU transfers. |
| `pname`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `program`, `bufferIndex`, `first`, `count`, `maxBuffers`, `numBuffers` | Program/binding index or query range. maxBuffers bounds the output array; numBuffers receives the buffer count. |

- [`image\gpu\glExtGetBufferPointervQCOM`](../../docs/core_catalog/bindings/image.lm2#L16428)
- [`image\gpu\glExtGetBuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L7365)
- [`image\gpu\glGetActiveAtomicCounterBufferiv`](../../docs/core_catalog/bindings/image.lm2#L23456)
- [`image\gpu\glGetBufferParameteri64v`](../../docs/core_catalog/bindings/image.lm2#L21340)
- [`image\gpu\glGetBufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L21345)
- [`image\gpu\glGetBufferParameterivARB`](../../docs/core_catalog/bindings/image.lm2#L21350)
- [`image\gpu\glGetBufferParameterui64vNV`](../../docs/core_catalog/bindings/image.lm2#L21355)
- [`image\gpu\glGetBufferPointerv`](../../docs/core_catalog/bindings/image.lm2#L21360)
- [`image\gpu\glGetBufferPointervARB`](../../docs/core_catalog/bindings/image.lm2#L21365)
- [`image\gpu\glGetBufferPointervOES`](../../docs/core_catalog/bindings/image.lm2#L21370)
- [`image\gpu\glGetMemoryObjectDetachedResourcesuivNV`](../../docs/core_catalog/bindings/image.lm2#L18296)
- [`image\gpu\glGetMemoryObjectParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L20632)
- [`image\gpu\glGetNamedBufferParameteri64v`](../../docs/core_catalog/bindings/image.lm2#L20023)
- [`image\gpu\glGetNamedBufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L20028)
- [`image\gpu\glGetNamedBufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L20033)
- [`image\gpu\glGetNamedBufferParameterui64vNV`](../../docs/core_catalog/bindings/image.lm2#L20038)
- [`image\gpu\glGetNamedBufferPointerv`](../../docs/core_catalog/bindings/image.lm2#L20043)
- [`image\gpu\glGetNamedBufferPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L20048)
- [`image\gpu\glGetObjectBufferfvATI`](../../docs/core_catalog/bindings/image.lm2#L20053)
- [`image\gpu\glGetObjectBufferivATI`](../../docs/core_catalog/bindings/image.lm2#L20058)
- [`image\gpu\glIsBuffer`](../../docs/core_catalog/bindings/image.lm2#L29404)
- [`image\gpu\glIsBufferARB`](../../docs/core_catalog/bindings/image.lm2#L29409)
- [`image\gpu\glIsBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L31584)
- [`image\gpu\glIsMemoryObjectEXT`](../../docs/core_catalog/bindings/image.lm2#L30408)
- [`image\gpu\glIsNamedBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L29414)
- [`image\gpu\glIsObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L29419)

<a id="family-buffers-storage"></a>
### Buffer storage, placement and parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buffer`, `memoryObject`, `memory`, `target` | Buffer or memory object. target selects a bound OpenGL buffer; buffer/buf identifies an object. transfer_buffer handles CPU↔GPU transfers. |
| `offset`, `size`, `memOffset` | Buffer offset and range length in bytes. offsets/sizes arrays specify one range per bound buffer. |
| `data`, `pointer`, `clientBuffer` | Initial data, output mapped address or external client memory. |
| `flags`, `usage`, `commit` | Storage flags, expected usage and commitment/decommitment of sparse-buffer pages. |
| `pname`, `param`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |

- [`image\gpu\glBufferAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L19650)
- [`image\gpu\glBufferPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L14903)
- [`image\gpu\glBufferPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L14442)
- [`image\gpu\glBufferParameteriAPPLE`](../../docs/core_catalog/bindings/image.lm2#L17447)
- [`image\gpu\glBufferStorage`](../../docs/core_catalog/bindings/image.lm2#L15015)
- [`image\gpu\glBufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L15020)
- [`image\gpu\glBufferStorageExternalEXT`](../../docs/core_catalog/bindings/image.lm2#L14095)
- [`image\gpu\glBufferStorageMemEXT`](../../docs/core_catalog/bindings/image.lm2#L15104)
- [`image\gpu\glFreeObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L29394)
- [`image\gpu\glMemoryObjectParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L20637)
- [`image\gpu\glNamedBufferAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L19536)
- [`image\gpu\glNamedBufferPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L14885)
- [`image\gpu\glNamedBufferPageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L14890)
- [`image\gpu\glNamedBufferPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L14427)
- [`image\gpu\glNamedBufferStorage`](../../docs/core_catalog/bindings/image.lm2#L14979)
- [`image\gpu\glNamedBufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L14984)
- [`image\gpu\glNamedBufferStorageExternalEXT`](../../docs/core_catalog/bindings/image.lm2#L14081)
- [`image\gpu\glNamedBufferStorageMemEXT`](../../docs/core_catalog/bindings/image.lm2#L15091)
- [`image\gpu\glNewObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L5503)
- [`image\gpu\glResetMemoryObjectParameterNV`](../../docs/core_catalog/bindings/image.lm2#L30419)
- [`image\gpu\glResizeBuffersMESA`](../../docs/core_catalog/bindings/image.lm2#L24837)

<a id="family-buffers-external"></a>
### Importing external memory

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `memory` | GPU memory object receiving external storage. |
| `size` | Imported memory size in bytes. |
| `fd`, `handle`, `name`, `handleType` | External-memory descriptor, handle or name and its handle type. |

- [`image\gpu\glImportMemoryFdEXT`](../../docs/core_catalog/bindings/image.lm2#L15077)
- [`image\gpu\glImportMemoryWin32HandleEXT`](../../docs/core_catalog/bindings/image.lm2#L15118)
- [`image\gpu\glImportMemoryWin32NameEXT`](../../docs/core_catalog/bindings/image.lm2#L15131)

<a id="family-buffers-layout"></a>
### Vertex-array buffers

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `vaobj`, `bindingindex`, `first`, `count` | Vertex array, first binding and number of bindings to change. |
| `buffer`, `buffers` | Vertex buffer or buffer array. |
| `offset`, `offsets`, `stride`, `strides` | Starting offsets and record strides in bytes, one per buffer. |

- [`image\gpu\glVertexArrayElementBuffer`](../../docs/core_catalog/bindings/image.lm2#L32466)
- [`image\gpu\glVertexArrayVertexBuffer`](../../docs/core_catalog/bindings/image.lm2#L23202)
- [`image\gpu\glVertexArrayVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L18857)

<a id="family-buffers-samples"></a>
### Sample-buffer settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `mask` | Allowed multisample mask applied to each fragment’s sample mask. glTagSampleBufferSGIX tags the current sample buffer without arguments. |

- [`image\gpu\glTagSampleBufferSGIX`](../../docs/core_catalog/bindings/image.lm2#L24867)
- [`image\gpu\glTbufferMask3DFX`](../../docs/core_catalog/bindings/image.lm2#L30382)

<a id="family-buffers-paths"></a>
### Glyph data in memory

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `fontData`, `fontSize` | Font bytes and length. |
| `fontTarget`, `faceIndex` | Font-source kind and face index within the file. |
| `firstGlyphIndex`, `numGlyphs`, `firstPathName` | First glyph, glyph count and first generated path ID. |
| `pathParameterTemplate`, `emScale` | Template path providing parameters and em-unit scale. |

- [`image\gpu\glPathMemoryGlyphIndexArrayNV`](../../docs/core_catalog/bindings/image.lm2#L19976)

<a id="family-buffers-transient"></a>
### Transient-buffer writes

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buf`, `desc` | Buffer and description of the data/range to record. |

- [`image\gpu\sg_seal_buffer`](../../docs/core_catalog/bindings/image.lm2#L64774)
- [`image\gpu\sg_write_buffer_transient`](../../docs/core_catalog/bindings/image.lm2#L65508)
- [`image\gpu\sg_write_buffer_unsealed`](../../docs/core_catalog/bindings/image.lm2#L65513)

<a id="family-buffers-tracking"></a>
### Memory-allocation tracking

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ptr`, `user_data` | Address to release and configured allocator user data. |

- [`image\gpu\smemtrack_free`](../../docs/core_catalog/bindings/image.lm2#L65636)
- [`image\gpu\smemtrack_info`](../../docs/core_catalog/bindings/image.lm2#L64662)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
