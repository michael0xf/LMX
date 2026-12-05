# Diagnostics and implementation information

Diagnostics and implementation information — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-diagnostics"></a>
## Diagnostics and implementation information

Driver and capability information guides configuration. Debug labels and groups associate GPU diagnostics with particular objects and frame stages; a callback receives diagnostic messages.

For example, label a buffer and bracket a frame stage with a debug group. A driver message can then be associated with the named resource and processing stage.

<a id="family-diagnostics-markers"></a>
### Object labels and message groups

- `image\gpu\SDL_InsertGPUDebugLabel` — Inserts an arbitrary string label into the command buffer callstream.
- `image\gpu\SDL_PopGPUDebugGroup` — Ends the most-recently pushed debug group.
- `image\gpu\SDL_PushGPUDebugGroup` — Begins a debug group with an arbitrary name.
- `image\gpu\glAsyncMarkerSGIX`
- `image\gpu\glDeleteAsyncMarkersSGIX`
- `image\gpu\glGenAsyncMarkersSGIX`
- `image\gpu\glGetObjectLabel`
- `image\gpu\glGetObjectLabelEXT`
- `image\gpu\glGetObjectLabelKHR`
- `image\gpu\glGetObjectPtrLabel`
- `image\gpu\glGetObjectPtrLabelKHR`
- `image\gpu\glInsertEventMarkerEXT`
- `image\gpu\glIsAsyncMarkerSGIX`
- `image\gpu\glLabelObjectEXT`
- `image\gpu\glObjectLabel`
- `image\gpu\glObjectLabelKHR`
- `image\gpu\glObjectPtrLabel`
- `image\gpu\glObjectPtrLabelKHR`
- `image\gpu\glPopDebugGroup`
- `image\gpu\glPopDebugGroupKHR`
- `image\gpu\glPopGroupMarkerEXT`
- `image\gpu\glPushDebugGroup`
- `image\gpu\glPushDebugGroupKHR`
- `image\gpu\glPushGroupMarkerEXT`
- `image\gpu\glStringMarkerGREMEDY`
- `image\gpu\sg_pop_debug_group`
- `image\gpu\sg_push_debug_group`

<a id="family-diagnostics-messages"></a>
### Receiving and controlling messages

- `image\gpu\SDL_RenderDebugText` — Draw debug text to an SDL_Renderer.
- `image\gpu\SDL_RenderDebugTextFormat` — Draw debug text to an SDL_Renderer.
- `image\gpu\glDebugMessageCallback`
- `image\gpu\glDebugMessageCallbackAMD`
- `image\gpu\glDebugMessageCallbackARB`
- `image\gpu\glDebugMessageCallbackKHR`
- `image\gpu\glDebugMessageControl`
- `image\gpu\glDebugMessageControlARB`
- `image\gpu\glDebugMessageControlKHR`
- `image\gpu\glDebugMessageEnableAMD`
- `image\gpu\glDebugMessageInsert`
- `image\gpu\glDebugMessageInsertAMD`
- `image\gpu\glDebugMessageInsertARB`
- `image\gpu\glDebugMessageInsertKHR`
- `image\gpu\glGetDebugMessageLog`
- `image\gpu\glGetDebugMessageLogAMD`
- `image\gpu\glGetDebugMessageLogARB`
- `image\gpu\glGetDebugMessageLogKHR`
- `image\gpu\glGetError`
- `image\gpu\sgl_context_error`
- `image\gpu\sgl_error`
- `image\gpu\slog_func`

<a id="family-diagnostics-capabilities"></a>
### Drivers and capabilities

- `image\gpu\SDL_GetGPUDriver` — Get the name of a built in GPU driver.
- `image\gpu\SDL_GetNumGPUDrivers` — Get the number of GPU drivers compiled into SDL.
- `image\gpu\SDL_GetNumRenderDrivers` — Get the number of 2D rendering drivers available for the current display.
- `image\gpu\SDL_GetRenderDriver` — Use this function to get the name of a built in 2D rendering driver.
- `image\gpu\glDisableDriverControlQCOM`
- `image\gpu\glEnableDriverControlQCOM`
- `image\gpu\glGetDriverControlStringQCOM`
- `image\gpu\glGetDriverControlsQCOM`
- `image\gpu\glGetString`
- `image\gpu\glGetStringi`

<a id="family-diagnostics-names"></a>
### Graphics-resource names

- `image\gpu\SDL_SetGPUBufferName` — Sets an arbitrary string constant to label a buffer.

<a id="family-diagnostics-valid"></a>
### Subsystem validity

- `image\gpu\sg_isvalid`

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
