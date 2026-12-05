# Devices, contexts and surfaces — 2

Devices, contexts and surfaces — the Sokol library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Application windows, input, graphics and resource loading. |

<a id="purpose-context"></a>
## Devices, contexts and surfaces

These methods operate on an existing application window: title, icon and display mode, cursor and on-screen keyboard, dimensions and native handles.

For example, change the title with sapp_set_window_title, then toggle full-screen mode with sapp_toggle_fullscreen. Read the resulting dimensions through sapp_width and sapp_height.

<a id="family-context-present"></a>
### Surfaces and presentation

- `image\gpu\sapp_set_window_title`
- `image\gpu\sapp_toggle_fullscreen`
- `image\gpu\sapp_x11_get_window`
- `image\gpu\sglue_swapchain`

<a id="family-context-binding"></a>
### Current contexts and native handles

- `image\gpu\sapp_unbind_mouse_cursor_image`
- `image\gpu\sapp_win32_get_hwnd`
- `image\gpu\sapp_x11_get_display`
- `image\gpu\sg_d3d11_device`
- `image\gpu\sg_d3d11_device_context`
- `image\gpu\sg_wgpu_device`

<a id="family-context-input"></a>
### Cursor and input

- `image\gpu\sapp_set_mouse_cursor`
- `image\gpu\sapp_show_keyboard`
- `image\gpu\sapp_show_mouse`

<a id="family-context-properties"></a>
### Window settings and capabilities

- `image\gpu\sapp_set_icon`
- `image\gpu\sapp_userdata`
- `image\gpu\sapp_width`
- `image\gpu\sapp_widthf`

<a id="family-context-environment"></a>
### Application backend and environment

- `image\gpu\sg_mtl_device`
- `image\gpu\sglue_environment`
- `image\gpu\sokol_main`

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
