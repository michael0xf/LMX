# Diagnostics and implementation information

Diagnostics and implementation information — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L62738) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2834) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\InsertGPUDebugLabel`](../../docs/core_catalog/bindings/image.lm2#L26961) — Inserts an arbitrary string label into the command buffer callstream.
- [`image\gpu\PopGPUDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L26918) — Ends the most-recently pushed debug group.
- [`image\gpu\PushGPUDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L26950) — Begins a debug group with an arbitrary name.
- [`image\gpu\glAsyncMarkerSGIX`](../../docs/core_catalog/bindings/image.lm2#L30317)
- [`image\gpu\glDeleteAsyncMarkersSGIX`](../../docs/core_catalog/bindings/image.lm2#L8786)
- [`image\gpu\glGenAsyncMarkersSGIX`](../../docs/core_catalog/bindings/image.lm2#L3415)
- [`image\gpu\glGetObjectLabel`](../../docs/core_catalog/bindings/image.lm2#L18751)
- [`image\gpu\glGetObjectLabelEXT`](../../docs/core_catalog/bindings/image.lm2#L18826)
- [`image\gpu\glGetObjectLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L18756)
- [`image\gpu\glGetObjectPtrLabel`](../../docs/core_catalog/bindings/image.lm2#L7480)
- [`image\gpu\glGetObjectPtrLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L7485)
- [`image\gpu\glInsertEventMarkerEXT`](../../docs/core_catalog/bindings/image.lm2#L4650)
- [`image\gpu\glIsAsyncMarkerSGIX`](../../docs/core_catalog/bindings/image.lm2#L30322)
- [`image\gpu\glLabelObjectEXT`](../../docs/core_catalog/bindings/image.lm2#L18709)
- [`image\gpu\glObjectLabel`](../../docs/core_catalog/bindings/image.lm2#L18457)
- [`image\gpu\glObjectLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L18462)
- [`image\gpu\glObjectPtrLabel`](../../docs/core_catalog/bindings/image.lm2#L7425)
- [`image\gpu\glObjectPtrLabelKHR`](../../docs/core_catalog/bindings/image.lm2#L7430)
- [`image\gpu\glPopDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L24797)
- [`image\gpu\glPopDebugGroupKHR`](../../docs/core_catalog/bindings/image.lm2#L24802)
- [`image\gpu\glPopGroupMarkerEXT`](../../docs/core_catalog/bindings/image.lm2#L24807)
- [`image\gpu\glPushDebugGroup`](../../docs/core_catalog/bindings/image.lm2#L18488)
- [`image\gpu\glPushDebugGroupKHR`](../../docs/core_catalog/bindings/image.lm2#L18493)
- [`image\gpu\glPushGroupMarkerEXT`](../../docs/core_catalog/bindings/image.lm2#L4655)
- [`image\gpu\glStringMarkerGREMEDY`](../../docs/core_catalog/bindings/image.lm2#L4639)
- [`image\gpu\sg_pop_debug_group`](../../docs/core_catalog/bindings/image.lm2#L64447)
- [`image\gpu\sg_push_debug_group`](../../docs/core_catalog/bindings/image.lm2#L65615)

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

- [`image\gpu\RenderDebugText`](../../docs/core_catalog/bindings/image.lm2#L7295) — Draw debug text to an SDL_Renderer.
- [`image\gpu\RenderDebugTextFormat`](../../docs/core_catalog/bindings/image.lm2#L7310) — Draw debug text to an SDL_Renderer.
- [`image\gpu\glDebugMessageCallback`](../../docs/core_catalog/bindings/image.lm2#L5935)
- [`image\gpu\glDebugMessageCallbackAMD`](../../docs/core_catalog/bindings/image.lm2#L5940)
- [`image\gpu\glDebugMessageCallbackARB`](../../docs/core_catalog/bindings/image.lm2#L5945)
- [`image\gpu\glDebugMessageCallbackKHR`](../../docs/core_catalog/bindings/image.lm2#L5950)
- [`image\gpu\glDebugMessageControl`](../../docs/core_catalog/bindings/image.lm2#L22904)
- [`image\gpu\glDebugMessageControlARB`](../../docs/core_catalog/bindings/image.lm2#L22909)
- [`image\gpu\glDebugMessageControlKHR`](../../docs/core_catalog/bindings/image.lm2#L22914)
- [`image\gpu\glDebugMessageEnableAMD`](../../docs/core_catalog/bindings/image.lm2#L18930)
- [`image\gpu\glDebugMessageInsert`](../../docs/core_catalog/bindings/image.lm2#L24264)
- [`image\gpu\glDebugMessageInsertAMD`](../../docs/core_catalog/bindings/image.lm2#L22674)
- [`image\gpu\glDebugMessageInsertARB`](../../docs/core_catalog/bindings/image.lm2#L24269)
- [`image\gpu\glDebugMessageInsertKHR`](../../docs/core_catalog/bindings/image.lm2#L24274)
- [`image\gpu\glGetDebugMessageLog`](../../docs/core_catalog/bindings/image.lm2#L12060)
- [`image\gpu\glGetDebugMessageLogAMD`](../../docs/core_catalog/bindings/image.lm2#L12008)
- [`image\gpu\glGetDebugMessageLogARB`](../../docs/core_catalog/bindings/image.lm2#L12065)
- [`image\gpu\glGetDebugMessageLogKHR`](../../docs/core_catalog/bindings/image.lm2#L12070)
- [`image\gpu\glGetError`](../../docs/core_catalog/bindings/image.lm2#L24727)
- [`image\gpu\sgl_context_error`](../../docs/core_catalog/bindings/image.lm2#L64855)
- [`image\gpu\sgl_error`](../../docs/core_catalog/bindings/image.lm2#L64582)
- [`image\gpu\slog_func`](../../docs/core_catalog/bindings/image.lm2#L63978)

<a id="family-diagnostics-capabilities"></a>
### Drivers and capabilities

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `name`, `index` | Requested capability/driver string and index. |
| `driverControl`, `driverControls`, `num`, `size` | Driver-control ID or output list, capacity and returned count. |
| `driverControlString`, `bufSize`, `length` | Control-description buffer, capacity and returned string length. |

- [`image\gpu\GetGPUDriver`](../../docs/core_catalog/bindings/image.lm2#L3298) — Get the name of a built in GPU driver.
- [`image\gpu\GetNumGPUDrivers`](../../docs/core_catalog/bindings/image.lm2#L32737) — Get the number of GPU drivers compiled into SDL.
- [`image\gpu\GetNumRenderDrivers`](../../docs/core_catalog/bindings/image.lm2#L32739) — Get the number of 2D rendering drivers available for the current display.
- [`image\gpu\GetRenderDriver`](../../docs/core_catalog/bindings/image.lm2#L3303) — Use this function to get the name of a built in 2D rendering driver.
- [`image\gpu\glDisableDriverControlQCOM`](../../docs/core_catalog/bindings/image.lm2#L29612)
- [`image\gpu\glEnableDriverControlQCOM`](../../docs/core_catalog/bindings/image.lm2#L29617)
- [`image\gpu\glGetDriverControlStringQCOM`](../../docs/core_catalog/bindings/image.lm2#L12097)
- [`image\gpu\glGetDriverControlsQCOM`](../../docs/core_catalog/bindings/image.lm2#L7401)
- [`image\gpu\glGetString`](../../docs/core_catalog/bindings/image.lm2#L30603)
- [`image\gpu\glGetStringi`](../../docs/core_catalog/bindings/image.lm2#L30624)

<a id="family-diagnostics-names"></a>
### Graphics-resource names

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device`, `buffer`, `text` | SDL device, its buffer and debug name assigned to the buffer. |

- [`image\gpu\SetGPUBufferName`](../../docs/core_catalog/bindings/image.lm2#L27272) — Sets an arbitrary string constant to label a buffer.

<a id="family-diagnostics-valid"></a>
### Subsystem validity

**Arguments**

No arguments: sg_isvalid reports whether the current Sokol graphics subsystem is initialized.

- [`image\gpu\sg_isvalid`](../../docs/core_catalog/bindings/image.lm2#L64422)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
