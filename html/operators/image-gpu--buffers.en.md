# Buffers and data transfer

Buffers and data transfer — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `buffer`, `buffers`, `buf`, `transfer_buffer`, `memoryObjects`, `target` | Buffer or memory object. target selects a bound OpenGL buffer; buffer/buf identifies an object. transfer_buffer handles CPU↔GPU transfers. |
| `createinfo`, `desc` | Description of buffer size, usage and initial contents. |
| `offset`, `length`, `size` | Buffer offset and range length in bytes. offsets/sizes arrays specify one range per bound buffer. |
| `access`, `address`, `index`, `pname`, `n`, `user_data` | Access mode, address/binding index, selected property or object count. user_data is forwarded to the allocator. |

- [`image\gpu\SDL_CreateGPUBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44624) — Creates a buffer object to be used in graphics or compute workflows.
- [`image\gpu\SDL_CreateGPUTransferBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44754) — Creates a transfer buffer to be used when uploading to or downloading from graphics resources.
- [`image\gpu\SDL_ReleaseGPUBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52946) — Frees the given buffer as soon as it is safe to do so.
- [`image\gpu\SDL_ReleaseGPUTransferBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53037) — Frees the given transfer buffer as soon as it is safe to do so.
- [`image\gpu\glBindBufferRangeNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61833)
- [`image\gpu\glBufferAddressRangeNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63170)
- [`image\gpu\glCreateBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67091)
- [`image\gpu\glCreateMemoryObjectsEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67130)
- [`image\gpu\glDeleteBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67698)
- [`image\gpu\glDeleteBuffersARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67711)
- [`image\gpu\glDeleteMemoryObjectsEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67814)
- [`image\gpu\glGenBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72171)
- [`image\gpu\glGenBuffersARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72184)
- [`image\gpu\glMakeBufferNonResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81834)
- [`image\gpu\glMakeBufferResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81846)
- [`image\gpu\glMakeNamedBufferNonResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81909)
- [`image\gpu\glMakeNamedBufferResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81921)
- [`image\gpu\sg_alloc_buffer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5843)
- [`image\gpu\sg_dealloc_buffer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6204)
- [`image\gpu\sg_destroy_buffer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6276)
- [`image\gpu\sg_fail_buffer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6451)
- [`image\gpu\sg_init_buffer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6583)
- [`image\gpu\sg_make_buffer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6684)
- [`image\gpu\sg_uninit_buffer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7557)
- [`image\gpu\smemtrack_alloc`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L9066)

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

- [`image\gpu\SDL_MapGPUTransferBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51885)
- [`image\gpu\SDL_UnmapGPUTransferBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56504) — Unmaps a previously mapped transfer buffer.
- [`image\gpu\glMapBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82096)
- [`image\gpu\glMapBufferARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82109)
- [`image\gpu\glMapBufferOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82122)
- [`image\gpu\glMapBufferRange`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82135)
- [`image\gpu\glMapBufferRangeEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82150)
- [`image\gpu\glMapNamedBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82277)
- [`image\gpu\glMapNamedBufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82290)
- [`image\gpu\glMapNamedBufferRange`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82303)
- [`image\gpu\glMapNamedBufferRangeEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82318)
- [`image\gpu\glMapObjectBufferATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L82333)
- [`image\gpu\glUnmapBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100375)
- [`image\gpu\glUnmapBufferARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100387)
- [`image\gpu\glUnmapBufferOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100399)
- [`image\gpu\glUnmapNamedBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100411)
- [`image\gpu\glUnmapNamedBufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100423)
- [`image\gpu\glUnmapObjectBufferATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100435)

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

