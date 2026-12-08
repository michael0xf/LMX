# Devices, contexts and surfaces — 2

Devices, contexts and surfaces — the Sokol library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L56595) | Application windows, input, graphics and resource loading. |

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

- [`image\gpu\sapp_set_window_title`](../../docs/core_catalog/bindings/image.lm2#L56687)

  set the window title (only on desktop platforms)

  **Call shape [`sapp_set_window_title`](../../docs/core_catalog/bindings/image.lm2#L56687):**

  ```lm2
  image\gpu\sokol\sapp_set_window_title(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_app.h:14932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14932)

  Source: [sokol_app.h:2269](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2269) · [sokol_app.h:2270](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2270)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a16182cb1264fa3c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_set_window_title](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2270)

- [`image\gpu\sapp_toggle_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L59380)

  toggle fullscreen mode

  **Call shape [`sapp_toggle_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L59380):**

  ```lm2
  image\gpu\sokol\sapp_toggle_fullscreen()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_app.h:14757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14757)

  Source: [sokol_app.h:2229](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2229) · [sokol_app.h:2230](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2230)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5cad4510bc023e6b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_toggle_fullscreen](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2230)

- [`image\gpu\sapp_x11_get_window`](../../docs/core_catalog/bindings/image.lm2#L58822)

  X11: get Window

  **Call shape [`sapp_x11_get_window`](../../docs/core_catalog/bindings/image.lm2#L58822):**

  ```lm2
  image\gpu\sokol\sapp_x11_get_window()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_app.h:15205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15205)

  Source: [sokol_app.h:2311](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2311) · [sokol_app.h:2312](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2312)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e2b0c3a3732168e4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_x11_get_window](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2312)

- [`image\gpu\sglue_swapchain`](../../docs/core_catalog/bindings/image.lm2#L59297)

  **Call shape [`sglue_swapchain`](../../docs/core_catalog/bindings/image.lm2#L59297):**

  ```lm2
  image\gpu\sokol\sglue_swapchain()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_glue.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=en#line-178)

  Source: [sokol_glue.h:107](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_glue.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fb0c132190f9fbc9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

<a id="family-context-binding"></a>
### Current contexts and native handles

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `cursor` | Cursor, native function/object name or path; property queries take a selector and output storage, and lists include capacity/count. |

- [`image\gpu\sapp_unbind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L60085)

  restore the sapp_mouse_cursor enum entry to it's default system appearance

  **Call shape [`sapp_unbind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L60085):**

  ```lm2
  image\gpu\sokol\sapp_unbind_mouse_cursor_image(input_cursor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_app.h:14856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14856)

  Source: [sokol_app.h:2245](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2245) · [sokol_app.h:2246](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2246)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f22c39375ce23287).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_unbind_mouse_cursor_image](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2246)

- [`image\gpu\sapp_win32_get_hwnd`](../../docs/core_catalog/bindings/image.lm2#L58810)

  Win32: get the HWND window handle

  **Call shape [`sapp_win32_get_hwnd`](../../docs/core_catalog/bindings/image.lm2#L58810):**

  ```lm2
  image\gpu\sokol\sapp_win32_get_hwnd()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_app.h:15170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15170)

  Source: [sokol_app.h:2301](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2301) · [sokol_app.h:2302](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2302)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_25d842952495a37f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_win32_get_hwnd](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2302)

- [`image\gpu\sapp_x11_get_display`](../../docs/core_catalog/bindings/image.lm2#L58816)

  X11: get Display

  **Call shape [`sapp_x11_get_display`](../../docs/core_catalog/bindings/image.lm2#L58816):**

  ```lm2
  image\gpu\sokol\sapp_x11_get_display()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_app.h:15213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15213)

  Source: [sokol_app.h:2313](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2313) · [sokol_app.h:2314](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2314)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d19225752bc91e1d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_x11_get_display](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2314)

- [`image\gpu\sg_d3d11_device`](../../docs/core_catalog/bindings/image.lm2#L58828)

  D3D11: return ID3D11Device

  **Call shape [`sg_d3d11_device`](../../docs/core_catalog/bindings/image.lm2#L58828):**

  ```lm2
  image\gpu\sokol\sg_d3d11_device()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gfx.h:30548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30548)

  Source: [sokol_gfx.h:6546](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6546) · [sokol_gfx.h:6547](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6547)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6327a15c0ca548e6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_d3d11_device](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6547)

- [`image\gpu\sg_d3d11_device_context`](../../docs/core_catalog/bindings/image.lm2#L58834)

  D3D11: return ID3D11DeviceContext

  **Call shape [`sg_d3d11_device_context`](../../docs/core_catalog/bindings/image.lm2#L58834):**

  ```lm2
  image\gpu\sokol\sg_d3d11_device_context()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gfx.h:30556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30556)

  Source: [sokol_gfx.h:6548](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6548) · [sokol_gfx.h:6549](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ff2fbfe62da9a483).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_d3d11_device_context](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6549)

- [`image\gpu\sg_wgpu_device`](../../docs/core_catalog/bindings/image.lm2#L58876)

  WebGPU: return WGPUDevice object

  **Call shape [`sg_wgpu_device`](../../docs/core_catalog/bindings/image.lm2#L58876):**

  ```lm2
  image\gpu\sokol\sg_wgpu_device()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gfx.h:30810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30810)

  Source: [sokol_gfx.h:6582](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6582) · [sokol_gfx.h:6583](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6583)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_02db78be69e2179a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_wgpu_device](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6583)

<a id="family-context-input"></a>
### Cursor and input

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `show`, `cursor` | Cursor lock, visibility and selected shape. |

- [`image\gpu\sapp_set_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L60079)

  set mouse cursor type

  **Call shape [`sapp_set_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L60079):**

  ```lm2
  image\gpu\sokol\sapp_set_mouse_cursor(input_cursor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_app.h:14812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14812)

  Source: [sokol_app.h:2239](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2239) · [sokol_app.h:2240](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2240)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4f9a788a55e2a66d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_set_mouse_cursor](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2240)

- [`image\gpu\sapp_show_keyboard`](../../docs/core_catalog/bindings/image.lm2#L58743)

  show or hide the mobile device onscreen keyboard

  **Call shape [`sapp_show_keyboard`](../../docs/core_catalog/bindings/image.lm2#L58743):**

  ```lm2
  image\gpu\sokol\sapp_show_keyboard(input_show)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_app.h:14739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14739)

  Source: [sokol_app.h:2223](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2223) · [sokol_app.h:2224](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2224)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_466f09151d4ab72e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_show_keyboard](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2224)

