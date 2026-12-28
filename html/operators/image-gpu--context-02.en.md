# Devices, contexts and surfaces — 2

Devices, contexts and surfaces — the Sokol library.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image.gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_sokol.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54035) | Application windows, input, graphics and resource loading. |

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

- [`image.gpu\sapp_set_window_title`](../../docs/core_catalog/bindings/image.lm2#L54126)

  set the window title (only on desktop platforms)

  **Call shape [`sapp_set_window_title`](../../docs/core_catalog/bindings/image.lm2#L54126):**

  ```lm2
  image.gpu\sokol\sapp_set_window_title(input_str)
  ```

  **Implementation in header:** [sokol_app.h:14932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14932) · [LMX adapter: image.lm2:54115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54115)

  Source: [sokol_app.h:2269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2269) · [LMX adapter: image.lm2:54115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54115) · [sokol_app.h:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2270) · [LMX adapter: image.lm2:54115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54115)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_a16182cb1264fa3c).

  <a id="reading-method-capi_a16182cb1264fa3c"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sapp_toggle_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L56214)

  toggle fullscreen mode

  **Call shape [`sapp_toggle_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L56214):**

  ```lm2
  image.gpu\sokol\sapp_toggle_fullscreen()
  ```

  **Implementation in header:** [sokol_app.h:14757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14757) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  Source: [sokol_app.h:2229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2229) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185) · [sokol_app.h:2230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2230) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_5cad4510bc023e6b).

  <a id="reading-method-capi_5cad4510bc023e6b"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sapp_x11_get_window`](../../docs/core_catalog/bindings/image.lm2#L55656)

  X11: get Window

  **Call shape [`sapp_x11_get_window`](../../docs/core_catalog/bindings/image.lm2#L55656):**

  ```lm2
  image.gpu\sokol\sapp_x11_get_window()
  ```

  <a id="worked-capi_e2b0c3a3732168e4"></a>
  **LMX example · `sapp_x11_get_window`**

  Save the address returned by `sapp_x11_get_window` and check it before accessing the data.

  ```lm2
  const: address :@ image.gpu\sokol\sapp_x11_get_window()
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [sokol_app.h:15205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15205) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  Source: [sokol_app.h:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2311) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596) · [sokol_app.h:2312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2312) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e2b0c3a3732168e4).

  <a id="reading-method-capi_e2b0c3a3732168e4"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sglue_swapchain`](../../docs/core_catalog/bindings/image.lm2#L56131)

  **Call shape [`sglue_swapchain`](../../docs/core_catalog/bindings/image.lm2#L56131):**

  ```lm2
  image.gpu\sokol\sglue_swapchain()
  ```

  **Implementation in header:** [sokol_glue.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=en#line-178) · [LMX adapter: image.lm2:56126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56126)

  Source: [sokol_glue.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=en#line-107) · [LMX adapter: image.lm2:56126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56126)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_fb0c132190f9fbc9).

  <a id="reading-method-capi_fb0c132190f9fbc9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-context-binding"></a>
### Current contexts and native handles

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `cursor` | Cursor, native function/object name or path; property queries take a selector and output storage, and lists include capacity/count. |

- [`image.gpu\sapp_unbind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L56899)

  restore the sapp_mouse_cursor enum entry to it's default system appearance

  **Call shape [`sapp_unbind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L56899):**

  ```lm2
  image.gpu\sokol\sapp_unbind_mouse_cursor_image(input_cursor)
  ```

  **Implementation in header:** [sokol_app.h:14856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14856) · [LMX adapter: image.lm2:56888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56888)

  Source: [sokol_app.h:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2245) · [LMX adapter: image.lm2:56888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56888) · [sokol_app.h:2246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2246) · [LMX adapter: image.lm2:56888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56888)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f22c39375ce23287).

  <a id="reading-method-capi_f22c39375ce23287"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sapp_win32_get_hwnd`](../../docs/core_catalog/bindings/image.lm2#L55644)

  Win32: get the HWND window handle

  **Call shape [`sapp_win32_get_hwnd`](../../docs/core_catalog/bindings/image.lm2#L55644):**

  ```lm2
  image.gpu\sokol\sapp_win32_get_hwnd()
  ```

  <a id="worked-capi_25d842952495a37f"></a>
  **LMX example · `sapp_win32_get_hwnd`**

  Save the address returned by `sapp_win32_get_hwnd` and check it before accessing the data.

  ```lm2
  const: address :@ image.gpu\sokol\sapp_win32_get_hwnd()
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [sokol_app.h:15170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15170) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  Source: [sokol_app.h:2301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2301) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596) · [sokol_app.h:2302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2302) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_25d842952495a37f).

  <a id="reading-method-capi_25d842952495a37f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sapp_x11_get_display`](../../docs/core_catalog/bindings/image.lm2#L55650)

  X11: get Display

  **Call shape [`sapp_x11_get_display`](../../docs/core_catalog/bindings/image.lm2#L55650):**

  ```lm2
  image.gpu\sokol\sapp_x11_get_display()
  ```

  **Implementation in header:** [sokol_app.h:15213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-15213) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  Source: [sokol_app.h:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2313) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596) · [sokol_app.h:2314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2314) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_d19225752bc91e1d).

  <a id="reading-method-capi_d19225752bc91e1d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_d3d11_device`](../../docs/core_catalog/bindings/image.lm2#L55662)

  D3D11: return ID3D11Device

  **Call shape [`sg_d3d11_device`](../../docs/core_catalog/bindings/image.lm2#L55662):**

  ```lm2
  image.gpu\sokol\sg_d3d11_device()
  ```

  **Implementation in header:** [sokol_gfx.h:30548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30548) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  Source: [sokol_gfx.h:6546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6546) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596) · [sokol_gfx.h:6547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6547) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_6327a15c0ca548e6).

  <a id="reading-method-capi_6327a15c0ca548e6"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_d3d11_device_context`](../../docs/core_catalog/bindings/image.lm2#L55668)

  D3D11: return ID3D11DeviceContext

  **Call shape [`sg_d3d11_device_context`](../../docs/core_catalog/bindings/image.lm2#L55668):**

  ```lm2
  image.gpu\sokol\sg_d3d11_device_context()
  ```

  **Implementation in header:** [sokol_gfx.h:30556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30556) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  Source: [sokol_gfx.h:6548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6548) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596) · [sokol_gfx.h:6549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6549) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_ff2fbfe62da9a483).

  <a id="reading-method-capi_ff2fbfe62da9a483"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sg_wgpu_device`](../../docs/core_catalog/bindings/image.lm2#L55710)

  WebGPU: return WGPUDevice object

  **Call shape [`sg_wgpu_device`](../../docs/core_catalog/bindings/image.lm2#L55710):**

  ```lm2
  image.gpu\sokol\sg_wgpu_device()
  ```

  **Implementation in header:** [sokol_gfx.h:30810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30810) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  Source: [sokol_gfx.h:6582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6582) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596) · [sokol_gfx.h:6583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6583) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_02db78be69e2179a).

  <a id="reading-method-capi_02db78be69e2179a"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-context-input"></a>