- [`image\gpu\SDL_CopyGPUBufferToBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44458) — Performs a buffer-to-buffer copy.
- [`image\gpu\SDL_DownloadFromGPUBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45527) — Copies data from a buffer to a transfer buffer on the GPU timeline.
- [`image\gpu\SDL_UploadToGPUBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56621) — Uploads data from a transfer buffer to a buffer.
- [`image\gpu\glBufferData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63199)
- [`image\gpu\glBufferDataARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63214)
- [`image\gpu\glBufferSubData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63336)
- [`image\gpu\glBufferSubDataARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63351)
- [`image\gpu\glClearBufferData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63522)
- [`image\gpu\glClearBufferSubData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63538)
- [`image\gpu\glClearBufferfi`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63556)
- [`image\gpu\glClearBufferfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63571)
- [`image\gpu\glClearBufferiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63585)
- [`image\gpu\glClearBufferuiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63599)
- [`image\gpu\glClearNamedBufferData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63745)
- [`image\gpu\glClearNamedBufferDataEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63761)
- [`image\gpu\glClearNamedBufferSubData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63777)
- [`image\gpu\glClearNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63795)
- [`image\gpu\glCopyBufferSubData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66196)
- [`image\gpu\glCopyBufferSubDataNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66212)
- [`image\gpu\glCopyNamedBufferSubData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66560)
- [`image\gpu\glGetBufferSubData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73102)
- [`image\gpu\glGetBufferSubDataARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73117)
- [`image\gpu\glGetNamedBufferSubData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75335)
- [`image\gpu\glGetNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75350)
- [`image\gpu\glInvalidateBufferData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80487)
- [`image\gpu\glInvalidateBufferSubData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80499)
- [`image\gpu\glLGPUNamedBufferSubDataNVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81310)
- [`image\gpu\glMulticastBufferSubDataNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85383)
- [`image\gpu\glMulticastCopyBufferSubDataNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85399)
- [`image\gpu\glNamedBufferData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85593)
- [`image\gpu\glNamedBufferDataEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85608)
- [`image\gpu\glNamedBufferSubData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85731)
- [`image\gpu\glNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85746)
- [`image\gpu\glNamedCopyBufferSubDataEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85761)
- [`image\gpu\glUpdateObjectBufferATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100460)
- [`image\gpu\glUploadGpuMaskNVX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L100476)
- [`image\gpu\sg_copy_buffer_to_buffer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6074)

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

