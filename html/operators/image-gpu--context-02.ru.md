# Устройства, контексты и поверхности — 2

Устройства, контексты и поверхности — библиотека Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Окно приложения, ввод, графика и загрузка ресурсов. |

<a id="purpose-context"></a>
## Устройства, контексты и поверхности

Эти методы обращаются к уже созданному окну приложения: меняют заголовок, значок и режим показа, управляют курсором и экранной клавиатурой, сообщают размеры и нативные дескрипторы.

Например, измените заголовок через sapp_set_window_title, затем переключите полноэкранный режим через sapp_toggle_fullscreen. Фактические размеры после переключения доступны через sapp_width и sapp_height.

<a id="family-context-present"></a>
### Поверхности и показ кадра

- `image\gpu\sapp_set_window_title`
- `image\gpu\sapp_toggle_fullscreen`
- `image\gpu\sapp_x11_get_window`
- `image\gpu\sglue_swapchain`

<a id="family-context-binding"></a>
### Текущий контекст и нативные дескрипторы

- `image\gpu\sapp_unbind_mouse_cursor_image`
- `image\gpu\sapp_win32_get_hwnd`
- `image\gpu\sapp_x11_get_display`
- `image\gpu\sg_d3d11_device`
- `image\gpu\sg_d3d11_device_context`
- `image\gpu\sg_wgpu_device`

<a id="family-context-input"></a>
### Курсор и ввод

- `image\gpu\sapp_set_mouse_cursor`
- `image\gpu\sapp_show_keyboard`
- `image\gpu\sapp_show_mouse`

<a id="family-context-properties"></a>
### Параметры окна и возможности

- `image\gpu\sapp_set_icon`
- `image\gpu\sapp_userdata`
- `image\gpu\sapp_width`
- `image\gpu\sapp_widthf`

<a id="family-context-environment"></a>
### Backend и окружение приложения

- `image\gpu\sg_mtl_device`
- `image\gpu\sglue_environment`
- `image\gpu\sokol_main`

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