- [`image\gpu\sapp_show_mouse`](../../docs/core_catalog/bindings/image.lm2#L58749)

  show or hide the mouse cursor

  **Call shape [`sapp_show_mouse`](../../docs/core_catalog/bindings/image.lm2#L58749):**

  ```lm2
  image\gpu\sokol\sapp_show_mouse(input_show)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_app.h:14784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14784)

  Source: [sokol_app.h:2231](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2231) · [sokol_app.h:2232](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2232)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_84398679bc19841f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_show_mouse](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2232)

<a id="family-context-properties"></a>
### Window settings and capabilities

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `icon_desc` | Application/window settings, property object and window-icon description. |

- [`image\gpu\sapp_set_icon`](../../docs/core_catalog/bindings/image.lm2#L59624)

  set the window icon (only on Windows and Linux)

  **Call shape [`sapp_set_icon`](../../docs/core_catalog/bindings/image.lm2#L59624):**

  ```lm2
  image\gpu\sokol\sapp_set_icon(input_icon_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_app.h:14944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14944)

  Source: [sokol_app.h:2271](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2271) · [sokol_app.h:2272](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2272)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_64fc134a29f79b1f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_set_icon](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2272)

- [`image\gpu\sapp_userdata`](../../docs/core_catalog/bindings/image.lm2#L59068)

  return the userdata pointer optionally provided in sapp_desc

  **Call shape [`sapp_userdata`](../../docs/core_catalog/bindings/image.lm2#L59068):**

  ```lm2
  image\gpu\sokol\sapp_userdata()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_app.h:14583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14583)

  Source: [sokol_app.h:2247](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2247) · [sokol_app.h:2248](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2248)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_57f4d59185203e75).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_userdata](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2248)

- [`image\gpu\sapp_width`](../../docs/core_catalog/bindings/image.lm2#L58963)

  returns the current framebuffer width in pixels

  **Call shape [`sapp_width`](../../docs/core_catalog/bindings/image.lm2#L58963):**

  ```lm2
  image\gpu\sokol\sapp_width()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_app.h:14616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14616)

  Source: [sokol_app.h:2205](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2205) · [sokol_app.h:2206](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2206)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_02bac28d5695febe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_width](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2206)

- [`image\gpu\sapp_widthf`](../../docs/core_catalog/bindings/image.lm2#L58924)

  same as sapp_width(), but returns float

  **Call shape [`sapp_widthf`](../../docs/core_catalog/bindings/image.lm2#L58924):**

  ```lm2
  image\gpu\sokol\sapp_widthf()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_app.h:14620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14620)

  Source: [sokol_app.h:2207](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2207) · [sokol_app.h:2208](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2208)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f96bdd372983d3d9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sapp_widthf](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2208)

<a id="family-context-environment"></a>
### Application backend and environment

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `argc`, `argv` | Command-line argument count and string array used to initialize application arguments. |

- [`image\gpu\sg_mtl_device`](../../docs/core_catalog/bindings/image.lm2#L58852)

  Metal: return __bridge-casted MTLDevice

  **Call shape [`sg_mtl_device`](../../docs/core_catalog/bindings/image.lm2#L58852):**

  ```lm2
  image\gpu\sokol\sg_mtl_device()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_gfx.h:30660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30660)

  Source: [sokol_gfx.h:6563](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6563) · [sokol_gfx.h:6564](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6564)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e6ce67faa7eef5dc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sg_mtl_device](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6564)

- [`image\gpu\sglue_environment`](../../docs/core_catalog/bindings/image.lm2#L59225)

  **Call shape [`sglue_environment`](../../docs/core_catalog/bindings/image.lm2#L59225):**

  ```lm2
  image\gpu\sokol\sglue_environment()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [sokol_glue.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=en#line-159)

  Source: [sokol_glue.h:106](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_glue.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9220661c6864dfa0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sokol_main`](../../docs/core_catalog/bindings/image.lm2#L58090)

  this is just a stub so the linker doesn't complain

  **Call shape [`sokol_main`](../../docs/core_catalog/bindings/image.lm2#L58090):**

  ```lm2
  image\gpu\sokol\sokol_main(input_argc input_argv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [sokol_app.h:14566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14566)

  Source: [sokol_app.h:14565](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L14565) · [sokol_app.h:2196](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2196)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_88f4db49a709e7eb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol: sokol_main](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_app.h#L2196)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