- [`image\gpu\SDL_BindGPUComputeStorageBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43733) — Binds storage buffers as readonly for use on the compute pipeline.
- [`image\gpu\SDL_BindGPUFragmentStorageBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43778) — Binds storage buffers for use on the fragment shader.
- [`image\gpu\SDL_BindGPUIndexBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43821) — Binds an index buffer on a command buffer for use with subsequent draw calls.
- [`image\gpu\SDL_BindGPUVertexBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43835) — Binds vertex buffers on a command buffer for use with subsequent draw calls.
- [`image\gpu\SDL_BindGPUVertexStorageBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43865) — Binds storage buffers for use on the vertex shader.
- [`image\gpu\glBindBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61703)
- [`image\gpu\glBindBufferARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61716)
- [`image\gpu\glBindBufferBase`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61729)
- [`image\gpu\glBindBufferBaseEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61743)
- [`image\gpu\glBindBufferBaseNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61757)
- [`image\gpu\glBindBufferOffsetEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61771)
- [`image\gpu\glBindBufferOffsetNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61786)
- [`image\gpu\glBindBufferRange`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61801)
- [`image\gpu\glBindBufferRangeEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61817)
- [`image\gpu\glBindBuffersBase`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61849)
- [`image\gpu\glBindBuffersRange`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61864)
- [`image\gpu\glBindVertexBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62336)
- [`image\gpu\glBindVertexBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62351)
- [`image\gpu\glVertexArrayBindVertexBufferEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101491)

<a id="family-buffers-query"></a>
### Buffer parameters and state

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buffer`, `buffers`, `memoryObject`, `memory`, `target` | Buffer or memory object. target selects a bound OpenGL buffer; buffer/buf identifies an object. transfer_buffer handles CPU↔GPU transfers. |
| `pname`, `params` | pname/attribute selects a property. Set/Parameter takes its new value; Get/Query writes an output parameter. |
| `program`, `bufferIndex`, `first`, `count`, `maxBuffers`, `numBuffers` | Program/binding index or query range. maxBuffers bounds the output array; numBuffers receives the buffer count. |

- [`image\gpu\glExtGetBufferPointervQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70529)
- [`image\gpu\glExtGetBuffersQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70542)
- [`image\gpu\glGetActiveAtomicCounterBufferiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72661)
- [`image\gpu\glGetBufferParameteri64v`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73004)
- [`image\gpu\glGetBufferParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73018)
- [`image\gpu\glGetBufferParameterivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73032)
- [`image\gpu\glGetBufferParameterui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73046)
- [`image\gpu\glGetBufferPointerv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73060)
- [`image\gpu\glGetBufferPointervARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73074)
- [`image\gpu\glGetBufferPointervOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73088)
- [`image\gpu\glGetMemoryObjectDetachedResourcesuivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74921)
- [`image\gpu\glGetMemoryObjectParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74937)
- [`image\gpu\glGetNamedBufferParameteri64v`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75251)
- [`image\gpu\glGetNamedBufferParameteriv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75265)
- [`image\gpu\glGetNamedBufferParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75279)
- [`image\gpu\glGetNamedBufferParameterui64vNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75293)
- [`image\gpu\glGetNamedBufferPointerv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75307)
- [`image\gpu\glGetNamedBufferPointervEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75321)
- [`image\gpu\glGetObjectBufferfvATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75602)
- [`image\gpu\glGetObjectBufferivATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75616)
- [`image\gpu\glIsBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80621)
- [`image\gpu\glIsBufferARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80633)
- [`image\gpu\glIsBufferResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80645)
- [`image\gpu\glIsMemoryObjectEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80830)
- [`image\gpu\glIsNamedBufferResidentNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80855)
- [`image\gpu\glIsObjectBufferATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80880)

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

- [`image\gpu\glBufferAttachMemoryNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63185)
- [`image\gpu\glBufferPageCommitmentARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63229)
- [`image\gpu\glBufferPageCommitmentMemNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63244)
- [`image\gpu\glBufferParameteriAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63261)
- [`image\gpu\glBufferStorage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63275)
- [`image\gpu\glBufferStorageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63290)
- [`image\gpu\glBufferStorageExternalEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63305)
- [`image\gpu\glBufferStorageMemEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63321)
- [`image\gpu\glFreeObjectBufferATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72084)
- [`image\gpu\glMemoryObjectParameterivEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83025)
- [`image\gpu\glNamedBufferAttachMemoryNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85579)
- [`image\gpu\glNamedBufferPageCommitmentARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85623)
- [`image\gpu\glNamedBufferPageCommitmentEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85638)
- [`image\gpu\glNamedBufferPageCommitmentMemNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85653)
- [`image\gpu\glNamedBufferStorage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85670)
- [`image\gpu\glNamedBufferStorageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85685)
- [`image\gpu\glNamedBufferStorageExternalEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85700)
- [`image\gpu\glNamedBufferStorageMemEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L85716)
- [`image\gpu\glNewObjectBufferATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86368)
- [`image\gpu\glResetMemoryObjectParameterNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92662)
- [`image\gpu\glResizeBuffersMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92699)

<a id="family-buffers-external"></a>
### Importing external memory

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `memory` | GPU memory object receiving external storage. |
| `size` | Imported memory size in bytes. |
| `fd`, `handle`, `name`, `handleType` | External-memory descriptor, handle or name and its handle type. |

- [`image\gpu\glImportMemoryFdEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80067)
- [`image\gpu\glImportMemoryWin32HandleEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80082)
- [`image\gpu\glImportMemoryWin32NameEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80097)

<a id="family-buffers-layout"></a>
### Vertex-array buffers

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `vaobj`, `bindingindex`, `first`, `count` | Vertex array, first binding and number of bindings to change. |
| `buffer`, `buffers` | Vertex buffer or buffer array. |
| `offset`, `offsets`, `stride`, `strides` | Starting offsets and record strides in bytes, one per buffer. |

- [`image\gpu\glVertexArrayElementBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101553)
- [`image\gpu\glVertexArrayVertexBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101851)
- [`image\gpu\glVertexArrayVertexBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L101867)

<a id="family-buffers-samples"></a>
### Sample-buffer settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `mask` | Allowed multisample mask applied to each fragment’s sample mask. glTagSampleBufferSGIX tags the current sample buffer without arguments. |

- [`image\gpu\glTagSampleBufferSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94716)
- [`image\gpu\glTbufferMask3DFX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94871)

<a id="family-buffers-paths"></a>
### Glyph data in memory

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `fontData`, `fontSize` | Font bytes and length. |
| `fontTarget`, `faceIndex` | Font-source kind and face index within the file. |
| `firstGlyphIndex`, `numGlyphs`, `firstPathName` | First glyph, glyph count and first generated path ID. |
| `pathParameterTemplate`, `emScale` | Template path providing parameters and em-unit scale. |

- [`image\gpu\glPathMemoryGlyphIndexArrayNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87245)

<a id="family-buffers-transient"></a>
### Transient-buffer writes

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buf`, `desc` | Buffer and description of the data/range to record. |

- [`image\gpu\sg_seal_buffer`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7499)
- [`image\gpu\sg_write_buffer_transient`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7756)
- [`image\gpu\sg_write_buffer_unsealed`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7768)

<a id="family-buffers-tracking"></a>
### Memory-allocation tracking

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ptr`, `user_data` | Address to release and configured allocator user data. |

- [`image\gpu\smemtrack_free`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L9079)
- [`image\gpu\smemtrack_info`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L9092)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
