# Diagnostics and implementation information

Diagnostics and implementation information — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `identifier`, `object`, `name`, `ptr`, `id` | Object kind/ID, sync address or message-group ID. |
| `label`, `message`, `marker`, `string`, `text`, `length`, `len`, `bufSize` | Label/message text and length; for reads, bufSize bounds output storage and length returns actual length. |
| `source`, `type`, `range`, `command_buffer` | Message source/type, named-object range or command buffer receiving the marker. |

- [`image\gpu\SDL_InsertGPUDebugLabel`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51269) — Inserts an arbitrary string label into the command buffer callstream.
- [`image\gpu\SDL_PopGPUDebugGroup`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52355) — Ends the most-recently pushed debug group.
- [`image\gpu\SDL_PushGPUDebugGroup`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52427) — Begins a debug group with an arbitrary name.
- [`image\gpu\glAsyncMarkerSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61428)
- [`image\gpu\glDeleteAsyncMarkersSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67685)
- [`image\gpu\glGenAsyncMarkersSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72159)
- [`image\gpu\glGetObjectLabel`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75630)
- [`image\gpu\glGetObjectLabelEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75646)
- [`image\gpu\glGetObjectLabelKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75662)
- [`image\gpu\glGetObjectPtrLabel`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75721)
- [`image\gpu\glGetObjectPtrLabelKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75736)
- [`image\gpu\glInsertEventMarkerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80432)
- [`image\gpu\glIsAsyncMarkerSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80609)
- [`image\gpu\glLabelObjectEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81326)
- [`image\gpu\glObjectLabel`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86830)
- [`image\gpu\glObjectLabelKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86845)
- [`image\gpu\glObjectPtrLabel`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86860)
- [`image\gpu\glObjectPtrLabelKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86874)
- [`image\gpu\glPopDebugGroup`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88092)
- [`image\gpu\glPopDebugGroupKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88103)
- [`image\gpu\glPopGroupMarkerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L88114)
- [`image\gpu\glPushDebugGroup`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91217)
- [`image\gpu\glPushDebugGroupKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91232)
- [`image\gpu\glPushGroupMarkerEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91247)
- [`image\gpu\glStringMarkerGREMEDY`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94661)
- [`image\gpu\sg_pop_debug_group`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6902)
- [`image\gpu\sg_push_debug_group`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6913)

<a id="family-diagnostics-messages"></a>
### Receiving and controlling messages

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `callback`, `userParam`, `user_data`, `ctx` | Message callback and its user data/context. Keep the data alive until the callback is removed. |
| `source`, `sources`, `type`, `types`, `severity`, `severities`, `category`, `categories`, `id`, `ids`, `count`, `enabled` | Source/type/severity/message-ID filters; enabled selects whether matching messages are enabled, and count gives entry count. |
| `message`, `messageLog`, `buf`, `bufSize`, `length`, `lengths` | Message text or log buffer, byte capacity and returned message lengths. |
| `renderer`, `str`, `x`, `y` | Renderer, text and screen coordinates for debug printing. |
| `fmt`, `varargs`, `filename`, `line_nr`, `tag`, `log_item`, `log_level` | Message format/arguments, file/line, subsystem and log item/level. |

- [`image\gpu\SDL_RenderDebugText`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53245) — Draw debug text to an SDL_Renderer.
- [`image\gpu\SDL_RenderDebugTextFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53260) — Draw debug text to an SDL_Renderer.
- [`image\gpu\glDebugMessageCallback`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67437)
- [`image\gpu\glDebugMessageCallbackAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67450)
- [`image\gpu\glDebugMessageCallbackARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67463)
- [`image\gpu\glDebugMessageCallbackKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67476)
- [`image\gpu\glDebugMessageControl`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67489)
- [`image\gpu\glDebugMessageControlARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67506)
- [`image\gpu\glDebugMessageControlKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67523)
- [`image\gpu\glDebugMessageEnableAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67540)
- [`image\gpu\glDebugMessageInsert`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67556)
- [`image\gpu\glDebugMessageInsertAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67573)
- [`image\gpu\glDebugMessageInsertARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67589)
- [`image\gpu\glDebugMessageInsertKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67606)
- [`image\gpu\glGetDebugMessageLog`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73596)
- [`image\gpu\glGetDebugMessageLogAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73615)
- [`image\gpu\glGetDebugMessageLogARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73633)
- [`image\gpu\glGetDebugMessageLogKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73652)
- [`image\gpu\glGetError`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73768)
- [`image\gpu\sgl_context_error`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L7965)
- [`image\gpu\sgl_error`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L8104)
- [`image\gpu\slog_func`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L9048)

<a id="family-diagnostics-capabilities"></a>
### Drivers and capabilities

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `name`, `index` | Requested capability/driver string and index. |
| `driverControl`, `driverControls`, `num`, `size` | Driver-control ID or output list, capacity and returned count. |
| `driverControlString`, `bufSize`, `length` | Control-description buffer, capacity and returned string length. |

- [`image\gpu\SDL_GetGPUDriver`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47335) — Get the name of a built in GPU driver.
- [`image\gpu\SDL_GetNumGPUDrivers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41713) — Get the number of GPU drivers compiled into SDL.
- [`image\gpu\SDL_GetNumRenderDrivers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41725) — Get the number of 2D rendering drivers available for the current display.
- [`image\gpu\SDL_GetRenderDriver`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49377) — Use this function to get the name of a built in 2D rendering driver.
- [`image\gpu\glDisableDriverControlQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68554)
- [`image\gpu\glEnableDriverControlQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69906)
- [`image\gpu\glGetDriverControlStringQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73739)
- [`image\gpu\glGetDriverControlsQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L73754)
- [`image\gpu\glGetString`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77406)
- [`image\gpu\glGetStringi`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L77418)

<a id="family-diagnostics-names"></a>
### Graphics-resource names

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device`, `buffer`, `text` | SDL device, its buffer and debug name assigned to the buffer. |

- [`image\gpu\SDL_SetGPUBufferName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54357) — Sets an arbitrary string constant to label a buffer.

<a id="family-diagnostics-valid"></a>
### Subsystem validity

**Arguments**

No arguments: sg_isvalid reports whether the current Sokol graphics subsystem is initialized.

- [`image\gpu\sg_isvalid`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L6673)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