### Cursor and input

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `show`, `cursor` | Cursor lock, visibility and selected shape. |

- [`image.gpu\sapp_set_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L56893)

  set mouse cursor type

  **Call shape [`sapp_set_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L56893):**

  ```lm2
  image.gpu\sokol\sapp_set_mouse_cursor(input_cursor)
  ```

  **Implementation in header:** [sokol_app.h:14812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14812) · [LMX adapter: image.lm2:56888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56888)

  Source: [sokol_app.h:2239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2239) · [LMX adapter: image.lm2:56888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56888) · [sokol_app.h:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2240) · [LMX adapter: image.lm2:56888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56888)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_4f9a788a55e2a66d).

  <a id="reading-method-capi_4f9a788a55e2a66d"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sapp_show_keyboard`](../../docs/core_catalog/bindings/image.lm2#L55577)

  show or hide the mobile device onscreen keyboard

  **Call shape [`sapp_show_keyboard`](../../docs/core_catalog/bindings/image.lm2#L55577):**

  ```lm2
  image.gpu\sokol\sapp_show_keyboard(input_show)
  ```

  **Implementation in header:** [sokol_app.h:14739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14739) · [LMX adapter: image.lm2:55572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55572)

  Source: [sokol_app.h:2223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2223) · [LMX adapter: image.lm2:55572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55572) · [sokol_app.h:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2224) · [LMX adapter: image.lm2:55572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55572)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_466f09151d4ab72e).

  <a id="reading-method-capi_466f09151d4ab72e"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sapp_show_mouse`](../../docs/core_catalog/bindings/image.lm2#L55583)

  show or hide the mouse cursor

  **Call shape [`sapp_show_mouse`](../../docs/core_catalog/bindings/image.lm2#L55583):**

  ```lm2
  image.gpu\sokol\sapp_show_mouse(input_show)
  ```

  <a id="worked-capi_84398679bc19841f"></a>
  **LMX example · `sapp_show_mouse`**

  Count calls to `sapp_show_mouse` while processing the next item.

  ```lm2
  if: hasItem
      image.gpu\sokol\sapp_show_mouse(show)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [sokol_app.h:14784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14784) · [LMX adapter: image.lm2:55572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55572)

  Source: [sokol_app.h:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2231) · [LMX adapter: image.lm2:55572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55572) · [sokol_app.h:2232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2232) · [LMX adapter: image.lm2:55572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55572)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_84398679bc19841f).

  <a id="reading-method-capi_84398679bc19841f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-context-properties"></a>
### Window settings and capabilities

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `icon_desc` | Application/window settings, property object and window-icon description. |

- [`image.gpu\sapp_set_icon`](../../docs/core_catalog/bindings/image.lm2#L56458)

  set the window icon (only on Windows and Linux)

  **Call shape [`sapp_set_icon`](../../docs/core_catalog/bindings/image.lm2#L56458):**

  ```lm2
  image.gpu\sokol\sapp_set_icon(input_icon_desc)
  ```

  **Implementation in header:** [sokol_app.h:14944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14944) · [LMX adapter: image.lm2:56453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56453)

  Source: [sokol_app.h:2271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2271) · [LMX adapter: image.lm2:56453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56453) · [sokol_app.h:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2272) · [LMX adapter: image.lm2:56453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56453)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_64fc134a29f79b1f).

  <a id="reading-method-capi_64fc134a29f79b1f"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sapp_userdata`](../../docs/core_catalog/bindings/image.lm2#L55902)

  return the userdata pointer optionally provided in sapp_desc

  **Call shape [`sapp_userdata`](../../docs/core_catalog/bindings/image.lm2#L55902):**

  ```lm2
  image.gpu\sokol\sapp_userdata()
  ```

  **Implementation in header:** [sokol_app.h:14583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14583) · [LMX adapter: image.lm2:55896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55896)

  Source: [sokol_app.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2247) · [LMX adapter: image.lm2:55896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55896) · [sokol_app.h:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2248) · [LMX adapter: image.lm2:55896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55896)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_57f4d59185203e75).

  <a id="reading-method-capi_57f4d59185203e75"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sapp_width`](../../docs/core_catalog/bindings/image.lm2#L55797)

  returns the current framebuffer width in pixels

  **Call shape [`sapp_width`](../../docs/core_catalog/bindings/image.lm2#L55797):**

  ```lm2
  image.gpu\sokol\sapp_width()
  ```

  **Implementation in header:** [sokol_app.h:14616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14616) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55761)

  Source: [sokol_app.h:2205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2205) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55761) · [sokol_app.h:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2206) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55761)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_02bac28d5695febe).

  <a id="reading-method-capi_02bac28d5695febe"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sapp_widthf`](../../docs/core_catalog/bindings/image.lm2#L55758)

  same as sapp_width(), but returns float

  **Call shape [`sapp_widthf`](../../docs/core_catalog/bindings/image.lm2#L55758):**

  ```lm2
  image.gpu\sokol\sapp_widthf()
  ```

  <a id="worked-capi_f96bdd372983d3d9"></a>
  **LMX example · `sapp_widthf`**

  Measure how far the result of `sapp_widthf` lies from `reference`.

  ```lm2
  float:
      observed := image.gpu\sokol\sapp_widthf(), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [sokol_app.h:14620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14620) · [LMX adapter: image.lm2:55740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55740)

  Source: [sokol_app.h:2207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2207) · [LMX adapter: image.lm2:55740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55740) · [sokol_app.h:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2208) · [LMX adapter: image.lm2:55740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55740)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_f96bdd372983d3d9).

  <a id="reading-method-capi_f96bdd372983d3d9"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

<a id="family-context-environment"></a>
### Application backend and environment

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `argc`, `argv` | Command-line argument count and string array used to initialize application arguments. |

- [`image.gpu\sg_mtl_device`](../../docs/core_catalog/bindings/image.lm2#L55686)

  Metal: return __bridge-casted MTLDevice

  **Call shape [`sg_mtl_device`](../../docs/core_catalog/bindings/image.lm2#L55686):**

  ```lm2
  image.gpu\sokol\sg_mtl_device()
  ```

  **Implementation in header:** [sokol_gfx.h:30660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-30660) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  Source: [sokol_gfx.h:6563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6563) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596) · [sokol_gfx.h:6564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=en#line-6564) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-55596)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_e6ce67faa7eef5dc).

  <a id="reading-method-capi_e6ce67faa7eef5dc"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sglue_environment`](../../docs/core_catalog/bindings/image.lm2#L56059)

  **Call shape [`sglue_environment`](../../docs/core_catalog/bindings/image.lm2#L56059):**

  ```lm2
  image.gpu\sokol\sglue_environment()
  ```

  **Implementation in header:** [sokol_glue.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=en#line-159) · [LMX adapter: image.lm2:56054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56054)

  Source: [sokol_glue.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_glue.h&lang=en#line-106) · [LMX adapter: image.lm2:56054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-56054)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_9220661c6864dfa0).

  <a id="reading-method-capi_9220661c6864dfa0"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

- [`image.gpu\sokol_main`](../../docs/core_catalog/bindings/image.lm2#L54944)

  this is just a stub so the linker doesn't complain

  **Call shape [`sokol_main`](../../docs/core_catalog/bindings/image.lm2#L54944):**

  ```lm2
  image.gpu\sokol\sokol_main(input_argc input_argv)
  ```

  <a id="worked-capi_88f4db49a709e7eb"></a>
  **LMX example · `sokol_main`**

  Collect the inputs of `sokol_main` in one method description.

  ```lm2
  ReadSokolMain:
      argc :int
      argv :@[]@char
      return: image.gpu\sokol\sapp_desc
      run:
          return: image.gpu\sokol\sokol_main(argc argv)
  ```

  Calling `run` yields a `sapp_desc` value that another method of the same input type can receive.

  **Implementation in header:** [sokol_app.h:14566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14566) · [LMX adapter: image.lm2:54936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54936)

  Source: [sokol_app.h:14565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-14565) · [LMX adapter: image.lm2:54936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54936) · [sokol_app.h:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=en#line-2196) · [LMX adapter: image.lm2:54936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-54936)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_sokol.md#method-capi_88f4db49a709e7eb).

  <a id="reading-method-capi_88f4db49a709e7eb"></a>

  [Explore: How geometry moves through a graphics pipeline to the screen](../read.html?doc=html/reading/graphics-pipeline.en.md&lang=en)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
