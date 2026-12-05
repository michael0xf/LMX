# Devices, contexts and surfaces — 2

Devices, contexts and surfaces — the Sokol library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L62738) | Application windows, input, graphics and resource loading. |

<a id="purpose-context"></a>
## Devices, contexts and surfaces

These methods operate on an existing application window: title, icon and display mode, cursor and on-screen keyboard, dimensions and native handles.

For example, change the title with sapp_set_window_title, then toggle full-screen mode with sapp_toggle_fullscreen. Read the resulting dimensions through sapp_width and sapp_height.

<a id="family-context-present"></a>
### Surfaces and presentation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `str` | Text to place on the application clipboard. |

- [`image\gpu\sapp_set_window_title`](../../docs/core_catalog/bindings/image.lm2#L65742)
- [`image\gpu\sapp_toggle_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L64227)
- [`image\gpu\sapp_x11_get_window`](../../docs/core_catalog/bindings/image.lm2#L64257)
- [`image\gpu\sglue_swapchain`](../../docs/core_catalog/bindings/image.lm2#L64657)

<a id="family-context-binding"></a>
### Current contexts and native handles

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `cursor` | Cursor, native function/object name or path; property queries take a selector and output storage, and lists include capacity/count. |

- [`image\gpu\sapp_unbind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L64880)
- [`image\gpu\sapp_win32_get_hwnd`](../../docs/core_catalog/bindings/image.lm2#L64247)
- [`image\gpu\sapp_x11_get_display`](../../docs/core_catalog/bindings/image.lm2#L64252)
- [`image\gpu\sg_d3d11_device`](../../docs/core_catalog/bindings/image.lm2#L64397)
- [`image\gpu\sg_d3d11_device_context`](../../docs/core_catalog/bindings/image.lm2#L64402)
- [`image\gpu\sg_wgpu_device`](../../docs/core_catalog/bindings/image.lm2#L64507)

<a id="family-context-input"></a>
### Cursor and input

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `show`, `cursor` | Cursor lock, visibility and selected shape. |

- [`image\gpu\sapp_set_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L64875)
- [`image\gpu\sapp_show_keyboard`](../../docs/core_catalog/bindings/image.lm2#L62764)
- [`image\gpu\sapp_show_mouse`](../../docs/core_catalog/bindings/image.lm2#L62769)

<a id="family-context-properties"></a>
### Window settings and capabilities

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `icon_desc` | Application/window settings, property object and window-icon description. |

- [`image\gpu\sapp_set_icon`](../../docs/core_catalog/bindings/image.lm2#L65548)
- [`image\gpu\sapp_userdata`](../../docs/core_catalog/bindings/image.lm2#L64232)
- [`image\gpu\sapp_width`](../../docs/core_catalog/bindings/image.lm2#L64237)
- [`image\gpu\sapp_widthf`](../../docs/core_catalog/bindings/image.lm2#L64242)

<a id="family-context-environment"></a>
### Application backend and environment

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `argc`, `argv` | Command-line argument count and string array used to initialize application arguments. |

- [`image\gpu\sg_mtl_device`](../../docs/core_catalog/bindings/image.lm2#L64437)
- [`image\gpu\sglue_environment`](../../docs/core_catalog/bindings/image.lm2#L64652)
- [`image\gpu\sokol_main`](../../docs/core_catalog/bindings/image.lm2#L63587)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
