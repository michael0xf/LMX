# Commands and graphics pipelines

Commands and graphics pipelines — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70158) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L3117) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\glCreateStatesNV`](../../docs/core_catalog/bindings/image.lm2#L78700)
- [`image\gpu\glDeleteStatesNV`](../../docs/core_catalog/bindings/image.lm2#L78756)
- [`image\gpu\glGetCommandHeaderNV`](../../docs/core_catalog/bindings/image.lm2#L79138)
- [`image\gpu\glIsStateNV`](../../docs/core_catalog/bindings/image.lm2#L79682)
- [`image\gpu\glStateCaptureNV`](../../docs/core_catalog/bindings/image.lm2#L80604)
- [`image\gpu\scb_destroy_cmdbuf`](../../docs/core_catalog/bindings/image.lm2#L81560)
- [`image\gpu\scb_make_cmdbuf`](../../docs/core_catalog/bindings/image.lm2#L81566)
- [`image\gpu\sg_commit`](../../docs/core_catalog/bindings/image.lm2#L81656)
- [`image\gpu\sg_mtl_command_queue`](../../docs/core_catalog/bindings/image.lm2#L81716)
- [`image\gpu\sg_mtl_compute_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L81717)
- [`image\gpu\sg_reset_state_cache`](../../docs/core_catalog/bindings/image.lm2#L81774)
- [`image\gpu\sg_wgpu_command_encoder`](../../docs/core_catalog/bindings/image.lm2#L81786)
- [`image\gpu\sgl_end`](../../docs/core_catalog/bindings/image.lm2#L81825)
- [`image\gpu\sgl_num_commands`](../../docs/core_catalog/bindings/image.lm2#L81843)
- [`image\gpu\AcquireGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L77914) — Acquire a command buffer.
- [`image\gpu\CancelGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L77935) — Cancels a command buffer.
- [`image\gpu\SubmitGPUCommandBuffer`](../../docs/core_catalog/bindings/image.lm2#L78102) — Submits a command buffer so its commands can be processed on the GPU.

<a id="family-commands-bindings"></a>
### Resource and state selection

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `cb`, `bindings` | Command buffer and description of vertex/index buffers, images and samplers to bind. |

- [`image\gpu\glGetGraphicsResetStatus`](../../docs/core_catalog/bindings/image.lm2#L79193)
- [`image\gpu\glGetGraphicsResetStatusARB`](../../docs/core_catalog/bindings/image.lm2#L79194)
- [`image\gpu\glGetGraphicsResetStatusEXT`](../../docs/core_catalog/bindings/image.lm2#L79195)
- [`image\gpu\glGetGraphicsResetStatusKHR`](../../docs/core_catalog/bindings/image.lm2#L79196)
- [`image\gpu\scb_apply_bindings`](../../docs/core_catalog/bindings/image.lm2#L81553)
- [`image\gpu\scb_reset`](../../docs/core_catalog/bindings/image.lm2#L81569)
- [`image\gpu\sg_apply_bindings`](../../docs/core_catalog/bindings/image.lm2#L81645)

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

- [`image\gpu\glGetBooleanIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L79109)
- [`image\gpu\glGetBooleani_v`](../../docs/core_catalog/bindings/image.lm2#L79110)
- [`image\gpu\glGetBooleanv`](../../docs/core_catalog/bindings/image.lm2#L79111)
- [`image\gpu\glGetDoubleIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L79158)
- [`image\gpu\glGetDoublei_v`](../../docs/core_catalog/bindings/image.lm2#L79159)
- [`image\gpu\glGetDoublei_vEXT`](../../docs/core_catalog/bindings/image.lm2#L79160)
- [`image\gpu\glGetDoublev`](../../docs/core_catalog/bindings/image.lm2#L79161)
- [`image\gpu\glGetFixedvOES`](../../docs/core_catalog/bindings/image.lm2#L79169)
- [`image\gpu\glGetFloatIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L79170)
- [`image\gpu\glGetFloati_v`](../../docs/core_catalog/bindings/image.lm2#L79171)
- [`image\gpu\glGetFloati_vEXT`](../../docs/core_catalog/bindings/image.lm2#L79172)
- [`image\gpu\glGetFloati_vNV`](../../docs/core_catalog/bindings/image.lm2#L79173)
- [`image\gpu\glGetFloati_vOES`](../../docs/core_catalog/bindings/image.lm2#L79174)
- [`image\gpu\glGetFloatv`](../../docs/core_catalog/bindings/image.lm2#L79175)
- [`image\gpu\glGetFragDataIndex`](../../docs/core_catalog/bindings/image.lm2#L79177)
- [`image\gpu\glGetFragDataIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L79178)
- [`image\gpu\glGetHandleARB`](../../docs/core_catalog/bindings/image.lm2#L79197)
- [`image\gpu\glGetInfoLogARB`](../../docs/core_catalog/bindings/image.lm2#L79209)
- [`image\gpu\glGetInteger64i_v`](../../docs/core_catalog/bindings/image.lm2#L79211)
- [`image\gpu\glGetInteger64v`](../../docs/core_catalog/bindings/image.lm2#L79212)
- [`image\gpu\glGetInteger64vAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79213)
- [`image\gpu\glGetInteger64vEXT`](../../docs/core_catalog/bindings/image.lm2#L79214)
- [`image\gpu\glGetIntegerIndexedvEXT`](../../docs/core_catalog/bindings/image.lm2#L79215)
- [`image\gpu\glGetIntegeri_v`](../../docs/core_catalog/bindings/image.lm2#L79216)
- [`image\gpu\glGetIntegeri_vEXT`](../../docs/core_catalog/bindings/image.lm2#L79217)
- [`image\gpu\glGetIntegerui64i_vNV`](../../docs/core_catalog/bindings/image.lm2#L79218)
- [`image\gpu\glGetIntegerui64vNV`](../../docs/core_catalog/bindings/image.lm2#L79219)
- [`image\gpu\glGetIntegerv`](../../docs/core_catalog/bindings/image.lm2#L79220)
- [`image\gpu\glGetInternalformati64v`](../../docs/core_catalog/bindings/image.lm2#L79222)
- [`image\gpu\glGetInternalformativ`](../../docs/core_catalog/bindings/image.lm2#L79223)
- [`image\gpu\glGetMapParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L79238)
- [`image\gpu\glGetMapParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L79239)
- [`image\gpu\glGetMapdv`](../../docs/core_catalog/bindings/image.lm2#L79240)
- [`image\gpu\glGetMapfv`](../../docs/core_catalog/bindings/image.lm2#L79241)
- [`image\gpu\glGetMapiv`](../../docs/core_catalog/bindings/image.lm2#L79242)
- [`image\gpu\glGetMapxvOES`](../../docs/core_catalog/bindings/image.lm2#L79243)
- [`image\gpu\glGetMinmax`](../../docs/core_catalog/bindings/image.lm2#L79249)
- [`image\gpu\glGetMinmaxEXT`](../../docs/core_catalog/bindings/image.lm2#L79250)
- [`image\gpu\glGetMinmaxParameterfv`](../../docs/core_catalog/bindings/image.lm2#L79251)
- [`image\gpu\glGetMinmaxParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L79252)
- [`image\gpu\glGetMinmaxParameteriv`](../../docs/core_catalog/bindings/image.lm2#L79253)
- [`image\gpu\glGetMinmaxParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L79254)
- [`image\gpu\glGetObjectParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L79298)
- [`image\gpu\glGetObjectParameterivAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79299)
- [`image\gpu\glGetObjectParameterivARB`](../../docs/core_catalog/bindings/image.lm2#L79300)
- [`image\gpu\glGetPerfCounterInfoINTEL`](../../docs/core_catalog/bindings/image.lm2#L79318)
- [`image\gpu\glGetStageIndexNV`](../../docs/core_catalog/bindings/image.lm2#L79416)
- [`image\gpu\glGetUnsignedBytei_vEXT`](../../docs/core_catalog/bindings/image.lm2#L79494)
- [`image\gpu\glGetUnsignedBytevEXT`](../../docs/core_catalog/bindings/image.lm2#L79495)
- [`image\gpu\glGetVideoi64vNV`](../../docs/core_catalog/bindings/image.lm2#L79537)
- [`image\gpu\glGetVideoivNV`](../../docs/core_catalog/bindings/image.lm2#L79538)
- [`image\gpu\glGetVideoui64vNV`](../../docs/core_catalog/bindings/image.lm2#L79539)
- [`image\gpu\glGetVideouivNV`](../../docs/core_catalog/bindings/image.lm2#L79540)
- [`image\gpu\glGetVkProcAddrNV`](../../docs/core_catalog/bindings/image.lm2#L79541)
- [`image\gpu\glGetnMapdv`](../../docs/core_catalog/bindings/image.lm2#L79550)
- [`image\gpu\glGetnMapdvARB`](../../docs/core_catalog/bindings/image.lm2#L79551)
- [`image\gpu\glGetnMapfv`](../../docs/core_catalog/bindings/image.lm2#L79552)
- [`image\gpu\glGetnMapfvARB`](../../docs/core_catalog/bindings/image.lm2#L79553)
- [`image\gpu\glGetnMapiv`](../../docs/core_catalog/bindings/image.lm2#L79554)
- [`image\gpu\glGetnMapivARB`](../../docs/core_catalog/bindings/image.lm2#L79555)
- [`image\gpu\glGetnMinmax`](../../docs/core_catalog/bindings/image.lm2#L79556)
- [`image\gpu\glGetnMinmaxARB`](../../docs/core_catalog/bindings/image.lm2#L79557)
- [`image\gpu\glIsNameAMD`](../../docs/core_catalog/bindings/image.lm2#L79661)
- [`image\gpu\sgl_get_context`](../../docs/core_catalog/bindings/image.lm2#L81828)

<a id="family-commands-lifetime"></a>
### Context setup and shutdown

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `desc`, `view` | Graphics context, its configuration or resource view. Setup/Make takes a description; Destroy/Shutdown ends the corresponding state. |

- [`image\gpu\scb_setup`](../../docs/core_catalog/bindings/image.lm2#L81570)
- [`image\gpu\scb_shutdown`](../../docs/core_catalog/bindings/image.lm2#L81571)
- [`image\gpu\sg_alloc_view`](../../docs/core_catalog/bindings/image.lm2#L81644)
- [`image\gpu\sg_dealloc_view`](../../docs/core_catalog/bindings/image.lm2#L81673)
- [`image\gpu\sg_destroy_view`](../../docs/core_catalog/bindings/image.lm2#L81679)
- [`image\gpu\sg_fail_view`](../../docs/core_catalog/bindings/image.lm2#L81693)
- [`image\gpu\sg_init_view`](../../docs/core_catalog/bindings/image.lm2#L81704)
- [`image\gpu\sg_make_view`](../../docs/core_catalog/bindings/image.lm2#L81715)
- [`image\gpu\sg_setup`](../../docs/core_catalog/bindings/image.lm2#L81777)
- [`image\gpu\sg_shutdown`](../../docs/core_catalog/bindings/image.lm2#L81778)
- [`image\gpu\sg_uninit_view`](../../docs/core_catalog/bindings/image.lm2#L81785)
- [`image\gpu\sgl_destroy_context`](../../docs/core_catalog/bindings/image.lm2#L81819)
- [`image\gpu\sgl_make_context`](../../docs/core_catalog/bindings/image.lm2#L81836)
- [`image\gpu\sgl_setup`](../../docs/core_catalog/bindings/image.lm2#L81858)
- [`image\gpu\sgl_shutdown`](../../docs/core_catalog/bindings/image.lm2#L81859)

<a id="family-commands-storage"></a>
### Allowing object-storage reclamation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `objectType`, `name` | Object kind and ID. |
| `option` | Option allowing backing storage to be discarded or requesting its recovery. The returned state reports whether contents survived. |

- [`image\gpu\glObjectPurgeableAPPLE`](../../docs/core_catalog/bindings/image.lm2#L80085)
- [`image\gpu\glObjectUnpurgeableAPPLE`](../../docs/core_catalog/bindings/image.lm2#L80086)

<a id="family-commands-submit"></a>
### Submitting recorded commands

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `cb` | Previously recorded command buffer to submit to the GPU. |

- [`image\gpu\scb_submit`](../../docs/core_catalog/bindings/image.lm2#L81572)

<a id="family-commands-trace"></a>
### Tracing API calls

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `trace_hooks` | Sokol call-tracing callbacks. Installation returns the previous callback set. |

- [`image\gpu\sg_install_trace_hooks`](../../docs/core_catalog/bindings/image.lm2#L81705)

<a id="family-commands-native"></a>
### Native queue and command encoder

**Arguments**

No arguments: these methods return the WebGPU queue or current compute-pass encoder from the active Sokol context.

- [`image\gpu\sg_wgpu_compute_pass_encoder`](../../docs/core_catalog/bindings/image.lm2#L81787)
- [`image\gpu\sg_wgpu_queue`](../../docs/core_catalog/bindings/image.lm2#L81795)

<a id="family-commands-context"></a>
### Context, layer and queue size

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ctx`, `layer_id` | Context or layer index whose queue state is queried or drawing is performed. |

- [`image\gpu\sgl_default_context`](../../docs/core_catalog/bindings/image.lm2#L81816)
- [`image\gpu\sgl_defaults`](../../docs/core_catalog/bindings/image.lm2#L81817)
- [`image\gpu\sgl_layer`](../../docs/core_catalog/bindings/image.lm2#L81829)
- [`image\gpu\sgl_num_vertices`](../../docs/core_catalog/bindings/image.lm2#L81844)
- [`image\gpu\sgl_set_context`](../../docs/core_catalog/bindings/image.lm2#L81857)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
