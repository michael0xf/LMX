# Commands and graphics pipelines

Commands and graphics pipelines — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-commands"></a>
## Commands and graphics pipelines

A pipeline combines processing state; a command buffer records an ordered sequence of GPU work. Prepare resources, record commands in dependency order and submit them for execution.

<a id="family-commands-record"></a>
### Recording and submitting commands

- `image\gpu\glCreateStatesNV`
- `image\gpu\glDeleteStatesNV`
- `image\gpu\glGetCommandHeaderNV`
- `image\gpu\glIsStateNV`
- `image\gpu\glStateCaptureNV`
- `image\gpu\scb_destroy_cmdbuf`
- `image\gpu\scb_make_cmdbuf`
- `image\gpu\sg_commit`
- `image\gpu\sg_mtl_command_queue`
- `image\gpu\sg_mtl_compute_command_encoder`
- `image\gpu\sg_reset_state_cache`
- `image\gpu\sg_wgpu_command_encoder`
- `image\gpu\sgl_end`
- `image\gpu\sgl_num_commands`
- `image\gpu\SDL_AcquireGPUCommandBuffer` — Acquire a command buffer.
- `image\gpu\SDL_CancelGPUCommandBuffer` — Cancels a command buffer.
- `image\gpu\SDL_SubmitGPUCommandBuffer` — Submits a command buffer so its commands can be processed on the GPU.

<a id="family-commands-bindings"></a>
### Resource and state selection

- `image\gpu\glGetGraphicsResetStatus`
- `image\gpu\glGetGraphicsResetStatusARB`
- `image\gpu\glGetGraphicsResetStatusEXT`
- `image\gpu\glGetGraphicsResetStatusKHR`
- `image\gpu\scb_apply_bindings`
- `image\gpu\scb_reset`
- `image\gpu\sg_apply_bindings`

<a id="family-commands-query"></a>
### Reading current parameters

- `image\gpu\glGetBooleanIndexedvEXT`
- `image\gpu\glGetBooleani_v`
- `image\gpu\glGetBooleanv`
- `image\gpu\glGetDoubleIndexedvEXT`
- `image\gpu\glGetDoublei_v`
- `image\gpu\glGetDoublei_vEXT`
- `image\gpu\glGetDoublev`
- `image\gpu\glGetFixedvOES`
- `image\gpu\glGetFloatIndexedvEXT`
- `image\gpu\glGetFloati_v`
- `image\gpu\glGetFloati_vEXT`
- `image\gpu\glGetFloati_vNV`
- `image\gpu\glGetFloati_vOES`
- `image\gpu\glGetFloatv`
- `image\gpu\glGetFragDataIndex`
- `image\gpu\glGetFragDataIndexEXT`
- `image\gpu\glGetHandleARB`
- `image\gpu\glGetInfoLogARB`
- `image\gpu\glGetInteger64i_v`
- `image\gpu\glGetInteger64v`
- `image\gpu\glGetInteger64vAPPLE`
- `image\gpu\glGetInteger64vEXT`
- `image\gpu\glGetIntegerIndexedvEXT`
- `image\gpu\glGetIntegeri_v`
- `image\gpu\glGetIntegeri_vEXT`
- `image\gpu\glGetIntegerui64i_vNV`
- `image\gpu\glGetIntegerui64vNV`
- `image\gpu\glGetIntegerv`
- `image\gpu\glGetInternalformati64v`
- `image\gpu\glGetInternalformativ`
- `image\gpu\glGetMapParameterfvNV`
- `image\gpu\glGetMapParameterivNV`
- `image\gpu\glGetMapdv`
- `image\gpu\glGetMapfv`
- `image\gpu\glGetMapiv`
- `image\gpu\glGetMapxvOES`
- `image\gpu\glGetMinmax`
- `image\gpu\glGetMinmaxEXT`
- `image\gpu\glGetMinmaxParameterfv`
- `image\gpu\glGetMinmaxParameterfvEXT`
- `image\gpu\glGetMinmaxParameteriv`
- `image\gpu\glGetMinmaxParameterivEXT`
- `image\gpu\glGetObjectParameterfvARB`
- `image\gpu\glGetObjectParameterivAPPLE`
- `image\gpu\glGetObjectParameterivARB`
- `image\gpu\glGetPerfCounterInfoINTEL`
- `image\gpu\glGetStageIndexNV`
- `image\gpu\glGetUnsignedBytei_vEXT`
- `image\gpu\glGetUnsignedBytevEXT`
- `image\gpu\glGetVideoi64vNV`
- `image\gpu\glGetVideoivNV`
- `image\gpu\glGetVideoui64vNV`
- `image\gpu\glGetVideouivNV`
- `image\gpu\glGetVkProcAddrNV`
- `image\gpu\glGetnMapdv`
- `image\gpu\glGetnMapdvARB`
- `image\gpu\glGetnMapfv`
- `image\gpu\glGetnMapfvARB`
- `image\gpu\glGetnMapiv`
- `image\gpu\glGetnMapivARB`
- `image\gpu\glGetnMinmax`
- `image\gpu\glGetnMinmaxARB`
- `image\gpu\glIsNameAMD`
- `image\gpu\sgl_get_context`

<a id="family-commands-lifetime"></a>
### Context setup and shutdown

- `image\gpu\scb_setup`
- `image\gpu\scb_shutdown`
- `image\gpu\sg_alloc_view`
- `image\gpu\sg_dealloc_view`
- `image\gpu\sg_destroy_view`
- `image\gpu\sg_fail_view`
- `image\gpu\sg_init_view`
- `image\gpu\sg_make_view`
- `image\gpu\sg_setup`
- `image\gpu\sg_shutdown`
- `image\gpu\sg_uninit_view`
- `image\gpu\sgl_destroy_context`
- `image\gpu\sgl_make_context`
- `image\gpu\sgl_setup`
- `image\gpu\sgl_shutdown`

<a id="family-commands-storage"></a>
### Allowing object-storage reclamation

- `image\gpu\glObjectPurgeableAPPLE`
- `image\gpu\glObjectUnpurgeableAPPLE`

<a id="family-commands-submit"></a>
### Submitting recorded commands

- `image\gpu\scb_submit`

<a id="family-commands-trace"></a>
### Tracing API calls

- `image\gpu\sg_install_trace_hooks`

<a id="family-commands-native"></a>
### Native queue and command encoder

- `image\gpu\sg_wgpu_compute_pass_encoder`
- `image\gpu\sg_wgpu_queue`

<a id="family-commands-context"></a>
### Context, layer and queue size

- `image\gpu\sgl_default_context`
- `image\gpu\sgl_defaults`
- `image\gpu\sgl_layer`
- `image\gpu\sgl_num_vertices`
- `image\gpu\sgl_set_context`

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
