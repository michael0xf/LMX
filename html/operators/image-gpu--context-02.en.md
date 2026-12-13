# Devices, contexts and surfaces — 2

Devices, contexts and surfaces — the Sokol library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54962) | Application windows, input, graphics and resource loading. |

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

- [`image\gpu\sapp_set_window_title`](../../docs/core_catalog/bindings/image.lm2#L55052)

  set the window title (only on desktop platforms)

  **Call shape [`sapp_set_window_title`](../../docs/core_catalog/bindings/image.lm2#L55052):**

  ```lm2
  image\gpu\sokol\sapp_set_window_title(input_str)
  ```

  **Implementation in header:** [sokol_app.h:14932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14932) · [LMX adapter: image.lm2:55041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55041)

  Source: [sokol_app.h:2269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2269) · [LMX adapter: image.lm2:55041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55041) · [sokol_app.h:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2270) · [LMX adapter: image.lm2:55041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55041)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a16182cb1264fa3c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2270 (sokol: sapp_set_window_title)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2270) · [LMX adapter: image.lm2:55041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55041)

- [`image\gpu\sapp_toggle_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L57140)

  toggle fullscreen mode

  **Call shape [`sapp_toggle_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L57140):**

  ```lm2
  image\gpu\sokol\sapp_toggle_fullscreen()
  ```

  **Implementation in header:** [sokol_app.h:14757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14757) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  Source: [sokol_app.h:2229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2229) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111) · [sokol_app.h:2230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2230) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5cad4510bc023e6b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2230 (sokol: sapp_toggle_fullscreen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2230) · [LMX adapter: image.lm2:57111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57111)

