# Buffers and data transfer

Buffers and data transfer — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70158) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L3117) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\CreateGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L77941) — Creates a buffer object to be used in graphics or compute workflows.
- [`image\gpu\CreateGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L77951) — Creates a transfer buffer to be used when uploading to or downloading from graphics resources.
- [`image\gpu\ReleaseGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L78039) — Frees the given buffer as soon as it is safe to do so.
- [`image\gpu\ReleaseGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L78046) — Frees the given transfer buffer as soon as it is safe to do so.
- [`image\gpu\glBindBufferRangeNV`](../../docs/core_catalog/bindings/image.lm2#L78339)
- [`image\gpu\glBufferAddressRangeNV`](../../docs/core_catalog/bindings/image.lm2#L78433)
- [`image\gpu\glCreateBuffers`](../../docs/core_catalog/bindings/image.lm2#L78682)
- [`image\gpu\glCreateMemoryObjectsEXT`](../../docs/core_catalog/bindings/image.lm2#L78685)
- [`image\gpu\glDeleteBuffers`](../../docs/core_catalog/bindings/image.lm2#L78725)
- [`image\gpu\glDeleteBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L78726)
- [`image\gpu\glDeleteMemoryObjectsEXT`](../../docs/core_catalog/bindings/image.lm2#L78734)
- [`image\gpu\glGenBuffers`](../../docs/core_catalog/bindings/image.lm2#L79052)
- [`image\gpu\glGenBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L79053)
- [`image\gpu\glMakeBufferNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79738)
- [`image\gpu\glMakeBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79739)
- [`image\gpu\glMakeNamedBufferNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79744)
- [`image\gpu\glMakeNamedBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79745)
- [`image\gpu\sg_alloc_buffer`](../../docs/core_catalog/bindings/image.lm2#L81639)
- [`image\gpu\sg_dealloc_buffer`](../../docs/core_catalog/bindings/image.lm2#L81668)
- [`image\gpu\sg_destroy_buffer`](../../docs/core_catalog/bindings/image.lm2#L81674)
- [`image\gpu\sg_fail_buffer`](../../docs/core_catalog/bindings/image.lm2#L81688)
- [`image\gpu\sg_init_buffer`](../../docs/core_catalog/bindings/image.lm2#L81699)
- [`image\gpu\sg_make_buffer`](../../docs/core_catalog/bindings/image.lm2#L81707)
- [`image\gpu\sg_uninit_buffer`](../../docs/core_catalog/bindings/image.lm2#L81780)
- [`image\gpu\smemtrack_alloc`](../../docs/core_catalog/bindings/image.lm2#L81893)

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

- [`image\gpu\MapGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L78029)
- [`image\gpu\UnmapGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L78105) — Unmaps a previously mapped transfer buffer.
- [`image\gpu\glMapBuffer`](../../docs/core_catalog/bindings/image.lm2#L79756)
- [`image\gpu\glMapBufferARB`](../../docs/core_catalog/bindings/image.lm2#L79757)
- [`image\gpu\glMapBufferOES`](../../docs/core_catalog/bindings/image.lm2#L79758)
- [`image\gpu\glMapBufferRange`](../../docs/core_catalog/bindings/image.lm2#L79759)
- [`image\gpu\glMapBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L79760)
- [`image\gpu\glMapNamedBuffer`](../../docs/core_catalog/bindings/image.lm2#L79768)
- [`image\gpu\glMapNamedBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L79769)
- [`image\gpu\glMapNamedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L79770)
- [`image\gpu\glMapNamedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L79771)
- [`image\gpu\glMapObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L79772)
- [`image\gpu\glUnmapBuffer`](../../docs/core_catalog/bindings/image.lm2#L81006)
- [`image\gpu\glUnmapBufferARB`](../../docs/core_catalog/bindings/image.lm2#L81007)
- [`image\gpu\glUnmapBufferOES`](../../docs/core_catalog/bindings/image.lm2#L81008)
- [`image\gpu\glUnmapNamedBuffer`](../../docs/core_catalog/bindings/image.lm2#L81009)
- [`image\gpu\glUnmapNamedBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L81010)
- [`image\gpu\glUnmapObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L81011)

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

- [`image\gpu\CopyGPUBufferToBuffer`](../../docs/core_catalog/bindings/image.lm2#L77939) — Performs a buffer-to-buffer copy.
- [`image\gpu\DownloadFromGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L77965) — Copies data from a buffer to a transfer buffer on the GPU timeline.
- [`image\gpu\UploadToGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L78109) — Uploads data from a transfer buffer to a buffer.
- [`image\gpu\glBufferData`](../../docs/core_catalog/bindings/image.lm2#L78435)
- [`image\gpu\glBufferDataARB`](../../docs/core_catalog/bindings/image.lm2#L78436)
- [`image\gpu\glBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L78444)
- [`image\gpu\glBufferSubDataARB`](../../docs/core_catalog/bindings/image.lm2#L78445)
- [`image\gpu\glClearBufferData`](../../docs/core_catalog/bindings/image.lm2#L78458)
- [`image\gpu\glClearBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L78459)
- [`image\gpu\glClearBufferfi`](../../docs/core_catalog/bindings/image.lm2#L78460)
- [`image\gpu\glClearBufferfv`](../../docs/core_catalog/bindings/image.lm2#L78461)
- [`image\gpu\glClearBufferiv`](../../docs/core_catalog/bindings/image.lm2#L78462)
- [`image\gpu\glClearBufferuiv`](../../docs/core_catalog/bindings/image.lm2#L78463)
- [`image\gpu\glClearNamedBufferData`](../../docs/core_catalog/bindings/image.lm2#L78474)
- [`image\gpu\glClearNamedBufferDataEXT`](../../docs/core_catalog/bindings/image.lm2#L78475)
- [`image\gpu\glClearNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L78476)
- [`image\gpu\glClearNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L78477)
- [`image\gpu\glCopyBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L78632)
- [`image\gpu\glCopyBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L78633)
- [`image\gpu\glCopyNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L78651)
- [`image\gpu\glGetBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L79119)
- [`image\gpu\glGetBufferSubDataARB`](../../docs/core_catalog/bindings/image.lm2#L79120)
- [`image\gpu\glGetNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L79275)
- [`image\gpu\glGetNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L79276)
- [`image\gpu\glInvalidateBufferData`](../../docs/core_catalog/bindings/image.lm2#L79634)
- [`image\gpu\glInvalidateBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L79635)
- [`image\gpu\glLGPUNamedBufferSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L79698)
- [`image\gpu\glMulticastBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L79984)
- [`image\gpu\glMulticastCopyBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L79985)
- [`image\gpu\glNamedBufferData`](../../docs/core_catalog/bindings/image.lm2#L79997)
- [`image\gpu\glNamedBufferDataEXT`](../../docs/core_catalog/bindings/image.lm2#L79998)
- [`image\gpu\glNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L80006)
- [`image\gpu\glNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L80007)
- [`image\gpu\glNamedCopyBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L80008)
- [`image\gpu\glUpdateObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L81013)
- [`image\gpu\glUploadGpuMaskNVX`](../../docs/core_catalog/bindings/image.lm2#L81014)
- [`image\gpu\sg_copy_buffer_to_buffer`](../../docs/core_catalog/bindings/image.lm2#L81657)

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

- [`image\gpu\BindGPUComputeStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L77922) — Binds storage buffers as readonly for use on the compute pipeline.
- [`image\gpu\BindGPUFragmentStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L77925) — Binds storage buffers for use on the fragment shader.
- [`image\gpu\BindGPUIndexBuffer`](../../docs/core_catalog/bindings/image.lm2#L77928) — Binds an index buffer on a command buffer for use with subsequent draw calls.
- [`image\gpu\BindGPUVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L77929) — Binds vertex buffers on a command buffer for use with subsequent draw calls.
- [`image\gpu\BindGPUVertexStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L77931) — Binds storage buffers for use on the vertex shader.
- [`image\gpu\glBindBuffer`](../../docs/core_catalog/bindings/image.lm2#L78330)
- [`image\gpu\glBindBufferARB`](../../docs/core_catalog/bindings/image.lm2#L78331)
- [`image\gpu\glBindBufferBase`](../../docs/core_catalog/bindings/image.lm2#L78332)
- [`image\gpu\glBindBufferBaseEXT`](../../docs/core_catalog/bindings/image.lm2#L78333)
- [`image\gpu\glBindBufferBaseNV`](../../docs/core_catalog/bindings/image.lm2#L78334)
- [`image\gpu\glBindBufferOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L78335)
- [`image\gpu\glBindBufferOffsetNV`](../../docs/core_catalog/bindings/image.lm2#L78336)
- [`image\gpu\glBindBufferRange`](../../docs/core_catalog/bindings/image.lm2#L78337)
- [`image\gpu\glBindBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L78338)
- [`image\gpu\glBindBuffersBase`](../../docs/core_catalog/bindings/image.lm2#L78340)
- [`image\gpu\glBindBuffersRange`](../../docs/core_catalog/bindings/image.lm2#L78341)
- [`image\gpu\glBindVertexBuffer`](../../docs/core_catalog/bindings/image.lm2#L78376)
- [`image\gpu\glBindVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L78377)
- [`image\gpu\glVertexArrayBindVertexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L81091)

<a id="family-buffers-query"></a>
### Buffer parameters and state

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buffer`, `buffers`, `memoryObject`, `memory`, `target` | Buffer or memory object. target selects a bound OpenGL buffer; buffer/buf identifies an object. transfer_buffer handles CPU↔GPU transfers. |
| `pname`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `program`, `bufferIndex`, `first`, `count`, `maxBuffers`, `numBuffers` | Program/binding index or query range. maxBuffers bounds the output array; numBuffers receives the buffer count. |

- [`image\gpu\glExtGetBufferPointervQCOM`](../../docs/core_catalog/bindings/image.lm2#L78935)
- [`image\gpu\glExtGetBuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L78936)
- [`image\gpu\glGetActiveAtomicCounterBufferiv`](../../docs/core_catalog/bindings/image.lm2#L79090)
- [`image\gpu\glGetBufferParameteri64v`](../../docs/core_catalog/bindings/image.lm2#L79112)
- [`image\gpu\glGetBufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79113)
- [`image\gpu\glGetBufferParameterivARB`](../../docs/core_catalog/bindings/image.lm2#L79114)
- [`image\gpu\glGetBufferParameterui64vNV`](../../docs/core_catalog/bindings/image.lm2#L79115)
- [`image\gpu\glGetBufferPointerv`](../../docs/core_catalog/bindings/image.lm2#L79116)
- [`image\gpu\glGetBufferPointervARB`](../../docs/core_catalog/bindings/image.lm2#L79117)
- [`image\gpu\glGetBufferPointervOES`](../../docs/core_catalog/bindings/image.lm2#L79118)
- [`image\gpu\glGetMemoryObjectDetachedResourcesuivNV`](../../docs/core_catalog/bindings/image.lm2#L79247)
- [`image\gpu\glGetMemoryObjectParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79248)
- [`image\gpu\glGetNamedBufferParameteri64v`](../../docs/core_catalog/bindings/image.lm2#L79269)
- [`image\gpu\glGetNamedBufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79270)
- [`image\gpu\glGetNamedBufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79271)
- [`image\gpu\glGetNamedBufferParameterui64vNV`](../../docs/core_catalog/bindings/image.lm2#L79272)
- [`image\gpu\glGetNamedBufferPointerv`](../../docs/core_catalog/bindings/image.lm2#L79273)
- [`image\gpu\glGetNamedBufferPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L79274)
- [`image\gpu\glGetObjectBufferfvATI`](../../docs/core_catalog/bindings/image.lm2#L79293)
- [`image\gpu\glGetObjectBufferivATI`](../../docs/core_catalog/bindings/image.lm2#L79294)
- [`image\gpu\glIsBuffer`](../../docs/core_catalog/bindings/image.lm2#L79643)
- [`image\gpu\glIsBufferARB`](../../docs/core_catalog/bindings/image.lm2#L79644)
- [`image\gpu\glIsBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79645)
- [`image\gpu\glIsMemoryObjectEXT`](../../docs/core_catalog/bindings/image.lm2#L79660)
- [`image\gpu\glIsNamedBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L79662)
- [`image\gpu\glIsObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L79664)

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

- [`image\gpu\glBufferAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L78434)
- [`image\gpu\glBufferPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L78437)
- [`image\gpu\glBufferPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L78438)
- [`image\gpu\glBufferParameteriAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78439)
- [`image\gpu\glBufferStorage`](../../docs/core_catalog/bindings/image.lm2#L78440)
- [`image\gpu\glBufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L78441)
- [`image\gpu\glBufferStorageExternalEXT`](../../docs/core_catalog/bindings/image.lm2#L78442)
- [`image\gpu\glBufferStorageMemEXT`](../../docs/core_catalog/bindings/image.lm2#L78443)
- [`image\gpu\glFreeObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L79046)
- [`image\gpu\glMemoryObjectParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79821)
- [`image\gpu\glNamedBufferAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L79996)
- [`image\gpu\glNamedBufferPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L79999)
- [`image\gpu\glNamedBufferPageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L80000)
- [`image\gpu\glNamedBufferPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L80001)
- [`image\gpu\glNamedBufferStorage`](../../docs/core_catalog/bindings/image.lm2#L80002)
- [`image\gpu\glNamedBufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L80003)
- [`image\gpu\glNamedBufferStorageExternalEXT`](../../docs/core_catalog/bindings/image.lm2#L80004)
- [`image\gpu\glNamedBufferStorageMemEXT`](../../docs/core_catalog/bindings/image.lm2#L80005)
- [`image\gpu\glNewObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L80047)
- [`image\gpu\glResetMemoryObjectParameterNV`](../../docs/core_catalog/bindings/image.lm2#L80479)
- [`image\gpu\glResizeBuffersMESA`](../../docs/core_catalog/bindings/image.lm2#L80482)

<a id="family-buffers-external"></a>
### Importing external memory

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `memory` | GPU memory object receiving external storage. |
| `size` | Imported memory size in bytes. |
| `fd`, `handle`, `name`, `handleType` | External-memory descriptor, handle or name and its handle type. |

- [`image\gpu\glImportMemoryFdEXT`](../../docs/core_catalog/bindings/image.lm2#L79602)
- [`image\gpu\glImportMemoryWin32HandleEXT`](../../docs/core_catalog/bindings/image.lm2#L79603)
- [`image\gpu\glImportMemoryWin32NameEXT`](../../docs/core_catalog/bindings/image.lm2#L79604)

<a id="family-buffers-layout"></a>
### Vertex-array buffers

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `vaobj`, `bindingindex`, `first`, `count` | Vertex array, first binding and number of bindings to change. |
| `buffer`, `buffers` | Vertex buffer or buffer array. |
| `offset`, `offsets`, `stride`, `strides` | Starting offsets and record strides in bytes, one per buffer. |

- [`image\gpu\glVertexArrayElementBuffer`](../../docs/core_catalog/bindings/image.lm2#L81095)
- [`image\gpu\glVertexArrayVertexBuffer`](../../docs/core_catalog/bindings/image.lm2#L81114)
- [`image\gpu\glVertexArrayVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L81115)

<a id="family-buffers-samples"></a>
### Sample-buffer settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `mask` | Allowed multisample mask applied to each fragment’s sample mask. glTagSampleBufferSGIX tags the current sample buffer without arguments. |

- [`image\gpu\glTagSampleBufferSGIX`](../../docs/core_catalog/bindings/image.lm2#L80628)
- [`image\gpu\glTbufferMask3DFX`](../../docs/core_catalog/bindings/image.lm2#L80640)

<a id="family-buffers-paths"></a>
### Glyph data in memory

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `fontData`, `fontSize` | Font bytes and length. |
| `fontTarget`, `faceIndex` | Font-source kind and face index within the file. |
| `firstGlyphIndex`, `numGlyphs`, `firstPathName` | First glyph, glyph count and first generated path ID. |
| `pathParameterTemplate`, `emScale` | Template path providing parameters and em-unit scale. |

- [`image\gpu\glPathMemoryGlyphIndexArrayNV`](../../docs/core_catalog/bindings/image.lm2#L80109)

<a id="family-buffers-transient"></a>
### Transient-buffer writes

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buf`, `desc` | Buffer and description of the data/range to record. |

- [`image\gpu\sg_seal_buffer`](../../docs/core_catalog/bindings/image.lm2#L81775)
- [`image\gpu\sg_write_buffer_transient`](../../docs/core_catalog/bindings/image.lm2#L81797)
- [`image\gpu\sg_write_buffer_unsealed`](../../docs/core_catalog/bindings/image.lm2#L81798)

<a id="family-buffers-tracking"></a>
### Memory-allocation tracking

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ptr`, `user_data` | Address to release and configured allocator user data. |

- [`image\gpu\smemtrack_free`](../../docs/core_catalog/bindings/image.lm2#L81894)
- [`image\gpu\smemtrack_info`](../../docs/core_catalog/bindings/image.lm2#L81895)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
