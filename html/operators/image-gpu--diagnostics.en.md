# Diagnostics and implementation information

Diagnostics and implementation information — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Group: `image\gpu`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_sokol.lm3) | [Catalog](../../docs/core_catalog/catalog/graphics_sokol.lmx) |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

<a id="purpose-diagnostics"></a>
## Diagnostics and implementation information

- [`image\gpu\SDL_GetGPUDriver`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5116) — Get the name of a built in GPU driver.
- [`image\gpu\SDL_GetNumGPUDrivers`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5235) — Get the number of GPU drivers compiled into SDL.
- [`image\gpu\SDL_GetNumRenderDrivers`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5244) — Get the number of 2D rendering drivers available for the current display.
- [`image\gpu\SDL_GetRenderDriver`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5287) — Use this function to get the name of a built in 2D rendering driver.
- [`image\gpu\SDL_InsertGPUDebugLabel`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5493) — Inserts an arbitrary string label into the command buffer callstream.
- [`image\gpu\SDL_PopGPUDebugGroup`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5679) — Ends the most-recently pushed debug group.
- [`image\gpu\SDL_PushGPUDebugGroup`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5685) — Begins a debug group with an arbitrary name.
- [`image\gpu\SDL_RenderDebugText`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5773) — Draw debug text to an SDL_Renderer.
- [`image\gpu\SDL_RenderDebugTextFormat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5774) — Draw debug text to an SDL_Renderer.
- [`image\gpu\glAsyncMarkerSGIX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6617)
- [`image\gpu\glDebugMessageCallback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7018)
- [`image\gpu\glDebugMessageCallbackAMD`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7019)
- [`image\gpu\glDebugMessageCallbackARB`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7020)
- [`image\gpu\glDebugMessageCallbackKHR`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7021)
- [`image\gpu\glDebugMessageControl`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7022)
- [`image\gpu\glDebugMessageControlARB`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7023)
- [`image\gpu\glDebugMessageControlKHR`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7024)
- [`image\gpu\glDebugMessageEnableAMD`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7025)
- [`image\gpu\glDebugMessageInsert`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7026)
- [`image\gpu\glDebugMessageInsertAMD`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7027)
- [`image\gpu\glDebugMessageInsertARB`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7028)
- [`image\gpu\glDebugMessageInsertKHR`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7029)
- [`image\gpu\glDeleteAsyncMarkersSGIX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7033)
- [`image\gpu\glDisableDriverControlQCOM`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7100)
- [`image\gpu\glEnableDriverControlQCOM`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7193)
- [`image\gpu\glGenAsyncMarkersSGIX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7360)
- [`image\gpu\glGetDebugMessageLog`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7462)
- [`image\gpu\glGetDebugMessageLogAMD`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7463)
- [`image\gpu\glGetDebugMessageLogARB`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7464)
- [`image\gpu\glGetDebugMessageLogKHR`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7465)
- [`image\gpu\glGetDriverControlStringQCOM`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7471)
- [`image\gpu\glGetDriverControlsQCOM`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7472)
- [`image\gpu\glGetError`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7473)
- [`image\gpu\glGetObjectLabel`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7604)
- [`image\gpu\glGetObjectLabelEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7605)
- [`image\gpu\glGetObjectLabelKHR`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7606)
- [`image\gpu\glGetObjectPtrLabel`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7610)
- [`image\gpu\glGetObjectPtrLabelKHR`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7611)
- [`image\gpu\glGetString`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7726)
- [`image\gpu\glGetStringi`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7727)
- [`image\gpu\glInsertEventMarkerEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7939)
- [`image\gpu\glIsAsyncMarkerSGIX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7951)
- [`image\gpu\glLabelObjectEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8008)
- [`image\gpu\glObjectLabel`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8390)
- [`image\gpu\glObjectLabelKHR`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8391)
- [`image\gpu\glObjectPtrLabel`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8392)
- [`image\gpu\glObjectPtrLabelKHR`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8393)
- [`image\gpu\glPopDebugGroup`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8481)
- [`image\gpu\glPopDebugGroupKHR`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8482)
- [`image\gpu\glPopGroupMarkerEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8483)
- [`image\gpu\glPushDebugGroup`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8686)
- [`image\gpu\glPushDebugGroupKHR`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8687)
- [`image\gpu\glPushGroupMarkerEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8688)
- [`image\gpu\glStringMarkerGREMEDY`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8933)
- [`image\gpu\sg_isvalid`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2286)
- [`image\gpu\sg_pop_debug_group`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2305)
- [`image\gpu\sg_push_debug_group`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2306)
- [`image\gpu\sgl_context_error`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2394)
- [`image\gpu\sgl_error`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2406)
- [`image\gpu\slog_func`](../../docs/core_catalog/catalog/graphics_sokol.lmx#L2472)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