- [`image\gpu\sapp_x11_get_window`](../../docs/core_catalog/bindings/image.lm2#L56582)

  X11: get Window

  **Call shape [`sapp_x11_get_window`](../../docs/core_catalog/bindings/image.lm2#L56582):**

  ```lm2
  image\gpu\sokol\sapp_x11_get_window()
  ```

  <a id="worked-capi_e2b0c3a3732168e4"></a>
  **LMX example · `sapp_x11_get_window`**

  Save the address returned by `sapp_x11_get_window` and check it before accessing the data.

  ```lm2
  const: @: address := image\gpu\sokol\sapp_x11_get_window()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [sokol_app.h:15205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15205) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

  Source: [sokol_app.h:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2311) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_app.h:2312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2312) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e2b0c3a3732168e4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2312 (sokol: sapp_x11_get_window)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2312) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

- [`image\gpu\sglue_swapchain`](../../docs/core_catalog/bindings/image.lm2#L57057)

  **Call shape [`sglue_swapchain`](../../docs/core_catalog/bindings/image.lm2#L57057):**

  ```lm2
  image\gpu\sokol\sglue_swapchain()
  ```

  **Implementation in header:** [sokol_glue.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=en#line-178) · [LMX adapter: image.lm2:57052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57052)

  Source: [sokol_glue.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=en#line-107) · [LMX adapter: image.lm2:57052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57052)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fb0c132190f9fbc9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

<a id="family-context-binding"></a>
### Current contexts and native handles

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `cursor` | Cursor, native function/object name or path; property queries take a selector and output storage, and lists include capacity/count. |

- [`image\gpu\sapp_unbind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L57897)

  restore the sapp_mouse_cursor enum entry to it's default system appearance

  **Call shape [`sapp_unbind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L57897):**

  ```lm2
  image\gpu\sokol\sapp_unbind_mouse_cursor_image(input_cursor)
  ```

  **Implementation in header:** [sokol_app.h:14856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14856) · [LMX adapter: image.lm2:57886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57886)

  Source: [sokol_app.h:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2245) · [LMX adapter: image.lm2:57886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57886) · [sokol_app.h:2246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2246) · [LMX adapter: image.lm2:57886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57886)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f22c39375ce23287).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2246 (sokol: sapp_unbind_mouse_cursor_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2246) · [LMX adapter: image.lm2:57886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57886)

- [`image\gpu\sapp_win32_get_hwnd`](../../docs/core_catalog/bindings/image.lm2#L56570)

  Win32: get the HWND window handle

  **Call shape [`sapp_win32_get_hwnd`](../../docs/core_catalog/bindings/image.lm2#L56570):**

  ```lm2
  image\gpu\sokol\sapp_win32_get_hwnd()
  ```

  <a id="worked-capi_25d842952495a37f"></a>
  **LMX example · `sapp_win32_get_hwnd`**

  Save the address returned by `sapp_win32_get_hwnd` and check it before accessing the data.

  ```lm2
  const: @: address := image\gpu\sokol\sapp_win32_get_hwnd()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [sokol_app.h:15170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15170) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

  Source: [sokol_app.h:2301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2301) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_app.h:2302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2302) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_25d842952495a37f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2302 (sokol: sapp_win32_get_hwnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2302) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

- [`image\gpu\sapp_x11_get_display`](../../docs/core_catalog/bindings/image.lm2#L56576)

  X11: get Display

  **Call shape [`sapp_x11_get_display`](../../docs/core_catalog/bindings/image.lm2#L56576):**

  ```lm2
  image\gpu\sokol\sapp_x11_get_display()
  ```

  **Implementation in header:** [sokol_app.h:15213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15213) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

  Source: [sokol_app.h:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2313) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_app.h:2314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2314) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d19225752bc91e1d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2314 (sokol: sapp_x11_get_display)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2314) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

- [`image\gpu\sg_d3d11_device`](../../docs/core_catalog/bindings/image.lm2#L56588)

  D3D11: return ID3D11Device

  **Call shape [`sg_d3d11_device`](../../docs/core_catalog/bindings/image.lm2#L56588):**

  ```lm2
  image\gpu\sokol\sg_d3d11_device()
  ```

  **Implementation in header:** [sokol_gfx.h:30548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30548) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

  Source: [sokol_gfx.h:6546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6546) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_gfx.h:6547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6547) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6327a15c0ca548e6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6547 (sokol: sg_d3d11_device)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6547) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

- [`image\gpu\sg_d3d11_device_context`](../../docs/core_catalog/bindings/image.lm2#L56594)

  D3D11: return ID3D11DeviceContext

  **Call shape [`sg_d3d11_device_context`](../../docs/core_catalog/bindings/image.lm2#L56594):**

  ```lm2
  image\gpu\sokol\sg_d3d11_device_context()
  ```

  **Implementation in header:** [sokol_gfx.h:30556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30556) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

  Source: [sokol_gfx.h:6548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6548) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_gfx.h:6549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6549) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ff2fbfe62da9a483).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6549 (sokol: sg_d3d11_device_context)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6549) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

- [`image\gpu\sg_wgpu_device`](../../docs/core_catalog/bindings/image.lm2#L56636)

  WebGPU: return WGPUDevice object

  **Call shape [`sg_wgpu_device`](../../docs/core_catalog/bindings/image.lm2#L56636):**

  ```lm2
  image\gpu\sokol\sg_wgpu_device()
  ```

  **Implementation in header:** [sokol_gfx.h:30810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30810) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

  Source: [sokol_gfx.h:6582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6582) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_gfx.h:6583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6583) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_02db78be69e2179a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6583 (sokol: sg_wgpu_device)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6583) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

<a id="family-context-input"></a>
### Cursor and input

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `show`, `cursor` | Cursor lock, visibility and selected shape. |

- [`image\gpu\sapp_set_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L57891)

  set mouse cursor type

  **Call shape [`sapp_set_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L57891):**

  ```lm2
  image\gpu\sokol\sapp_set_mouse_cursor(input_cursor)
  ```

  **Implementation in header:** [sokol_app.h:14812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14812) · [LMX adapter: image.lm2:57886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57886)

  Source: [sokol_app.h:2239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2239) · [LMX adapter: image.lm2:57886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57886) · [sokol_app.h:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2240) · [LMX adapter: image.lm2:57886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57886)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4f9a788a55e2a66d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2240 (sokol: sapp_set_mouse_cursor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2240) · [LMX adapter: image.lm2:57886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57886)

