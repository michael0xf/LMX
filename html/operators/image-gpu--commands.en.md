# Commands and graphics pipelines

Commands and graphics pipelines — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L62738) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2834) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-commands"></a>
## Commands and graphics pipelines

A pipeline combines processing state; a command buffer records an ordered sequence of GPU work. Prepare resources, record commands in dependency order and submit them for execution.

<a id="family-commands-record"></a>
### Recording and submitting commands

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `cb`, `command_buffer`, `desc` | Command buffer or creation/submission description. |
| `state`, `states`, `n`, `size`, `tokenID`, `mode` | State object/array, entry count, command size and command token/mode. |

- [`image\gpu\glCreateStatesNV`](../../docs/core_catalog/bindings/image.lm2#L5102)
- [`image\gpu\glDeleteStatesNV`](../../docs/core_catalog/bindings/image.lm2#L5107)
- [`image\gpu\glGetCommandHeaderNV`](../../docs/core_catalog/bindings/image.lm2#L32256)
- [`image\gpu\glIsStateNV`](../../docs/core_catalog/bindings/image.lm2#L31503)
- [`image\gpu\glStateCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L31514)
- [`image\gpu\scb_destroy_cmdbuf`](../../docs/core_catalog/bindings/image.lm2#L64794)
- [`image\gpu\scb_make_cmdbuf`](../../docs/core_catalog/bindings/image.lm2#L65393)
- [`image\gpu\sg_commit`](../../docs/core_catalog/bindings/image.lm2#L64392)
- [`image\gpu\sg_mtl_command_queue`](../../docs/core_catalog/bindings/image.lm2#L64427)
- [`image\gpu\sg_mtl_compute_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L64432)
- [`image\gpu\sg_reset_state_cache`](../../docs/core_catalog/bindings/image.lm2#L64482)
- [`image\gpu\sg_wgpu_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L64497)
- [`image\gpu\sgl_end`](../../docs/core_catalog/bindings/image.lm2#L64577)
- [`image\gpu\sgl_num_commands`](../../docs/core_catalog/bindings/image.lm2#L64617)
- [`image\gpu\AcquireGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L27214) — Acquire a command buffer.
- [`image\gpu\CancelGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L26913) — Cancels a command buffer.
- [`image\gpu\SubmitGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L26923) — Submits a command buffer so its commands can be processed on the GPU.

<a id="family-commands-bindings"></a>
### Resource and state selection

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `cb`, `bindings` | Command buffer and description of vertex/index buffers, images and samplers to bind. |

- [`image\gpu\glGetGraphicsResetStatus`](../../docs/core_catalog/bindings/image.lm2#L24732)
- [`image\gpu\glGetGraphicsResetStatusARB`](../../docs/core_catalog/bindings/image.lm2#L24737)
- [`image\gpu\glGetGraphicsResetStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L24742)
- [`image\gpu\glGetGraphicsResetStatusKHR`](../../docs/core_catalog/bindings/image.lm2#L24747)
- [`image\gpu\scb_apply_bindings`](../../docs/core_catalog/bindings/image.lm2#L63797)
- [`image\gpu\scb_reset`](../../docs/core_catalog/bindings/image.lm2#L64809)
- [`image\gpu\sg_apply_bindings`](../../docs/core_catalog/bindings/image.lm2#L65363)

<a id="family-commands-query"></a>
### Reading current parameters

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `target`, `pname`, `index`, `name`, `identifier`, `objectType`, `obj`, `program`, `query`, `queryId`, `counterId`, `video_slot`, `shadertype` | Object/counter, index and selected property. |
| `params`, `v`, `value`, `values`, `result`, `data`, `type`, `types`, `format`, `internalformat` | Output value/array; type/format selects its representation. |
| `bufSize`, `maxLength`, `length`, `count`, `infoLog`, `counterName`, `counterNameLength`, `counterDesc`, `counterDescLength` | String/log buffers, capacities and returned lengths/counts. |
| `counterOffset`, `counterDataSize`, `counterTypeEnum`, `counterDataTypeEnum`, `rawCounterMaxValue` | Counter description outputs: record offset/size, kind, data type and maximum raw value. |
| `reset` | Whether accumulated data should be reset after reading. |

- [`image\gpu\glGetBooleanIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L21102)
- [`image\gpu\glGetBooleani_v`](../../docs/core_catalog/bindings/image.lm2#L21107)
- [`image\gpu\glGetBooleanv`](../../docs/core_catalog/bindings/image.lm2#L16080)
- [`image\gpu\glGetDoubleIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L21112)
- [`image\gpu\glGetDoublei_v`](../../docs/core_catalog/bindings/image.lm2#L21117)
- [`image\gpu\glGetDoublei_vEXT`](../../docs/core_catalog/bindings/image.lm2#L20722)
- [`image\gpu\glGetDoublev`](../../docs/core_catalog/bindings/image.lm2#L16085)
- [`image\gpu\glGetFixedvOES`](../../docs/core_catalog/bindings/image.lm2#L16090)
- [`image\gpu\glGetFloatIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L21122)
- [`image\gpu\glGetFloati_v`](../../docs/core_catalog/bindings/image.lm2#L21127)
- [`image\gpu\glGetFloati_vEXT`](../../docs/core_catalog/bindings/image.lm2#L20727)
- [`image\gpu\glGetFloati_vNV`](../../docs/core_catalog/bindings/image.lm2#L21132)
- [`image\gpu\glGetFloati_vOES`](../../docs/core_catalog/bindings/image.lm2#L21137)
- [`image\gpu\glGetFloatv`](../../docs/core_catalog/bindings/image.lm2#L16095)
- [`image\gpu\glGetFragDataIndex`](../../docs/core_catalog/bindings/image.lm2#L16248)
- [`image\gpu\glGetFragDataIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L16253)
- [`image\gpu\glGetHandleARB`](../../docs/core_catalog/bindings/image.lm2#L31029)
- [`image\gpu\glGetInfoLogARB`](../../docs/core_catalog/bindings/image.lm2#L12159)
- [`image\gpu\glGetInteger64i_v`](../../docs/core_catalog/bindings/image.lm2#L21142)
- [`image\gpu\glGetInteger64v`](../../docs/core_catalog/bindings/image.lm2#L15983)
- [`image\gpu\glGetInteger64vAPPLE`](../../docs/core_catalog/bindings/image.lm2#L16100)
- [`image\gpu\glGetInteger64vEXT`](../../docs/core_catalog/bindings/image.lm2#L15988)
- [`image\gpu\glGetIntegerIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L21147)
- [`image\gpu\glGetIntegeri_v`](../../docs/core_catalog/bindings/image.lm2#L21152)
- [`image\gpu\glGetIntegeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L21157)
- [`image\gpu\glGetIntegerui64i_vNV`](../../docs/core_catalog/bindings/image.lm2#L21844)
- [`image\gpu\glGetIntegerui64vNV`](../../docs/core_catalog/bindings/image.lm2#L16792)
- [`image\gpu\glGetIntegerv`](../../docs/core_catalog/bindings/image.lm2#L16105)
- [`image\gpu\glGetInternalformati64v`](../../docs/core_catalog/bindings/image.lm2#L22802)
- [`image\gpu\glGetInternalformativ`](../../docs/core_catalog/bindings/image.lm2#L22807)
- [`image\gpu\glGetMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L21475)
- [`image\gpu\glGetMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L21480)
- [`image\gpu\glGetMapdv`](../../docs/core_catalog/bindings/image.lm2#L21719)
- [`image\gpu\glGetMapfv`](../../docs/core_catalog/bindings/image.lm2#L21724)
- [`image\gpu\glGetMapiv`](../../docs/core_catalog/bindings/image.lm2#L21729)
- [`image\gpu\glGetMapxvOES`](../../docs/core_catalog/bindings/image.lm2#L21734)
- [`image\gpu\glGetMinmax`](../../docs/core_catalog/bindings/image.lm2#L17195)
- [`image\gpu\glGetMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L17181)
- [`image\gpu\glGetMinmaxParameterfv`](../../docs/core_catalog/bindings/image.lm2#L21485)
- [`image\gpu\glGetMinmaxParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L21490)
- [`image\gpu\glGetMinmaxParameteriv`](../../docs/core_catalog/bindings/image.lm2#L21495)
- [`image\gpu\glGetMinmaxParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L21500)
- [`image\gpu\glGetObjectParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L20661)
- [`image\gpu\glGetObjectParameterivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L23443)
- [`image\gpu\glGetObjectParameterivARB`](../../docs/core_catalog/bindings/image.lm2#L20666)
- [`image\gpu\glGetPerfCounterInfoINTEL`](../../docs/core_catalog/bindings/image.lm2#L24053)
- [`image\gpu\glGetStageIndexNV`](../../docs/core_catalog/bindings/image.lm2#L31467)
- [`image\gpu\glGetUnsignedBytei_vEXT`](../../docs/core_catalog/bindings/image.lm2#L21167)
- [`image\gpu\glGetUnsignedBytevEXT`](../../docs/core_catalog/bindings/image.lm2#L15993)
- [`image\gpu\glGetVideoi64vNV`](../../docs/core_catalog/bindings/image.lm2#L21907)
- [`image\gpu\glGetVideoivNV`](../../docs/core_catalog/bindings/image.lm2#L21912)
- [`image\gpu\glGetVideoui64vNV`](../../docs/core_catalog/bindings/image.lm2#L21917)
- [`image\gpu\glGetVideouivNV`](../../docs/core_catalog/bindings/image.lm2#L21922)
- [`image\gpu\glGetVkProcAddrNV`](../../docs/core_catalog/bindings/image.lm2#L27610)
- [`image\gpu\glGetnMapdv`](../../docs/core_catalog/bindings/image.lm2#L18614)
- [`image\gpu\glGetnMapdvARB`](../../docs/core_catalog/bindings/image.lm2#L18619)
- [`image\gpu\glGetnMapfv`](../../docs/core_catalog/bindings/image.lm2#L18624)
- [`image\gpu\glGetnMapfvARB`](../../docs/core_catalog/bindings/image.lm2#L18629)
- [`image\gpu\glGetnMapiv`](../../docs/core_catalog/bindings/image.lm2#L18634)
- [`image\gpu\glGetnMapivARB`](../../docs/core_catalog/bindings/image.lm2#L18639)
- [`image\gpu\glGetnMinmax`](../../docs/core_catalog/bindings/image.lm2#L17151)
- [`image\gpu\glGetnMinmaxARB`](../../docs/core_catalog/bindings/image.lm2#L17156)
- [`image\gpu\glIsNameAMD`](../../docs/core_catalog/bindings/image.lm2#L30062)
- [`image\gpu\sgl_get_context`](../../docs/core_catalog/bindings/image.lm2#L64587)

<a id="family-commands-lifetime"></a>
### Context setup and shutdown

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `desc`, `view` | Graphics context, its configuration or resource view. Setup/Make takes a description; Destroy/Shutdown ends the corresponding state. |

- [`image\gpu\scb_setup`](../../docs/core_catalog/bindings/image.lm2#L65398)
- [`image\gpu\scb_shutdown`](../../docs/core_catalog/bindings/image.lm2#L64277)
- [`image\gpu\sg_alloc_view`](../../docs/core_catalog/bindings/image.lm2#L64387)
- [`image\gpu\sg_dealloc_view`](../../docs/core_catalog/bindings/image.lm2#L65297)
- [`image\gpu\sg_destroy_view`](../../docs/core_catalog/bindings/image.lm2#L65302)
- [`image\gpu\sg_fail_view`](../../docs/core_catalog/bindings/image.lm2#L65307)
- [`image\gpu\sg_init_view`](../../docs/core_catalog/bindings/image.lm2#L63895)
- [`image\gpu\sg_make_view`](../../docs/core_catalog/bindings/image.lm2#L65468)
- [`image\gpu\sg_setup`](../../docs/core_catalog/bindings/image.lm2#L65503)
- [`image\gpu\sg_shutdown`](../../docs/core_catalog/bindings/image.lm2#L64487)
- [`image\gpu\sg_uninit_view`](../../docs/core_catalog/bindings/image.lm2#L65347)
- [`image\gpu\sgl_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L64860)
- [`image\gpu\sgl_make_context`](../../docs/core_catalog/bindings/image.lm2#L65528)
- [`image\gpu\sgl_setup`](../../docs/core_catalog/bindings/image.lm2#L65538)
- [`image\gpu\sgl_shutdown`](../../docs/core_catalog/bindings/image.lm2#L64647)

<a id="family-commands-storage"></a>
### Allowing object-storage reclamation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `objectType`, `name` | Object kind and ID. |
| `option` | Option allowing backing storage to be discarded or requesting its recovery. The returned state reports whether contents survived. |

- [`image\gpu\glObjectPurgeableAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30673)
- [`image\gpu\glObjectUnpurgeableAPPLE`](../../docs/core_catalog/bindings/image.lm2#L30678)

<a id="family-commands-submit"></a>
### Submitting recorded commands

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `cb` | Previously recorded command buffer to submit to the GPU. |

- [`image\gpu\scb_submit`](../../docs/core_catalog/bindings/image.lm2#L64814)

<a id="family-commands-trace"></a>
### Tracing API calls

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `trace_hooks` | Sokol call-tracing callbacks. Installation returns the previous callback set. |

- [`image\gpu\sg_install_trace_hooks`](../../docs/core_catalog/bindings/image.lm2#L65757)

<a id="family-commands-native"></a>
### Native queue and command encoder

**Arguments**

No arguments: these methods return the WebGPU queue or current compute-pass encoder from the active Sokol context.

- [`image\gpu\sg_wgpu_compute_pass_encoder`](../../docs/core_catalog/bindings/image.lm2#L64502)
- [`image\gpu\sg_wgpu_queue`](../../docs/core_catalog/bindings/image.lm2#L64512)

<a id="family-commands-context"></a>
### Context, layer and queue size

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `layer_id` | Context or layer index whose queue state is queried or drawing is performed. |

- [`image\gpu\sgl_default_context`](../../docs/core_catalog/bindings/image.lm2#L64552)
- [`image\gpu\sgl_defaults`](../../docs/core_catalog/bindings/image.lm2#L64557)
- [`image\gpu\sgl_layer`](../../docs/core_catalog/bindings/image.lm2#L63278)
- [`image\gpu\sgl_num_vertices`](../../docs/core_catalog/bindings/image.lm2#L64622)
- [`image\gpu\sgl_set_context`](../../docs/core_catalog/bindings/image.lm2#L64865)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