- [`image\gpu\sapp_show_keyboard`](../../docs/core_catalog/bindings/image.lm2#L56503)

  show or hide the mobile device onscreen keyboard

  **Call shape [`sapp_show_keyboard`](../../docs/core_catalog/bindings/image.lm2#L56503):**

  ```lm2
  image\gpu\sokol\sapp_show_keyboard(input_show)
  ```

  **Implementation in header:** [sokol_app.h:14739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14739) · [LMX adapter: image.lm2:56498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56498)

  Source: [sokol_app.h:2223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2223) · [LMX adapter: image.lm2:56498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56498) · [sokol_app.h:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2224) · [LMX adapter: image.lm2:56498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56498)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_466f09151d4ab72e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2224 (sokol: sapp_show_keyboard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2224) · [LMX adapter: image.lm2:56498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56498)

- [`image\gpu\sapp_show_mouse`](../../docs/core_catalog/bindings/image.lm2#L56509)

  show or hide the mouse cursor

  **Call shape [`sapp_show_mouse`](../../docs/core_catalog/bindings/image.lm2#L56509):**

  ```lm2
  image\gpu\sokol\sapp_show_mouse(input_show)
  ```

  <a id="worked-capi_84398679bc19841f"></a>
  **LMX example · `sapp_show_mouse`**

  Count calls to `sapp_show_mouse` while processing the next item.

  ```lm2
  if: hasItem
      image\gpu\sokol\sapp_show_mouse(show)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [sokol_app.h:14784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14784) · [LMX adapter: image.lm2:56498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56498)

  Source: [sokol_app.h:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2231) · [LMX adapter: image.lm2:56498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56498) · [sokol_app.h:2232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2232) · [LMX adapter: image.lm2:56498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56498)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_84398679bc19841f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2232 (sokol: sapp_show_mouse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2232) · [LMX adapter: image.lm2:56498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56498)

<a id="family-context-properties"></a>
### Window settings and capabilities

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `icon_desc` | Application/window settings, property object and window-icon description. |

- [`image\gpu\sapp_set_icon`](../../docs/core_catalog/bindings/image.lm2#L57384)

  set the window icon (only on Windows and Linux)

  **Call shape [`sapp_set_icon`](../../docs/core_catalog/bindings/image.lm2#L57384):**

  ```lm2
  image\gpu\sokol\sapp_set_icon(input_icon_desc)
  ```

  **Implementation in header:** [sokol_app.h:14944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14944) · [LMX adapter: image.lm2:57379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57379)

  Source: [sokol_app.h:2271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2271) · [LMX adapter: image.lm2:57379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57379) · [sokol_app.h:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2272) · [LMX adapter: image.lm2:57379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57379)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_64fc134a29f79b1f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2272 (sokol: sapp_set_icon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2272) · [LMX adapter: image.lm2:57379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-57379)

- [`image\gpu\sapp_userdata`](../../docs/core_catalog/bindings/image.lm2#L56828)

  return the userdata pointer optionally provided in sapp_desc

  **Call shape [`sapp_userdata`](../../docs/core_catalog/bindings/image.lm2#L56828):**

  ```lm2
  image\gpu\sokol\sapp_userdata()
  ```

  **Implementation in header:** [sokol_app.h:14583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14583) · [LMX adapter: image.lm2:56822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56822)

  Source: [sokol_app.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2247) · [LMX adapter: image.lm2:56822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56822) · [sokol_app.h:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2248) · [LMX adapter: image.lm2:56822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56822)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_57f4d59185203e75).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2248 (sokol: sapp_userdata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2248) · [LMX adapter: image.lm2:56822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56822)

- [`image\gpu\sapp_width`](../../docs/core_catalog/bindings/image.lm2#L56723)

  returns the current framebuffer width in pixels

  **Call shape [`sapp_width`](../../docs/core_catalog/bindings/image.lm2#L56723):**

  ```lm2
  image\gpu\sokol\sapp_width()
  ```

  **Implementation in header:** [sokol_app.h:14616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14616) · [LMX adapter: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

  Source: [sokol_app.h:2205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2205) · [LMX adapter: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687) · [sokol_app.h:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2206) · [LMX adapter: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_02bac28d5695febe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2206 (sokol: sapp_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2206) · [LMX adapter: image.lm2:56687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56687)

- [`image\gpu\sapp_widthf`](../../docs/core_catalog/bindings/image.lm2#L56684)

  same as sapp_width(), but returns float

  **Call shape [`sapp_widthf`](../../docs/core_catalog/bindings/image.lm2#L56684):**

  ```lm2
  image\gpu\sokol\sapp_widthf()
  ```

  <a id="worked-capi_f96bdd372983d3d9"></a>
  **LMX example · `sapp_widthf`**

  Measure how far the result of `sapp_widthf` lies from `reference`.

  ```lm2
  float: observed := image\gpu\sokol\sapp_widthf(), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [sokol_app.h:14620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14620) · [LMX adapter: image.lm2:56666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56666)

  Source: [sokol_app.h:2207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2207) · [LMX adapter: image.lm2:56666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56666) · [sokol_app.h:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2208) · [LMX adapter: image.lm2:56666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56666)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f96bdd372983d3d9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2208 (sokol: sapp_widthf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2208) · [LMX adapter: image.lm2:56666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56666)

<a id="family-context-environment"></a>
### Application backend and environment

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `argc`, `argv` | Command-line argument count and string array used to initialize application arguments. |

- [`image\gpu\sg_mtl_device`](../../docs/core_catalog/bindings/image.lm2#L56612)

  Metal: return __bridge-casted MTLDevice

  **Call shape [`sg_mtl_device`](../../docs/core_catalog/bindings/image.lm2#L56612):**

  ```lm2
  image\gpu\sokol\sg_mtl_device()
  ```

  **Implementation in header:** [sokol_gfx.h:30660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30660) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

  Source: [sokol_gfx.h:6563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6563) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522) · [sokol_gfx.h:6564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6564) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e6ce67faa7eef5dc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_gfx.h:6564 (sokol: sg_mtl_device)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6564) · [LMX adapter: image.lm2:56522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56522)

- [`image\gpu\sglue_environment`](../../docs/core_catalog/bindings/image.lm2#L56985)

  **Call shape [`sglue_environment`](../../docs/core_catalog/bindings/image.lm2#L56985):**

  ```lm2
  image\gpu\sokol\sglue_environment()
  ```

  **Implementation in header:** [sokol_glue.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=en#line-159) · [LMX adapter: image.lm2:56980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56980)

  Source: [sokol_glue.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=en#line-106) · [LMX adapter: image.lm2:56980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56980)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9220661c6864dfa0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [Repository: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sokol_main`](../../docs/core_catalog/bindings/image.lm2#L55870)

  this is just a stub so the linker doesn't complain

  **Call shape [`sokol_main`](../../docs/core_catalog/bindings/image.lm2#L55870):**

  ```lm2
  image\gpu\sokol\sokol_main(input_argc input_argv)
  ```

  <a id="worked-capi_88f4db49a709e7eb"></a>
  **LMX example · `sokol_main`**

  Collect the inputs of `sokol_main` in one method description.

  ```lm2
  ReadSokolMain:
      int: argc
      @[]@char: argv
      return: image\gpu\sokol\sapp_desc
      run:
          return: image\gpu\sokol\sokol_main(argc argv)
  ```

  Calling `run` yields a `sapp_desc` value that another method of the same input type can receive.

  **Implementation in header:** [sokol_app.h:14566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14566) · [LMX adapter: image.lm2:55862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55862)

  Source: [sokol_app.h:14565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14565) · [LMX adapter: image.lm2:55862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55862) · [sokol_app.h:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2196) · [LMX adapter: image.lm2:55862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55862)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_88f4db49a709e7eb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Graphics pipeline](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Wikipedia: Computer graphics](https://en.wikipedia.org/wiki/Computer_graphics) · [C source: sokol_app.h:2196 (sokol: sokol_main)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2196) · [LMX adapter: image.lm2:55862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55862)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
