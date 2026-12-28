# Drawing and draw lists

Drawing and draw lists — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui`.

Drawing builds commands for lines, shapes, text and images. A path can be accumulated point by point, then stroked or filled; clipping restricts output to the current region. Pass the completed command list to the renderer.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_microui.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L8) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_nuklear.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L899) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |

<a id="purpose-drawing"></a>
## Drawing and draw lists

### Filled shapes

Operations fill the specified shape with a selected color.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`list`), `arg1` (`b`), `arg1` (`ctx`) | The UI context, draw list or command buffer receiving shapes. |
| `rect`, `x`, `y`, `w`, `h`, `b`, `arg2` (`r`), `arg2` (`rect`), `arg2` (`b`), `arg3` (`b`), `bounds`, `arg1` (`r`), `pos`, `size`, `xywh`, `r` | A rectangle is specified by x/y and width/height, pos/size vectors, or four xywh values. Layout_space_rect_* converts bounds between local and screen coordinates. |
| `center`, `radius`, `a`, `c`, `x0`, `y0`, `x1`, `y1`, `x2`, `y2` | The circle center/radius or three triangle vertices. Coordinates are input values. |
| `points`, `count` (`points_count`), `point_count` | Input polygon vertices and their count; points contains nk_vec2 values or consecutive float x/y pairs. |
| `color`, `col`, `segs`, `arg4` (`color`), `arg5` (`aliasing`), `arg3` (`col`), `rounding`, `arg5` (`col`), `arg3` (`c`), `arg4` (`col`), `arg4` (`c`), `arg8` (`c`) | The fill color, corner radius, circle-segment count and anti-aliasing mode. |
| `arg1` (`in`), `arg1` (`i`), `arg2` (`id`), `down`, `i`, `id` | Recorded input, a mouse button and the state to test in rectangle hit queries. |
| `arg3` (`timer`), `arg4` (`delay`), `arg5` (`clicked`) | Hover queries read and update timer in seconds; delay is the required wait. Clicked records a press and resets on motion. |
| `result`, `pad_x`, `pad_y`, `arg5` (`direction`) | Triangle_from_direction writes three vertices to result using the given direction and padding inside r. |

- [`ui.mu_draw_box`](../../docs/core_catalog/bindings/ui.lm2#L466)

  **Call shape [`mu_draw_box`](../../docs/core_catalog/bindings/ui.lm2#L466):**

  ```lm2
  ui.microui\mu_draw_box(input_ctx input_rect input_color)
  ```

  **C implementation:** [microui.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-477)

  Source: [microui.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-251) · [LMX adapter: ui.lm2:458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-458) · [microui.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-251) · [LMX adapter: ui.lm2:458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-458)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_ccba02d05aeb0903).

  <a id="reading-method-capi_ccba02d05aeb0903"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.mu_draw_rect`](../../docs/core_catalog/bindings/ui.lm2#L473)

  **Call shape [`mu_draw_rect`](../../docs/core_catalog/bindings/ui.lm2#L473):**

  ```lm2
  ui.microui\mu_draw_rect(input_ctx input_rect input_color)
  ```

  **C implementation:** [microui.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-466)

  Source: [microui.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-250) · [LMX adapter: ui.lm2:458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-458) · [microui.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-250) · [LMX adapter: ui.lm2:458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-458)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_7f31eaa7dc8c1e50).

  <a id="reading-method-capi_7f31eaa7dc8c1e50"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.mu_rect`](../../docs/core_catalog/bindings/ui.lm2#L42)

  **Call shape [`mu_rect`](../../docs/core_catalog/bindings/ui.lm2#L42):**

  ```lm2
  ui.microui\mu_rect(input_x input_y input_w input_h)
  ```

  **C implementation:** [microui.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-83)

  Source: [microui.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-217) · [LMX adapter: ui.lm2:34](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-34) · [microui.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-217) · [LMX adapter: ui.lm2:34](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-34)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_6601e60ce9e2b712).

  <a id="reading-method-capi_6601e60ce9e2b712"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_fill_circle`](../../docs/core_catalog/bindings/ui.lm2#L6759)

  **Call shape [`nk_draw_list_fill_circle`](../../docs/core_catalog/bindings/ui.lm2#L6759):**

  ```lm2
  ui.nuklear\nk_draw_list_fill_circle(input_arg1 input_center input_radius input_col input_segs)
  ```

  **Implementation in header:** [nuklear.h:10890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10890) · [LMX adapter: ui.lm2:6746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6746)

  Source: [nuklear.h:5122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5122) · [LMX adapter: ui.lm2:6746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6746) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:6746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6746)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f472eb137f1936f8).

  <a id="reading-method-capi_f472eb137f1936f8"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_fill_poly_convex`](../../docs/core_catalog/bindings/ui.lm2#L6574)

  **Call shape [`nk_draw_list_fill_poly_convex`](../../docs/core_catalog/bindings/ui.lm2#L6574):**

  ```lm2
  ui.nuklear\nk_draw_list_fill_poly_convex(input_arg1 input_points input_count input_arg4 input_arg5)
  ```

  **Implementation in header:** [nuklear.h:10506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10506) · [LMX adapter: ui.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6560)

  Source: [nuklear.h:5123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5123) · [LMX adapter: ui.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6560) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:6560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6560)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_cf12bae55bb47461).

  <a id="reading-method-capi_cf12bae55bb47461"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_fill_rect`](../../docs/core_catalog/bindings/ui.lm2#L6660)

  fill

  **Call shape [`nk_draw_list_fill_rect`](../../docs/core_catalog/bindings/ui.lm2#L6660):**

  ```lm2
  ui.nuklear\nk_draw_list_fill_rect(input_arg1 input_rect input_arg3 input_rounding)
  ```

  **Implementation in header:** [nuklear.h:10805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10805) · [LMX adapter: ui.lm2:6648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6648)

  Source: [nuklear.h:5118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5118) · [LMX adapter: ui.lm2:6648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6648) · [nuklear.h:5119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5119) · [LMX adapter: ui.lm2:6648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6648)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_628139bff312d49a).

  <a id="reading-method-capi_628139bff312d49a"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_fill_triangle`](../../docs/core_catalog/bindings/ui.lm2#L6810)

  **Call shape [`nk_draw_list_fill_triangle`](../../docs/core_catalog/bindings/ui.lm2#L6810):**

  ```lm2
  ui.nuklear\nk_draw_list_fill_triangle(input_arg1 input_a input_b input_c input_arg5)
  ```

  **Implementation in header:** [nuklear.h:10868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10868) · [LMX adapter: ui.lm2:6799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6799)

  Source: [nuklear.h:5121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5121) · [LMX adapter: ui.lm2:6799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6799) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:6799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6799)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1b23eae63d02dff6).

  <a id="reading-method-capi_1b23eae63d02dff6"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_fill_circle`](../../docs/core_catalog/bindings/ui.lm2#L2760)

  **Upstream usage excerpt:**

  ```c

  nk_fill_rect(canvas.painter, nk_rect(x + 15, y + 15, 210, 210), 5, nk_rgb(247, 230, 154));
  nk_fill_rect(canvas.painter, nk_rect(x + 20, y + 20, 200, 200), 5, nk_rgb(188, 174, 118));
  /* nk_draw_text(canvas.painter, nk_rect(x + 30, y + 30, 150, 20), "Text to draw", 12, &font->handle, nk_rgb(188,174,118), nk_rgb(0,0,0)); */
  nk_fill_rect(canvas.painter, nk_rect(x + 250, y + 20, 100, 100), 0, nk_rgb(0,0,255));
  nk_fill_circle(canvas.painter, nk_rect(x + 20, y + 250, 100, 100), nk_rgb(255,0,0));
  nk_fill_triangle(canvas.painter, x + 250, y + 250, x + 350, y + 250, x + 300, y + 350, nk_rgb(0,255,0));
  nk_fill_arc(canvas.painter, x + 300, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, nk_rgb(255,255,0));

  {
      float points[12];
      points[0]  = x + 200; points[1]  = y + 250;
      points[2]  = x + 250; points[3]  = y + 350;
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_fill_circle`](../../docs/core_catalog/bindings/ui.lm2#L2760):**

  ```lm2
  ui.nuklear\nk_fill_circle(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:9516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9516) · [LMX adapter: ui.lm2:2751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2751)

  Source: [nuklear.h:4909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4909) · [LMX adapter: ui.lm2:2751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2751) · [canvas.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e222a6085cb8f729).

  <a id="reading-method-capi_e222a6085cb8f729"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_fill_polygon`](../../docs/core_catalog/bindings/ui.lm2#L2498)

  **Upstream usage excerpt:**

  ```c
      points[2]  = x + 250; points[3]  = y + 350;
      points[4]  = x + 225; points[5]  = y + 350;
      points[6]  = x + 200; points[7]  = y + 300;
      points[8]  = x + 175; points[9]  = y + 350;
      points[10] = x + 150; points[11] = y + 350;
      nk_fill_polygon(canvas.painter, points, 6, nk_rgb(0,0,0));
  }

  {
      float points[12];
      points[0]  = x + 200; points[1]  = y + 370;
      points[2]  = x + 250; points[3]  = y + 470;
      points[4]  = x + 225; points[5]  = y + 470;
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_fill_polygon`](../../docs/core_catalog/bindings/ui.lm2#L2498):**

  ```lm2
  ui.nuklear\nk_fill_polygon(input_arg1 input_points input_point_count input_arg4)
  ```

  **Implementation in header:** [nuklear.h:9646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9646) · [LMX adapter: ui.lm2:2487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2487)

  Source: [nuklear.h:4912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4912) · [LMX adapter: ui.lm2:2487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2487) · [canvas.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_935a11d991aaa49a).

  <a id="reading-method-capi_935a11d991aaa49a"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_fill_rect`](../../docs/core_catalog/bindings/ui.lm2#L2696)

  filled shades

  **Upstream usage excerpt:**

  ```c
  if (canvas_begin(ctx, &canvas, NK_WINDOW_BORDER|NK_WINDOW_MOVABLE|NK_WINDOW_SCALABLE|
      NK_WINDOW_CLOSABLE|NK_WINDOW_MINIMIZABLE|NK_WINDOW_TITLE, 10, 10, 500, 550, nk_rgb(250,250,250)))
  {
      float x = canvas.painter->clip.x, y = canvas.painter->clip.y;

      nk_fill_rect(canvas.painter, nk_rect(x + 15, y + 15, 210, 210), 5, nk_rgb(247, 230, 154));
      nk_fill_rect(canvas.painter, nk_rect(x + 20, y + 20, 200, 200), 5, nk_rgb(188, 174, 118));
      /* nk_draw_text(canvas.painter, nk_rect(x + 30, y + 30, 150, 20), "Text to draw", 12, &font->handle, nk_rgb(188,174,118), nk_rgb(0,0,0)); */
      nk_fill_rect(canvas.painter, nk_rect(x + 250, y + 20, 100, 100), 0, nk_rgb(0,0,255));
      nk_fill_circle(canvas.painter, nk_rect(x + 20, y + 250, 100, 100), nk_rgb(255,0,0));
      nk_fill_triangle(canvas.painter, x + 250, y + 250, x + 350, y + 250, x + 300, y + 350, nk_rgb(0,255,0));
      nk_fill_arc(canvas.painter, x + 300, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, nk_rgb(255,255,0));

  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_fill_rect`](../../docs/core_catalog/bindings/ui.lm2#L2696):**

  ```lm2
  ui.nuklear\nk_fill_rect(input_arg1 input_arg2 input_rounding input_arg4)
  ```

  **Implementation in header:** [nuklear.h:9445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9445) · [LMX adapter: ui.lm2:2684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2684)

  Source: [nuklear.h:4906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4906) · [LMX adapter: ui.lm2:2684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2684) · [nuklear.h:4907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4907) · [LMX adapter: ui.lm2:2684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2684)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_117e44cc097a7762).

  <a id="reading-method-capi_117e44cc097a7762"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_fill_triangle`](../../docs/core_catalog/bindings/ui.lm2#L2577)

  **Upstream usage excerpt:**

  ```c
  nk_fill_rect(canvas.painter, nk_rect(x + 15, y + 15, 210, 210), 5, nk_rgb(247, 230, 154));
  nk_fill_rect(canvas.painter, nk_rect(x + 20, y + 20, 200, 200), 5, nk_rgb(188, 174, 118));
  /* nk_draw_text(canvas.painter, nk_rect(x + 30, y + 30, 150, 20), "Text to draw", 12, &font->handle, nk_rgb(188,174,118), nk_rgb(0,0,0)); */
  nk_fill_rect(canvas.painter, nk_rect(x + 250, y + 20, 100, 100), 0, nk_rgb(0,0,255));
  nk_fill_circle(canvas.painter, nk_rect(x + 20, y + 250, 100, 100), nk_rgb(255,0,0));
  nk_fill_triangle(canvas.painter, x + 250, y + 250, x + 350, y + 250, x + 300, y + 350, nk_rgb(0,255,0));
  nk_fill_arc(canvas.painter, x + 300, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, nk_rgb(255,255,0));

  {
      float points[12];
      points[0]  = x + 200; points[1]  = y + 250;
      points[2]  = x + 250; points[3]  = y + 350;
      points[4]  = x + 225; points[5]  = y + 350;
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_fill_triangle`](../../docs/core_catalog/bindings/ui.lm2#L2577):**

  ```lm2
  ui.nuklear\nk_fill_triangle(input_arg1 input_x0 input_y0 input_x1 input_y1 input_x2 input_y2 input_arg8)
  ```

  **Implementation in header:** [nuklear.h:9598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9598) · [LMX adapter: ui.lm2:2563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2563)

  Source: [nuklear.h:4911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4911) · [LMX adapter: ui.lm2:2563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2563) · [canvas.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-62)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4ef062c4e121d69e).

  <a id="reading-method-capi_4ef062c4e121d69e"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_get_null_rect`](../../docs/core_catalog/bindings/ui.lm2#L7494)

  **Call shape [`nk_get_null_rect`](../../docs/core_catalog/bindings/ui.lm2#L7494):**

  ```lm2
  ui.nuklear\nk_get_null_rect()
  ```

  **Implementation in header:** [nuklear.h:6718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6718) · [LMX adapter: ui.lm2:7489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7489)

  Source: [nuklear.h:4055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4055) · [LMX adapter: ui.lm2:7489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7489)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d36094e3eb4d3fc2).

  <a id="reading-method-capi_d36094e3eb4d3fc2"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_input_any_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2045)

  **Call shape [`nk_input_any_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2045):**

  ```lm2
  ui.nuklear\nk_input_any_mouse_click_in_rect(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:18487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18487) · [LMX adapter: ui.lm2:2037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2037)

  Source: [nuklear.h:4966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4966) · [LMX adapter: ui.lm2:2037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2037) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4955) · [LMX adapter: ui.lm2:2037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2037)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4d56cd26de1674ab).

  <a id="reading-method-capi_4d56cd26de1674ab"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_input_has_mouse_click_down_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L1989)

  **Upstream usage excerpt:**

  ```c
  circle.y = node->bounds.y + space * (float)(n+1);
  circle.w = 8; circle.h = 8;
  nk_fill_circle(canvas, circle, nk_rgb(100, 100, 100));

  /* start linking process */
  if (nk_input_has_mouse_click_down_in_rect(in, NK_BUTTON_LEFT, circle, nk_true)) {
      nodedit->linking.active = nk_true;
      nodedit->linking.node = it;
      nodedit->linking.input_id = it->ID;
      nodedit->linking.input_slot = n;
  }

  /* draw curve from linked node slot to mouse position */
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_input_has_mouse_click_down_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L1989):**

  ```lm2
  ui.nuklear\nk_input_has_mouse_click_down_in_rect(input_arg1 input_arg2 input_arg3 input_down)
  ```

  **Implementation in header:** [nuklear.h:18458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18458) · [LMX adapter: ui.lm2:1977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1977)

  Source: [nuklear.h:4963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4963) · [LMX adapter: ui.lm2:1977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1977) · [node_editor.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=en#line-234)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_464727fac2af597f).

  <a id="reading-method-capi_464727fac2af597f"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_input_has_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L1956)

  **Call shape [`nk_input_has_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L1956):**

  ```lm2
  ui.nuklear\nk_input_has_mouse_click_in_rect(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:18431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18431) · [LMX adapter: ui.lm2:1938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1938)

  Source: [nuklear.h:4961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4961) · [LMX adapter: ui.lm2:1938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1938) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4955) · [LMX adapter: ui.lm2:1938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1938)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_68d43e2cdb6ef8d8).

  <a id="reading-method-capi_68d43e2cdb6ef8d8"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_input_is_mouse_click_down_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2005)

  **Call shape [`nk_input_is_mouse_click_down_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2005):**

  ```lm2
  ui.nuklear\nk_input_is_mouse_click_down_in_rect(input_i input_id input_b input_down)
  ```

  **Implementation in header:** [nuklear.h:18477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18477) · [LMX adapter: ui.lm2:1993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1993)

  Source: [nuklear.h:4965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4965) · [LMX adapter: ui.lm2:1993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1993) · [nuklear.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-461) · [LMX adapter: ui.lm2:1993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1993)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_bd1c6c553d849b36).

  <a id="reading-method-capi_bd1c6c553d849b36"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_input_is_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L1964)

  **Call shape [`nk_input_is_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L1964):**

  ```lm2
  ui.nuklear\nk_input_is_mouse_click_in_rect(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:18467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18467) · [LMX adapter: ui.lm2:1938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1938)

  Source: [nuklear.h:4964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4964) · [LMX adapter: ui.lm2:1938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1938) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4955) · [LMX adapter: ui.lm2:1938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1938)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c772194526f8abd5).

  <a id="reading-method-capi_c772194526f8abd5"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_input_is_mouse_hovering_delay_rect`](../../docs/core_catalog/bindings/ui.lm2#L1773)

  **Call shape [`nk_input_is_mouse_hovering_delay_rect`](../../docs/core_catalog/bindings/ui.lm2#L1773):**

  ```lm2
  ui.nuklear\nk_input_is_mouse_hovering_delay_rect(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Implementation in header:** [nuklear.h:18528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18528) · [LMX adapter: ui.lm2:1762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1762)

  Source: [nuklear.h:4970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4970) · [LMX adapter: ui.lm2:1762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1762) · [nuklear.h:18520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18520) · [LMX adapter: ui.lm2:1762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1762)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1861e8d57a8ee7d4).

  <a id="reading-method-capi_1861e8d57a8ee7d4"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_input_is_mouse_hovering_rect`](../../docs/core_catalog/bindings/ui.lm2#L2052)

  **Upstream usage excerpt:**

  ```c
          circle.x = node->bounds.x-4;
          circle.y = node->bounds.y + space * (float)(n+1);
          circle.w = 8; circle.h = 8;
          nk_fill_circle(canvas, circle, nk_rgb(100, 100, 100));
          if (nk_input_is_mouse_released(in, NK_BUTTON_LEFT) &&
              nk_input_is_mouse_hovering_rect(in, circle) &&
              nodedit->linking.active && nodedit->linking.node != it) {
              nodedit->linking.active = nk_false;
              node_editor_link(nodedit, nodedit->linking.input_id,
                  nodedit->linking.input_slot, it->ID, n);
          }
      }
  }
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_input_is_mouse_hovering_rect`](../../docs/core_catalog/bindings/ui.lm2#L2052):**

  ```lm2
  ui.nuklear\nk_input_is_mouse_hovering_rect(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:18495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18495) · [LMX adapter: ui.lm2:2037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2037)

  Source: [nuklear.h:4968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4968) · [LMX adapter: ui.lm2:2037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2037) · [node_editor.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=en#line-260)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1039e1176058c92e).

  <a id="reading-method-capi_1039e1176058c92e"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_input_is_mouse_hovering_still_delay_clicked_rect`](../../docs/core_catalog/bindings/ui.lm2#L1800)

  **Call shape [`nk_input_is_mouse_hovering_still_delay_clicked_rect`](../../docs/core_catalog/bindings/ui.lm2#L1800):**

  ```lm2
  ui.nuklear\nk_input_is_mouse_hovering_still_delay_clicked_rect(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Implementation in header:** [nuklear.h:18602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18602) · [LMX adapter: ui.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1786)

  Source: [nuklear.h:4972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4972) · [LMX adapter: ui.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1786) · [nuklear.h:18593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18593) · [LMX adapter: ui.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1786)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c11fdfabd399bc11).

  <a id="reading-method-capi_c11fdfabd399bc11"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_input_is_mouse_hovering_still_delay_rect`](../../docs/core_catalog/bindings/ui.lm2#L1781)

  **Upstream usage excerpt:**

  ```c
  nk_label(ctx, "Hover motionless for a default delayed tooltip", NK_TEXT_LEFT);
  nk_do_tooltip_delay(ctx, "This is a delayed tooltip", bounds, &delay_timer);

  bounds = nk_widget_bounds(ctx);
  nk_label(ctx, "Hover motionless longer a custom delayed tooltip", NK_TEXT_LEFT);
  if (nk_input_is_mouse_hovering_still_delay_rect(ctx, bounds, &delay_timer, 1.5)) {
      nk_tooltip(ctx, "This is a custom delayed tooltip");
  }

  bounds = nk_widget_bounds(ctx);
  if (nk_button_label(ctx, "Delayed tooltip with click sensitivity")) {
      clicked = nk_true;
  }
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_input_is_mouse_hovering_still_delay_rect`](../../docs/core_catalog/bindings/ui.lm2#L1781):**

  ```lm2
  ui.nuklear\nk_input_is_mouse_hovering_still_delay_rect(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Implementation in header:** [nuklear.h:18561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18561) · [LMX adapter: ui.lm2:1762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1762)

  Source: [nuklear.h:4971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4971) · [LMX adapter: ui.lm2:1762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1762) · [overview.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-891)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_efec70ec48a28bac).

  <a id="reading-method-capi_efec70ec48a28bac"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_input_is_mouse_hovering_still_rect`](../../docs/core_catalog/bindings/ui.lm2#L2059)

  **Call shape [`nk_input_is_mouse_hovering_still_rect`](../../docs/core_catalog/bindings/ui.lm2#L2059):**

  ```lm2
  ui.nuklear\nk_input_is_mouse_hovering_still_rect(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:18507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18507) · [LMX adapter: ui.lm2:2037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2037)

  Source: [nuklear.h:4969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4969) · [LMX adapter: ui.lm2:2037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2037) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4955) · [LMX adapter: ui.lm2:2037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2037)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6f3b94e022234f63).

  <a id="reading-method-capi_6f3b94e022234f63"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_input_is_mouse_prev_hovering_rect`](../../docs/core_catalog/bindings/ui.lm2#L2066)

  **Upstream usage excerpt:**

  ```c

  /* scaler */
  bounds = nk_widget_bounds(ctx);
  nk_spacing(ctx, 1);
  if ((nk_input_is_mouse_hovering_rect(in, bounds) ||
      nk_input_is_mouse_prev_hovering_rect(in, bounds)) &&
      nk_input_is_mouse_down(in, NK_BUTTON_LEFT))
  {
      a = row_layout[0] + in->mouse.delta.x;
      b = row_layout[2] - in->mouse.delta.x;
  }

  /* middle space */
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_input_is_mouse_prev_hovering_rect`](../../docs/core_catalog/bindings/ui.lm2#L2066):**

  ```lm2
  ui.nuklear\nk_input_is_mouse_prev_hovering_rect(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:18634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18634) · [LMX adapter: ui.lm2:2037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2037)

  Source: [nuklear.h:4967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4967) · [LMX adapter: ui.lm2:2037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2037) · [overview.c:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-1352)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2cec70e455b1cfb0).

  <a id="reading-method-capi_2cec70e455b1cfb0"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_layout_space_rect_to_local`](../../docs/core_catalog/bindings/ui.lm2#L1747)

  # # nk_layout_space_rect_to_local Converts rectangle from layout space into screen space ```c struct nk_rect nk_layout_space_rect_to_local(struct nk_context*, struct nk_rect); ```

  **Result:** transformed `nk_rect` in layout space coordinates

  **Upstream usage excerpt:**

  ```c
  }
  {
      /* node connector and linking */
      float space;
      struct nk_rect bounds;
      bounds = nk_layout_space_rect_to_local(ctx, node->bounds);
      bounds.x += nodedit->scrolling.x;
      bounds.y += nodedit->scrolling.y;
      it->bounds = bounds;

      /* output connector */
      space = node->bounds.h / (float)((it->output_count) + 1);
      for (n = 0; n < it->output_count; ++n) {
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_layout_space_rect_to_local`](../../docs/core_catalog/bindings/ui.lm2#L1747):**

  ```lm2
  ui.nuklear\nk_layout_space_rect_to_local(input_ctx input_bounds)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:22800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22800) · [LMX adapter: ui.lm2:1736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1736)

  Source: [nuklear.h:2768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2768) · [LMX adapter: ui.lm2:1736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1736) · [nuklear.h:2782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2782) · [LMX adapter: ui.lm2:1736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1736)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6f57cc3f1aa15671).

  <a id="reading-method-capi_6f57cc3f1aa15671"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_layout_space_rect_to_screen`](../../docs/core_catalog/bindings/ui.lm2#L1757)

  # # nk_layout_space_rect_to_screen Converts rectangle from screen space into layout space ```c struct nk_rect nk_layout_space_rect_to_screen(struct nk_context*, struct nk_rect); ```

  **Result:** transformed `nk_rect` in screen space coordinates

  **Upstream usage excerpt:**

  ```c
  /* always have last selected node on top */

  node = nk_window_get_panel(ctx);
  if (nk_input_mouse_clicked(in, NK_BUTTON_LEFT, node->bounds) &&
      (!(it->prev && nk_input_mouse_clicked(in, NK_BUTTON_LEFT,
      nk_layout_space_rect_to_screen(ctx, node->bounds)))) &&
      nodedit->end != it)
  {
      updated = it;
  }

  /* ================= NODE CONTENT =====================*/
  nk_layout_row_dynamic(ctx, 25, 1);
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_layout_space_rect_to_screen`](../../docs/core_catalog/bindings/ui.lm2#L1757):**

  ```lm2
  ui.nuklear\nk_layout_space_rect_to_screen(input_ctx input_bounds)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:22784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22784) · [LMX adapter: ui.lm2:1736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1736)

  Source: [nuklear.h:2752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2752) · [LMX adapter: ui.lm2:1736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1736) · [nuklear.h:2766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2766) · [LMX adapter: ui.lm2:1736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1736)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d925e97217e6fa61).

  <a id="reading-method-capi_d925e97217e6fa61"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_rect`](../../docs/core_catalog/bindings/ui.lm2#L1171)

  **Upstream usage excerpt:**

  ```c
  /* nuklear - v1.00 - public domain */
  static void
  calculator(struct nk_context *ctx)
  {
      if (nk_begin(ctx, "Calculator", nk_rect(10, 10, 180, 250),
          NK_WINDOW_BORDER|NK_WINDOW_NO_SCROLLBAR|NK_WINDOW_MOVABLE))
      {
          static int set = 0, prev = 0, op = 0;
          static const char numbers[] = "789456123";
          static const char ops[] = "+-*/";
          static double a = 0, b = 0;
          static double *current = &a;
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_rect`](../../docs/core_catalog/bindings/ui.lm2#L1171):**

  ```lm2
  ui.nuklear\nk_rect(input_x input_y input_w input_h)
  ```

  **Implementation in header:** [nuklear.h:6723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6723) · [LMX adapter: ui.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1163)

  Source: [nuklear.h:4056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4056) · [LMX adapter: ui.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1163) · [calculator.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcalculator.c&lang=en#line-5)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8f687397fc6da765).

  <a id="reading-method-capi_8f687397fc6da765"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_rect_pos`](../../docs/core_catalog/bindings/ui.lm2#L8389)

  **Call shape [`nk_rect_pos`](../../docs/core_catalog/bindings/ui.lm2#L8389):**

  ```lm2
  ui.nuklear\nk_rect_pos(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:6756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6756) · [LMX adapter: ui.lm2:8384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8384)

  Source: [nuklear.h:4061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4061) · [LMX adapter: ui.lm2:8384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8384) · [nuklear.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-461) · [LMX adapter: ui.lm2:8384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8384)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f965509a36425859).

  <a id="reading-method-capi_f965509a36425859"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_rect_size`](../../docs/core_catalog/bindings/ui.lm2#L8394)

  **Call shape [`nk_rect_size`](../../docs/core_catalog/bindings/ui.lm2#L8394):**

  ```lm2
  ui.nuklear\nk_rect_size(input_arg1)
  ```

  <a id="worked-capi_95bf46e65626fbac"></a>
  **LMX example · `nk_rect_size`**

  Collect the inputs of `nk_rect_size` in one method description.

  ```lm2
  ReadNkRectSize:
      inputStructNkRect1 :ui.nuklear\struct_nk_rect
      return: ui.nuklear\struct_nk_vec2
      run:
          return: ui.nuklear\nk_rect_size(inputStructNkRect1)
  ```

  Calling `run` yields a `struct_nk_vec2` value that another method of the same input type can receive.

  **Implementation in header:** [nuklear.h:6763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6763) · [LMX adapter: ui.lm2:8384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8384)

  Source: [nuklear.h:4062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4062) · [LMX adapter: ui.lm2:8384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8384) · [nuklear.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-461) · [LMX adapter: ui.lm2:8384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8384)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_95bf46e65626fbac).

  <a id="reading-method-capi_95bf46e65626fbac"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_recta`](../../docs/core_catalog/bindings/ui.lm2#L8405)

  **Call shape [`nk_recta`](../../docs/core_catalog/bindings/ui.lm2#L8405):**

  ```lm2
  ui.nuklear\nk_recta(input_pos input_size)
  ```

  **Implementation in header:** [nuklear.h:6741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6741) · [LMX adapter: ui.lm2:8399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8399)

  Source: [nuklear.h:4058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4058) · [LMX adapter: ui.lm2:8399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8399)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f6b5b004204bd5a1).

  <a id="reading-method-capi_f6b5b004204bd5a1"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_recti`](../../docs/core_catalog/bindings/ui.lm2#L1258)

  **Call shape [`nk_recti`](../../docs/core_catalog/bindings/ui.lm2#L1258):**

  ```lm2
  ui.nuklear\nk_recti(input_x input_y input_w input_h)
  ```

  **Implementation in header:** [nuklear.h:6731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6731) · [LMX adapter: ui.lm2:1250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1250)

  Source: [nuklear.h:4057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4057) · [LMX adapter: ui.lm2:1250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1250) · [nuklear.h:4057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4057) · [LMX adapter: ui.lm2:1250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1250)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_748af6d966dd51c9).

  <a id="reading-method-capi_748af6d966dd51c9"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_rectiv`](../../docs/core_catalog/bindings/ui.lm2#L1071)

  **Call shape [`nk_rectiv`](../../docs/core_catalog/bindings/ui.lm2#L1071):**

  ```lm2
  ui.nuklear\nk_rectiv(input_xywh)
  ```

  **Implementation in header:** [nuklear.h:6751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6751) · [LMX adapter: ui.lm2:1066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1066)

  Source: [nuklear.h:4060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4060) · [LMX adapter: ui.lm2:1066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1066) · [nuklear.h:4060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4060) · [LMX adapter: ui.lm2:1066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1066)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1dc61381afc91398).

  <a id="reading-method-capi_1dc61381afc91398"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_rectv`](../../docs/core_catalog/bindings/ui.lm2#L1016)

  **Call shape [`nk_rectv`](../../docs/core_catalog/bindings/ui.lm2#L1016):**

  ```lm2
  ui.nuklear\nk_rectv(input_xywh)
  ```

  **Implementation in header:** [nuklear.h:6746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6746) · [LMX adapter: ui.lm2:1011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1011)

  Source: [nuklear.h:4059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4059) · [LMX adapter: ui.lm2:1011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1011) · [nuklear.h:4059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4059) · [LMX adapter: ui.lm2:1011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1011)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b3518efc05bd7e5e).

  <a id="reading-method-capi_b3518efc05bd7e5e"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_triangle_from_direction`](../../docs/core_catalog/bindings/ui.lm2#L7429)

  **Call shape [`nk_triangle_from_direction`](../../docs/core_catalog/bindings/ui.lm2#L7429):**

  ```lm2
  ui.nuklear\nk_triangle_from_direction(input_result input_r input_pad_x input_pad_y input_arg5)
  ```

  **Implementation in header:** [nuklear.h:6831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6831) · [LMX adapter: ui.lm2:7418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7418)

  Source: [nuklear.h:4048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4048) · [LMX adapter: ui.lm2:7418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7418) · [nuklear.h:4048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4048) · [LMX adapter: ui.lm2:7418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7418)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e9b574c66e59db49).

  <a id="reading-method-capi_e9b574c66e59db49"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

### Command lists and output buffers

Commands are collected in a buffer that the renderer consumes.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`), `arg1` (`canvas`), `arg3` (`canvas`), `arg3` (`ctx`), `arg1` (`list`), `arg1` (`b`) | The context, draw list or command buffer used to prepare, enumerate or append commands. |
| `arg2` (`buffer`), `arg1` (`cmd`) | Buffer holds prepared draw commands; begin/end delimit traversal, while next reads the current cmd and returns the next. |
| `arg2` (`config`), `cmds`, `vertices`, `elements`, `line_aa`, `shape_aa` | Setup takes configuration and initialized output command, vertex and index buffers; line_aa/shape_aa selects line/shape anti-aliasing. |
| `userdata`, `arg3` (`cb`), `usr` | Push_userdata stores a handle on list commands. Push_custom appends callback cb, which receives usr during drawing. |
| `id`, `rect`, `colorid`, `opt`, `color`, `arg2` (`r`), `rounding` | ID selects the item or icon; rect/r is its area. Colorid selects a Microui style color; color supplies one directly. Opt sets options; rule’s rounding rounds its ends. |

- [`ui.mu_draw_control_frame`](../../docs/core_catalog/bindings/ui.lm2#L401)

  **Call shape [`mu_draw_control_frame`](../../docs/core_catalog/bindings/ui.lm2#L401):**

  ```lm2
  ui.microui\mu_draw_control_frame(input_ctx input_id input_rect input_colorid input_opt)
  ```

  **C implementation:** [microui.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-643)

  Source: [microui.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-263) · [LMX adapter: ui.lm2:390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-390) · [microui.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-263) · [LMX adapter: ui.lm2:390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-390)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_9c527178352816c4).

  <a id="reading-method-capi_9c527178352816c4"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.mu_draw_icon`](../../docs/core_catalog/bindings/ui.lm2#L340)

  **Call shape [`mu_draw_icon`](../../docs/core_catalog/bindings/ui.lm2#L340):**

  ```lm2
  ui.microui\mu_draw_icon(input_ctx input_id input_rect input_color)
  ```

  **C implementation:** [microui.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-507)

  Source: [microui.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-253) · [LMX adapter: ui.lm2:330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-330) · [microui.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-253) · [LMX adapter: ui.lm2:330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-330)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_c87d5671af99e7ed).

  <a id="reading-method-capi_c87d5671af99e7ed"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk__draw_begin`](../../docs/core_catalog/bindings/ui.lm2#L1693)

  Returns a draw vertex command buffer iterator to iterate over the vertex draw command buffer

  **Result:** vertex draw command pointer pointing to the first command inside the vertex draw command buffer

  **Call shape [`nk__draw_begin`](../../docs/core_catalog/bindings/ui.lm2#L1693):**

  ```lm2
  ui.nuklear\nk__draw_begin(input_arg1 input_arg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  const struct nk_draw_command* nk__draw_begin(const struct nk_context*, const struct nk_buffer*);
  ```

  </details>

  **Implementation in header:** [nuklear.h:11173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-11173) · [LMX adapter: ui.lm2:1682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1682)

  Source: [nuklear.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1301) · [LMX adapter: ui.lm2:1682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1682) · [nuklear.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1314) · [LMX adapter: ui.lm2:1682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1682)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0a5c906e0133d699).

  <a id="reading-method-capi_0a5c906e0133d699"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk__draw_end`](../../docs/core_catalog/bindings/ui.lm2#L1706)

  # # nk__draw_end

  **Result:** the vertex draw command at the end of the vertex draw command buffer

  ```c
  const struct nk_draw_command* nk__draw_end(const struct nk_context *ctx, const struct nk_buffer *buf);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------
  vertex draw command pointer pointing to the end of the last vertex draw command inside the vertex draw command buffer

  **Call shape [`nk__draw_end`](../../docs/core_catalog/bindings/ui.lm2#L1706):**

  ```lm2
  ui.nuklear\nk__draw_end(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:11179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-11179) · [LMX adapter: ui.lm2:1682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1682)

  Source: [nuklear.h:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1316) · [LMX adapter: ui.lm2:1682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1682) · [nuklear.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1333) · [LMX adapter: ui.lm2:1682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1682)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_090abb47290cb244).

  <a id="reading-method-capi_090abb47290cb244"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk__draw_list_begin`](../../docs/core_catalog/bindings/ui.lm2#L1878)

  drawing

  **Call shape [`nk__draw_list_begin`](../../docs/core_catalog/bindings/ui.lm2#L1878):**

  ```lm2
  ui.nuklear\nk__draw_list_begin(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:9903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9903) · [LMX adapter: ui.lm2:1868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1868)

  Source: [nuklear.h:5094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5094) · [LMX adapter: ui.lm2:1868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1868) · [nuklear.h:5096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5096) · [LMX adapter: ui.lm2:1868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1868)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c66e3e7d0f41a2f9).

  <a id="reading-method-capi_c66e3e7d0f41a2f9"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk__draw_list_end`](../../docs/core_catalog/bindings/ui.lm2#L1886)

  **Call shape [`nk__draw_list_end`](../../docs/core_catalog/bindings/ui.lm2#L1886):**

  ```lm2
  ui.nuklear\nk__draw_list_end(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:9919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9919) · [LMX adapter: ui.lm2:1868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1868)

  Source: [nuklear.h:5098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5098) · [LMX adapter: ui.lm2:1868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1868) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:1868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1868)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fe1690feace5f35e).

  <a id="reading-method-capi_fe1690feace5f35e"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk__draw_list_next`](../../docs/core_catalog/bindings/ui.lm2#L1863)

  **Call shape [`nk__draw_list_next`](../../docs/core_catalog/bindings/ui.lm2#L1863):**

  ```lm2
  ui.nuklear\nk__draw_list_next(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:9939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9939) · [LMX adapter: ui.lm2:1851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1851)

  Source: [nuklear.h:5097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5097) · [LMX adapter: ui.lm2:1851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1851) · [nuklear.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5056) · [LMX adapter: ui.lm2:1851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1851)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a4f45640f3264e72).

  <a id="reading-method-capi_a4f45640f3264e72"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk__draw_next`](../../docs/core_catalog/bindings/ui.lm2#L1846)

  # # nk__draw_next Increments the vertex draw command buffer iterator

  **Result:** vertex draw command pointer pointing to the end of the last vertex draw command inside the vertex draw command buffer

  **Call shape [`nk__draw_next`](../../docs/core_catalog/bindings/ui.lm2#L1846):**

  ```lm2
  ui.nuklear\nk__draw_next(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  const struct nk_draw_command* nk__draw_next(const struct nk_draw_command*, const struct nk_buffer*, const struct nk_context*);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:11184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-11184) · [LMX adapter: ui.lm2:1831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1831)

  Source: [nuklear.h:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1335) · [LMX adapter: ui.lm2:1831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1831) · [nuklear.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1352) · [LMX adapter: ui.lm2:1831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1831)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3dd132601429835f).

  <a id="reading-method-capi_3dd132601429835f"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_init`](../../docs/core_catalog/bindings/ui.lm2#L8185)

  draw list

  **Call shape [`nk_draw_list_init`](../../docs/core_catalog/bindings/ui.lm2#L8185):**

  ```lm2
  ui.nuklear\nk_draw_list_init(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:9862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9862) · [LMX adapter: ui.lm2:8179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8179)

  Source: [nuklear.h:5090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5090) · [LMX adapter: ui.lm2:8179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8179) · [nuklear.h:5091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5091) · [LMX adapter: ui.lm2:8179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8179)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e7e11cfb4d43f71f).

  <a id="reading-method-capi_e7e11cfb4d43f71f"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_push_userdata`](../../docs/core_catalog/bindings/ui.lm2#L6509)

  **Call shape [`nk_draw_list_push_userdata`](../../docs/core_catalog/bindings/ui.lm2#L6509):**

  ```lm2
  ui.nuklear\nk_draw_list_push_userdata(input_arg1 input_userdata)
  ```

  **Implementation in header:** [nuklear.h:10064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10064) · [LMX adapter: ui.lm2:6502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6502)

  Source: [nuklear.h:5129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5129) · [LMX adapter: ui.lm2:6502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6502) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:6502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6502)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a8bcc23b4616dfcf).

  <a id="reading-method-capi_a8bcc23b4616dfcf"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_setup`](../../docs/core_catalog/bindings/ui.lm2#L6532)

  **Call shape [`nk_draw_list_setup`](../../docs/core_catalog/bindings/ui.lm2#L6532):**

  ```lm2
  ui.nuklear\nk_draw_list_setup(input_arg1 input_arg2 input_cmds input_vertices input_elements input_line_aa input_shape_aa)
  ```

  **Implementation in header:** [nuklear.h:9875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9875) · [LMX adapter: ui.lm2:6514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6514)

  Source: [nuklear.h:5092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5092) · [LMX adapter: ui.lm2:6514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6514) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:6514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6514)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_54b9e1f98a7038cd).

  <a id="reading-method-capi_54b9e1f98a7038cd"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_push_custom`](../../docs/core_catalog/bindings/ui.lm2#L2712)

  **Call shape [`nk_push_custom`](../../docs/core_catalog/bindings/ui.lm2#L2712):**

  ```lm2
  ui.nuklear\nk_push_custom(input_arg1 input_arg2 input_arg3 input_usr)
  ```

  **Implementation in header:** [nuklear.h:9788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9788) · [LMX adapter: ui.lm2:2701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2701)

  Source: [nuklear.h:4919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4919) · [LMX adapter: ui.lm2:2701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2701) · [nuklear.h:4888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4888) · [LMX adapter: ui.lm2:2701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2701)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0c98889bf49eb63f).

  <a id="reading-method-capi_0c98889bf49eb63f"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_rule_horizontal`](../../docs/core_catalog/bindings/ui.lm2#L6160)

  # # nk_window_show_if Line for visual separation. Draws a line with thickness determined by the current row height. ```c void nk_rule_horizontal(struct nk_context *ctx, struct nk_color color, nk_bool rounding) ```

  **Upstream usage excerpt:**

  ```c
      if (nk_tree_push(ctx, NK_TREE_NODE, "Horizontal Rule", NK_MINIMIZED))
      {
          nk_layout_row_dynamic(ctx, 12, 1);
          nk_label(ctx, "Use this to subdivide spaces visually", NK_TEXT_LEFT);
          nk_layout_row_dynamic(ctx, 4, 1);
          nk_rule_horizontal(ctx, nk_white, nk_true);
          nk_layout_row_dynamic(ctx, 75, 1);
          nk_label_wrap(ctx, "Best used in 'Card'-like layouts, with a bigger title font on top. Takes on the size of the previous layout definition. Rounding optional.");
          nk_tree_pop(ctx);
      }

      nk_tree_pop(ctx);
  }
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_rule_horizontal`](../../docs/core_catalog/bindings/ui.lm2#L6160):**

  ```lm2
  ui.nuklear\nk_rule_horizontal(input_ctx input_color input_rounding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter       | Description
  ----------------|-------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21450) · [LMX adapter: ui.lm2:6150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6150)

  Source: [nuklear.h:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2151) · [LMX adapter: ui.lm2:6150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6150) · [nuklear.h:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2164) · [LMX adapter: ui.lm2:6150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6150)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b304b3cdf65b998a).

  <a id="reading-method-capi_b304b3cdf65b998a"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_window_get_canvas`](../../docs/core_catalog/bindings/ui.lm2#L7701)

  # # nk_window_get_canvas

  **Result:** the draw command buffer. Can be used to draw custom widgets
  a pointer to window internal `nk_command_buffer` struct used as
  drawing canvas. Can be used to do custom drawing.

  **Upstream usage excerpt:**

  ```c
      {
          struct nk_rect total_space;
          total_space = nk_window_get_content_region(ctx);
          nk_layout_row_dynamic(ctx, total_space.h, 1);
          nk_widget(&total_space, ctx);
          canvas->painter = nk_window_get_canvas(ctx);
      }

      return nk_true;
  }

  static void
  canvas_end(struct nk_context *ctx, struct nk_canvas *canvas)
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_window_get_canvas`](../../docs/core_catalog/bindings/ui.lm2#L7701):**

  ```lm2
  ui.nuklear\nk_window_get_canvas(input_ctx)
  ```

  <a id="worked-capi_11c04f70d2b9ff7c"></a>
  **LMX example · `nk_window_get_canvas`**

  Save the address returned by `nk_window_get_canvas` and check it before accessing the data.

  ```lm2
  address :@ui.nuklear\struct_nk_command_buffer ui.nuklear\nk_window_get_canvas(ctx)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  warning: Only call this function between calls `nk_begin_xxx` and `nk_end`
  warning: Do not keep the returned command buffer pointer around it is only valid until `nk_end`

  ```c
  struct nk_command_buffer* nk_window_get_canvas(struct nk_context *ctx);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21168) · [LMX adapter: ui.lm2:7693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7693)

  Source: [nuklear.h:1816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1816) · [LMX adapter: ui.lm2:7693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7693) · [nuklear.h:1833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1833) · [LMX adapter: ui.lm2:7693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7693)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_11c04f70d2b9ff7c).

  <a id="reading-method-capi_11c04f70d2b9ff7c"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

### Labels and text output

Text is supplied with its output region and selected appearance.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`), `arg1` (`list`), `arg1` (`b`) | The context or buffer receiving the text command. |
| `str`, `len`, `arg3` (`text`), `arg4` (`len`), `text`, `text` (`string`), `len` (`length`), `title` | Input text and its byte length; label forms are NUL-terminated. |
| `rect`, `pos`, `arg3` (`rect`), `arg2` (`r`) | The text placement rectangle or starting position. |
| `font`, `arg2` (`font`), `font_height`, `arg5` (`font`) | The font description and pixel text height for draw_list_add_text. |
| `colorid`, `opt`, `color`, `arg7` (`fg`), `arg6` (`bg`) | Text/background colors; colorid selects a Microui style color, while opt configures control_text placement. |
| `arg2` (`symbol`), `alignment` (`align`), `align`, `arg5` (`underline`) | The built-in symbol, label alignment and link-underline style. |

- [`ui.mu_draw_control_text`](../../docs/core_catalog/bindings/ui.lm2#L177)

  **Call shape [`mu_draw_control_text`](../../docs/core_catalog/bindings/ui.lm2#L177):**

  ```lm2
  ui.microui\mu_draw_control_text(input_ctx input_str input_rect input_colorid input_opt)
  ```

  **C implementation:** [microui.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-652)

  Source: [microui.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-264) · [LMX adapter: ui.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-166) · [microui.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-264) · [LMX adapter: ui.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-166)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_c5d789809e7c95ec).

  <a id="reading-method-capi_c5d789809e7c95ec"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.mu_draw_text`](../../docs/core_catalog/bindings/ui.lm2#L359)

  **Call shape [`mu_draw_text`](../../docs/core_catalog/bindings/ui.lm2#L359):**

  ```lm2
  ui.microui\mu_draw_text(input_ctx input_font input_str input_len input_pos input_color)
  ```

  **C implementation:** [microui.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-485)

  Source: [microui.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-252) · [LMX adapter: ui.lm2:345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-345) · [microui.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-252) · [LMX adapter: ui.lm2:345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-345)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_0f5f7940de6338f7).

  <a id="reading-method-capi_0f5f7940de6338f7"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_contextual_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4813)

  **Call shape [`nk_contextual_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4813):**

  ```lm2
  ui.nuklear\nk_contextual_item_symbol_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:21898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21898) · [LMX adapter: ui.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4792)

  Source: [nuklear.h:3830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3830) · [LMX adapter: ui.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4792) · [nuklear.h:3830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3830) · [LMX adapter: ui.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4792)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d8b71a3df39fb06c).

  <a id="reading-method-capi_d8b71a3df39fb06c"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_contextual_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4735)

  **Call shape [`nk_contextual_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4735):**

  ```lm2
  ui.nuklear\nk_contextual_item_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:21868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21868) · [LMX adapter: ui.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4701)

  Source: [nuklear.h:3831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3831) · [LMX adapter: ui.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4701) · [nuklear.h:3831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3831) · [LMX adapter: ui.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4701)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_41b6475d87ad1fc8).

  <a id="reading-method-capi_41b6475d87ad1fc8"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_add_text`](../../docs/core_catalog/bindings/ui.lm2#L6555)

  **Call shape [`nk_draw_list_add_text`](../../docs/core_catalog/bindings/ui.lm2#L6555):**

  ```lm2
  ui.nuklear\nk_draw_list_add_text(input_arg1 input_arg2 input_arg3 input_text input_len input_font_height input_arg7)
  ```

  **Implementation in header:** [nuklear.h:10981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10981) · [LMX adapter: ui.lm2:6537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6537)

  Source: [nuklear.h:5127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5127) · [LMX adapter: ui.lm2:6537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6537) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:6537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6537)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_aa191de0c8f3aed1).

  <a id="reading-method-capi_aa191de0c8f3aed1"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_text`](../../docs/core_catalog/bindings/ui.lm2#L2647)

  **Call shape [`nk_draw_text`](../../docs/core_catalog/bindings/ui.lm2#L2647):**

  ```lm2
  ui.nuklear\nk_draw_text(input_arg1 input_arg2 input_text input_len input_arg5 input_arg6 input_arg7)
  ```

  **Implementation in header:** [nuklear.h:9811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9811) · [LMX adapter: ui.lm2:2630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2630)

  Source: [nuklear.h:4917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4917) · [LMX adapter: ui.lm2:2630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2630) · [nuklear.h:4888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4888) · [LMX adapter: ui.lm2:2630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2630)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5a66c1a1c724fe5b).

  <a id="reading-method-capi_5a66c1a1c724fe5b"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_link_text_hover_underline`](../../docs/core_catalog/bindings/ui.lm2#L3414)

  **Call shape [`nk_link_text_hover_underline`](../../docs/core_catalog/bindings/ui.lm2#L3414):**

  ```lm2
  ui.nuklear\nk_link_text_hover_underline(input_arg1 input_title input_len input_align)
  ```

  **Implementation in header:** [nuklear.h:24566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24566) · [LMX adapter: ui.lm2:3393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3393)

  Source: [nuklear.h:3394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3394) · [LMX adapter: ui.lm2:3393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3393) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3393)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1534efba5304cc11).

  <a id="reading-method-capi_1534efba5304cc11"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_link_text_no_underline`](../../docs/core_catalog/bindings/ui.lm2#L3423)

  **Call shape [`nk_link_text_no_underline`](../../docs/core_catalog/bindings/ui.lm2#L3423):**

  ```lm2
  ui.nuklear\nk_link_text_no_underline(input_arg1 input_title input_len input_align)
  ```

  <a id="worked-capi_7c1a3190459d4c0a"></a>
  **LMX example · `nk_link_text_no_underline`**

  Record the answer from `nk_link_text_no_underline` and count true results.

  ```lm2
  matches :int 0
  flag :ui.nuklear\nk_bool ui.nuklear\nk_link_text_no_underline(inputStructNkContext1 title len align)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [nuklear.h:24578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24578) · [LMX adapter: ui.lm2:3393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3393)

  Source: [nuklear.h:3396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3396) · [LMX adapter: ui.lm2:3393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3393) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3393)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7c1a3190459d4c0a).

  <a id="reading-method-capi_7c1a3190459d4c0a"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_link_text_underline`](../../docs/core_catalog/bindings/ui.lm2#L3442)

  **Call shape [`nk_link_text_underline`](../../docs/core_catalog/bindings/ui.lm2#L3442):**

  ```lm2
  ui.nuklear\nk_link_text_underline(input_arg1 input_title input_len input_align input_arg5)
  ```

  **Implementation in header:** [nuklear.h:24549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24549) · [LMX adapter: ui.lm2:3428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3428)

  Source: [nuklear.h:3392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3392) · [LMX adapter: ui.lm2:3428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3428) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3428)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2ae17296c103b0dc).

  <a id="reading-method-capi_2ae17296c103b0dc"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

### Clipping and scrolling

Clipping bounds and scroll offsets determine the visible part of the content.

| Arguments | Purpose and use |
| --- | --- |
| `ctx` | The context containing the clipping-rectangle stack. Get reads its top; pop removes it. |
| `rect` | The new input rectangle for push_clip_rect. |

- [`ui.mu_get_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L618)

  **Call shape [`mu_get_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L618):**

  ```lm2
  ui.microui\mu_get_clip_rect(input_ctx)
  ```

  <a id="worked-capi_461d2d4ceb40b242"></a>
  **LMX example · `mu_get_clip_rect`**

  Collect the inputs of `mu_get_clip_rect` in one method description.

  ```lm2
  ReadMuGetClipRect:
      ctx :@ui.microui\mu_Context
      return: ui.microui\mu_Rect
      run:
          return: ui.microui\mu_get_clip_rect(ctx)
  ```

  Calling `run` yields a `mu_Rect` value that another method of the same input type can receive.

  **C implementation:** [microui.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-260)

  Source: [microui.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-229) · [LMX adapter: ui.lm2:613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-613)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_461d2d4ceb40b242).

  <a id="reading-method-capi_461d2d4ceb40b242"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.mu_pop_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L685)

  **Call shape [`mu_pop_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L685):**

  ```lm2
  ui.microui\mu_pop_clip_rect(input_ctx)
  ```

  **C implementation:** [microui.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-255)

  Source: [microui.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-228) · [LMX adapter: ui.lm2:636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-636)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_e40bc8f105fa114f).

  <a id="reading-method-capi_e40bc8f105fa114f"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.mu_push_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L434)

  **Call shape [`mu_push_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L434):**

  ```lm2
  ui.microui\mu_push_clip_rect(input_ctx input_rect)
  ```

  **C implementation:** [microui.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-249)

  Source: [microui.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-227) · [LMX adapter: ui.lm2:428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-428) · [microui.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-227) · [LMX adapter: ui.lm2:428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-428)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_df4e3077e5acb394).

  <a id="reading-method-capi_df4e3077e5acb394"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

### Widgets with an image or symbol

These variants supply an image or symbol together with the usual widget data.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`ctx`), `ctx` | The context of the image/symbol widget. |
| `img`, `arg2` (`symbol`), `symbol`, `arg3` (`symbol`), `arg3` (`img`), `arg4` (`img`), `arg3` (`type`), `arg4` (`symbol`), `arg2` (`img`), `arg2` (`sym`), `arg5` (`img`), `arg3` (`sym`), `arg4` (`sym`), `arg5` (`sym`), `arg2` (`type`) | Img supplies an image; symbol/sym a built-in symbol. In tree forms, type selects the tree kind; in combo_begin_symbol_label it selects the symbol. |
| `arg3` (`label`), `arg4` (`label`), `arg3` (`text`), `arg4` (`len`), `arg4` (`text`), `arg5` (`len`), `title`, `selected`, `arg3` (`len`), `arg2` (`id`), `arg2` (`title`), `len`, `arg3` (`str`), `arg3` (`title`), `arg4` (`title_len`) | A label or string menu ID. Text forms take the label byte length; combo_begin’s selected is the current item text. |
| `text_alignment` (`align`), `arg2` (`style`), `text_alignment`, `alignment` (`align`), `style`, `align`, `size`, `alignment` | Alignment, a style description and the expanded menu/list size. |
| `value` | Select takes selection by value and returns its replacement; selectable reads and updates it through a pointer. |
| `arg1` (`i`), `arg2` (`id`), `arg3` (`b`) | Input_has_mouse_click_in_button_rect reads input i and tests button id within rectangle b. |
| `title`, `initial_state`, `selected`, `state` | Tree takes a title and initial expansion state. Pointer state/selected parameters are read and updated by the widget. |
| `hash`, `len`, `seed` | Tree computes its ID from len input hash bytes and seed. |

- [`ui.nk_button_image`](../../docs/core_catalog/bindings/ui.lm2#L6232)

  **Call shape [`nk_button_image`](../../docs/core_catalog/bindings/ui.lm2#L6232):**

  ```lm2
  ui.nuklear\nk_button_image(input_arg1 input_img)
  ```

  <a id="worked-capi_669a3ac3f8f755da"></a>
  **LMX example · `nk_button_image`**

  Record the answer from `nk_button_image` and count true results.

  ```lm2
  matches :int 0
  flag :ui.nuklear\nk_bool ui.nuklear\nk_button_image(inputStructNkContext1 img)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [nuklear.h:25513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25513) · [LMX adapter: ui.lm2:6223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6223)

  Source: [nuklear.h:3409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3409) · [LMX adapter: ui.lm2:6223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6223) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6223)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_669a3ac3f8f755da).

  <a id="reading-method-capi_669a3ac3f8f755da"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_button_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6400)

  **Call shape [`nk_button_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6400):**

  ```lm2
  ui.nuklear\nk_button_image_label(input_arg1 input_img input_arg3 input_text_alignment)
  ```

  **Implementation in header:** [nuklear.h:25600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25600) · [LMX adapter: ui.lm2:6387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6387)

  Source: [nuklear.h:3412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3412) · [LMX adapter: ui.lm2:6387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6387) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6387)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d2ca9534610702bb).

  <a id="reading-method-capi_d2ca9534610702bb"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_button_image_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5800)

  **Call shape [`nk_button_image_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5800):**

  ```lm2
  ui.nuklear\nk_button_image_label_styled(input_arg1 input_arg2 input_img input_arg4 input_text_alignment)
  ```

  **Implementation in header:** [nuklear.h:25605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25605) · [LMX adapter: ui.lm2:5784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5784)

  Source: [nuklear.h:3420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3420) · [LMX adapter: ui.lm2:5784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5784) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5784)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a53d326aed207009).

  <a id="reading-method-capi_a53d326aed207009"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_button_image_styled`](../../docs/core_catalog/bindings/ui.lm2#L5840)

  **Call shape [`nk_button_image_styled`](../../docs/core_catalog/bindings/ui.lm2#L5840):**

  ```lm2
  ui.nuklear\nk_button_image_styled(input_arg1 input_arg2 input_img)
  ```

  **Implementation in header:** [nuklear.h:25487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25487) · [LMX adapter: ui.lm2:5828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5828)

  Source: [nuklear.h:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3417) · [LMX adapter: ui.lm2:5828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5828) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5828)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_dd62c03b54494562).

  <a id="reading-method-capi_dd62c03b54494562"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_button_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6301)

  **Call shape [`nk_button_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6301):**

  ```lm2
  ui.nuklear\nk_button_image_text(input_arg1 input_img input_arg3 input_arg4 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:25595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25595) · [LMX adapter: ui.lm2:6286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6286)

  Source: [nuklear.h:3413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3413) · [LMX adapter: ui.lm2:6286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6286) · [nuklear.h:3413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3413) · [LMX adapter: ui.lm2:6286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6286)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0a79b53754dffbc6).

  <a id="reading-method-capi_0a79b53754dffbc6"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_button_image_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5823)

  **Call shape [`nk_button_image_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5823):**

  ```lm2
  ui.nuklear\nk_button_image_text_styled(input_arg1 input_arg2 input_img input_arg4 input_arg5 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:25567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25567) · [LMX adapter: ui.lm2:5805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5805)

  Source: [nuklear.h:3421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3421) · [LMX adapter: ui.lm2:5805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5805) · [nuklear.h:3421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3421) · [LMX adapter: ui.lm2:5805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5805)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f1ee757b274b5182).

  <a id="reading-method-capi_f1ee757b274b5182"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_button_symbol`](../../docs/core_catalog/bindings/ui.lm2#L4696)

  **Upstream usage excerpt:**

  ```c
      fprintf(stdout, "Repeater is being pressed!\n");
  nk_button_set_behavior(ctx, NK_BUTTON_DEFAULT);
  nk_button_color(ctx, nk_rgb(0,0,255));

  nk_layout_row_static(ctx, 25, 25, 8);
  nk_button_symbol(ctx, NK_SYMBOL_CIRCLE_SOLID);
  nk_button_symbol(ctx, NK_SYMBOL_RECT_SOLID);
  nk_button_symbol(ctx, NK_SYMBOL_CIRCLE_OUTLINE);
  nk_button_symbol(ctx, NK_SYMBOL_RECT_OUTLINE);
  nk_button_symbol(ctx, NK_SYMBOL_TRIANGLE_UP);
  nk_button_symbol(ctx, NK_SYMBOL_TRIANGLE_RIGHT);
  nk_button_symbol(ctx, NK_SYMBOL_TRIANGLE_DOWN);
  nk_button_symbol(ctx, NK_SYMBOL_TRIANGLE_LEFT);
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_button_symbol`](../../docs/core_catalog/bindings/ui.lm2#L4696):**

  ```lm2
  ui.nuklear\nk_button_symbol(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:25480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25480) · [LMX adapter: ui.lm2:4688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4688)

  Source: [nuklear.h:3408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3408) · [LMX adapter: ui.lm2:4688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4688) · [overview.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-229)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_190b7df37937f621).

  <a id="reading-method-capi_190b7df37937f621"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_button_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4838)

  **Upstream usage excerpt:**

  ```c
      nk_button_symbol(ctx, NK_SYMBOL_UNDERSCORE);
      nk_button_symbol(ctx, NK_SYMBOL_PLUS);
      nk_button_symbol(ctx, NK_SYMBOL_MINUS);

      nk_layout_row_static(ctx, 30, 100, 2);
      nk_button_symbol_label(ctx, NK_SYMBOL_TRIANGLE_LEFT, "prev", NK_TEXT_RIGHT);
      nk_button_symbol_label(ctx, NK_SYMBOL_TRIANGLE_RIGHT, "next", NK_TEXT_LEFT);

      nk_tree_pop(ctx);
  }

  if (nk_tree_push(ctx, NK_TREE_NODE, "Basic", NK_MINIMIZED))
  {
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_button_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4838):**

  ```lm2
  ui.nuklear\nk_button_symbol_label(input_arg1 input_arg2 input_arg3 input_text_alignment)
  ```

  **Implementation in header:** [nuklear.h:25555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25555) · [LMX adapter: ui.lm2:4826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4826)

  Source: [nuklear.h:3410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3410) · [LMX adapter: ui.lm2:4826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4826) · [overview.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-252)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6116f36634073d55).

  <a id="reading-method-capi_6116f36634073d55"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_button_symbol_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5763)

  **Call shape [`nk_button_symbol_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5763):**

  ```lm2
  ui.nuklear\nk_button_symbol_label_styled(input_ctx input_style input_symbol input_title input_align)
  ```

  **Implementation in header:** [nuklear.h:25560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25560) · [LMX adapter: ui.lm2:5749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5749)

  Source: [nuklear.h:3419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3419) · [LMX adapter: ui.lm2:5749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5749) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5749)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_385de5a965399f1b).

  <a id="reading-method-capi_385de5a965399f1b"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_button_symbol_styled`](../../docs/core_catalog/bindings/ui.lm2#L5779)

  **Call shape [`nk_button_symbol_styled`](../../docs/core_catalog/bindings/ui.lm2#L5779):**

  ```lm2
  ui.nuklear\nk_button_symbol_styled(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:25455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25455) · [LMX adapter: ui.lm2:5768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5768)

  Source: [nuklear.h:3416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3416) · [LMX adapter: ui.lm2:5768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5768) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5768)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e27ea3ac1b836cde).

  <a id="reading-method-capi_e27ea3ac1b836cde"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_button_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4715)

  **Call shape [`nk_button_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4715):**

  ```lm2
  ui.nuklear\nk_button_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:25548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25548) · [LMX adapter: ui.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4701)

  Source: [nuklear.h:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3411) · [LMX adapter: ui.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4701) · [nuklear.h:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3411) · [LMX adapter: ui.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4701)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f84ab1d01417d6ac).

  <a id="reading-method-capi_f84ab1d01417d6ac"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_button_symbol_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5744)

  **Call shape [`nk_button_symbol_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5744):**

  ```lm2
  ui.nuklear\nk_button_symbol_text_styled(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:25520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25520) · [LMX adapter: ui.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5727)

  Source: [nuklear.h:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3418) · [LMX adapter: ui.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5727) · [nuklear.h:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3418) · [LMX adapter: ui.lm2:5727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5727)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ac6fe29bf7bb8123).

  <a id="reading-method-capi_ac6fe29bf7bb8123"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_combo_begin_image`](../../docs/core_catalog/bindings/ui.lm2#L6471)

  **Call shape [`nk_combo_begin_image`](../../docs/core_catalog/bindings/ui.lm2#L6471):**

  ```lm2
  ui.nuklear\nk_combo_begin_image(input_arg1 input_img input_size)
  ```

  **Implementation in header:** [nuklear.h:30786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30786) · [LMX adapter: ui.lm2:6460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6460)

  Source: [nuklear.h:3809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3809) · [LMX adapter: ui.lm2:6460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6460) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6460)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ea7cea38a829a87b).

  <a id="reading-method-capi_ea7cea38a829a87b"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_combo_begin_image_label`](../../docs/core_catalog/bindings/ui.lm2#L4245)

  **Call shape [`nk_combo_begin_image_label`](../../docs/core_catalog/bindings/ui.lm2#L4245):**

  ```lm2
  ui.nuklear\nk_combo_begin_image_label(input_arg1 input_selected input_arg3 input_size)
  ```

  **Implementation in header:** [nuklear.h:30992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30992) · [LMX adapter: ui.lm2:4232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4232)

  Source: [nuklear.h:3810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3810) · [LMX adapter: ui.lm2:4232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4232) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4232)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d80b5d5560be332c).

  <a id="reading-method-capi_d80b5d5560be332c"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_combo_begin_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3735)

  **Call shape [`nk_combo_begin_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3735):**

  ```lm2
  ui.nuklear\nk_combo_begin_image_text(input_arg1 input_selected input_arg3 input_arg4 input_size)
  ```

  **Implementation in header:** [nuklear.h:30877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30877) · [LMX adapter: ui.lm2:3720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3720)

  Source: [nuklear.h:3811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3811) · [LMX adapter: ui.lm2:3720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3720) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3720)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0b24cd258c5fb79a).

  <a id="reading-method-capi_0b24cd258c5fb79a"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_combo_begin_symbol`](../../docs/core_catalog/bindings/ui.lm2#L4891)

  **Call shape [`nk_combo_begin_symbol`](../../docs/core_catalog/bindings/ui.lm2#L4891):**

  ```lm2
  ui.nuklear\nk_combo_begin_symbol(input_arg1 input_arg2 input_size)
  ```

  **Implementation in header:** [nuklear.h:30583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30583) · [LMX adapter: ui.lm2:4881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4881)

  Source: [nuklear.h:3806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3806) · [LMX adapter: ui.lm2:4881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4881) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4881)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fb415f2398271656).

  <a id="reading-method-capi_fb415f2398271656"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_combo_begin_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L3066)

  **Call shape [`nk_combo_begin_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L3066):**

  ```lm2
  ui.nuklear\nk_combo_begin_symbol_label(input_arg1 input_selected input_arg3 input_size)
  ```

  **Implementation in header:** [nuklear.h:30986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30986) · [LMX adapter: ui.lm2:3054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3054)

  Source: [nuklear.h:3807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3807) · [LMX adapter: ui.lm2:3054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3054) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3054)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_674e8a21940c1e43).

  <a id="reading-method-capi_674e8a21940c1e43"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_combo_begin_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L3207)

  **Call shape [`nk_combo_begin_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L3207):**

  ```lm2
  ui.nuklear\nk_combo_begin_symbol_text(input_arg1 input_selected input_arg3 input_arg4 input_size)
  ```

  **Implementation in header:** [nuklear.h:30679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30679) · [LMX adapter: ui.lm2:3193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3193)

  Source: [nuklear.h:3808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3808) · [LMX adapter: ui.lm2:3193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3193) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3193)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_33852513f11ea04c).

  <a id="reading-method-capi_33852513f11ea04c"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_combo_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6363)

  **Call shape [`nk_combo_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6363):**

  ```lm2
  ui.nuklear\nk_combo_item_image_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:31014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31014) · [LMX adapter: ui.lm2:6350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6350)

  Source: [nuklear.h:3814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3814) · [LMX adapter: ui.lm2:6350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6350) · [nuklear.h:3814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3814) · [LMX adapter: ui.lm2:6350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6350)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_696855704329b567).

  <a id="reading-method-capi_696855704329b567"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_combo_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6252)

  **Call shape [`nk_combo_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6252):**

  ```lm2
  ui.nuklear\nk_combo_item_image_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:31008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31008) · [LMX adapter: ui.lm2:6237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6237)

  Source: [nuklear.h:3815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3815) · [LMX adapter: ui.lm2:6237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6237) · [nuklear.h:3815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3815) · [LMX adapter: ui.lm2:6237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6237)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ff7e9f3842714c00).

  <a id="reading-method-capi_ff7e9f3842714c00"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_combo_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4804)

  **Call shape [`nk_combo_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4804):**

  ```lm2
  ui.nuklear\nk_combo_item_symbol_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:31026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31026) · [LMX adapter: ui.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4792)

  Source: [nuklear.h:3816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3816) · [LMX adapter: ui.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4792) · [nuklear.h:3816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3816) · [LMX adapter: ui.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4792)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ec0b7c1c7e97e77e).

  <a id="reading-method-capi_ec0b7c1c7e97e77e"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_combo_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4725)

  **Call shape [`nk_combo_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4725):**

  ```lm2
  ui.nuklear\nk_combo_item_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:31020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31020) · [LMX adapter: ui.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4701)

  Source: [nuklear.h:3817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3817) · [LMX adapter: ui.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4701) · [nuklear.h:3817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3817) · [LMX adapter: ui.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4701)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_12e67b14eceeb38b).

  <a id="reading-method-capi_12e67b14eceeb38b"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_input_has_mouse_click_in_button_rect`](../../docs/core_catalog/bindings/ui.lm2#L1948)

  **Call shape [`nk_input_has_mouse_click_in_button_rect`](../../docs/core_catalog/bindings/ui.lm2#L1948):**

  ```lm2
  ui.nuklear\nk_input_has_mouse_click_in_button_rect(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:18442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18442) · [LMX adapter: ui.lm2:1938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1938)

  Source: [nuklear.h:4962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4962) · [LMX adapter: ui.lm2:1938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1938) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4955) · [LMX adapter: ui.lm2:1938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1938)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d5df41636853b6eb).

  <a id="reading-method-capi_d5df41636853b6eb"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_menu_begin_image`](../../docs/core_catalog/bindings/ui.lm2#L4228)

  **Call shape [`nk_menu_begin_image`](../../docs/core_catalog/bindings/ui.lm2#L4228):**

  ```lm2
  ui.nuklear\nk_menu_begin_image(input_arg1 input_arg2 input_arg3 input_size)
  ```

  **Implementation in header:** [nuklear.h:22093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22093) · [LMX adapter: ui.lm2:4215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4215)

  Source: [nuklear.h:3862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3862) · [LMX adapter: ui.lm2:4215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4215) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4215)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_28eecd3368adbfe7).

  <a id="reading-method-capi_28eecd3368adbfe7"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_menu_begin_image_label`](../../docs/core_catalog/bindings/ui.lm2#L4030)

  **Call shape [`nk_menu_begin_image_label`](../../docs/core_catalog/bindings/ui.lm2#L4030):**

  ```lm2
  ui.nuklear\nk_menu_begin_image_label(input_arg1 input_arg2 input_align input_arg4 input_size)
  ```

  **Implementation in header:** [nuklear.h:22169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22169) · [LMX adapter: ui.lm2:4015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4015)

  Source: [nuklear.h:3864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3864) · [LMX adapter: ui.lm2:4015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4015) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4015)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_87e2c9e27229c15e).

  <a id="reading-method-capi_87e2c9e27229c15e"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_menu_begin_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3559)

  **Call shape [`nk_menu_begin_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3559):**

  ```lm2
  ui.nuklear\nk_menu_begin_image_text(input_arg1 input_arg2 input_arg3 input_align input_arg5 input_size)
  ```

  **Implementation in header:** [nuklear.h:22143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22143) · [LMX adapter: ui.lm2:3542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3542)

  Source: [nuklear.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3863) · [LMX adapter: ui.lm2:3542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3542) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3542)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_939c584234419add).

  <a id="reading-method-capi_939c584234419add"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_menu_begin_symbol`](../../docs/core_catalog/bindings/ui.lm2#L3050)

  **Call shape [`nk_menu_begin_symbol`](../../docs/core_catalog/bindings/ui.lm2#L3050):**

  ```lm2
  ui.nuklear\nk_menu_begin_symbol(input_arg1 input_arg2 input_arg3 input_size)
  ```

  **Implementation in header:** [nuklear.h:22118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22118) · [LMX adapter: ui.lm2:3038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3038)

  Source: [nuklear.h:3865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3865) · [LMX adapter: ui.lm2:3038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3038) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3038)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1cd4507be05780e6).

  <a id="reading-method-capi_1cd4507be05780e6"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_menu_begin_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L3944)

  **Call shape [`nk_menu_begin_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L3944):**

  ```lm2
  ui.nuklear\nk_menu_begin_symbol_label(input_arg1 input_arg2 input_align input_arg4 input_size)
  ```

  **Implementation in header:** [nuklear.h:22201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22201) · [LMX adapter: ui.lm2:3930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3930)

  Source: [nuklear.h:3867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3867) · [LMX adapter: ui.lm2:3930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3930) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3930)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_366f9f7bcf3ae631).

  <a id="reading-method-capi_366f9f7bcf3ae631"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_menu_begin_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L3463)

  **Call shape [`nk_menu_begin_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L3463):**

  ```lm2
  ui.nuklear\nk_menu_begin_symbol_text(input_arg1 input_arg2 input_arg3 input_align input_arg5 input_size)
  ```

  **Implementation in header:** [nuklear.h:22175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22175) · [LMX adapter: ui.lm2:3447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3447)

  Source: [nuklear.h:3866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3866) · [LMX adapter: ui.lm2:3447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3447) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3447)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4d675b963e750088).

  <a id="reading-method-capi_4d675b963e750088"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_menu_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6383)

  **Call shape [`nk_menu_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6383):**

  ```lm2
  ui.nuklear\nk_menu_item_image_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:22217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22217) · [LMX adapter: ui.lm2:6350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6350)

  Source: [nuklear.h:3870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3870) · [LMX adapter: ui.lm2:6350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6350) · [nuklear.h:3870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3870) · [LMX adapter: ui.lm2:6350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6350)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f96446b2f3315ba3).

  <a id="reading-method-capi_f96446b2f3315ba3"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_menu_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6282)

  **Call shape [`nk_menu_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6282):**

  ```lm2
  ui.nuklear\nk_menu_item_image_text(input_arg1 input_arg2 input_arg3 input_len input_alignment)
  ```

  **Implementation in header:** [nuklear.h:22223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22223) · [LMX adapter: ui.lm2:6256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6256)

  Source: [nuklear.h:3871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3871) · [LMX adapter: ui.lm2:6256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6256) · [nuklear.h:3871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3871) · [LMX adapter: ui.lm2:6256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6256)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_44dc2e0f494c05e5).

  <a id="reading-method-capi_44dc2e0f494c05e5"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_menu_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4822)

  **Call shape [`nk_menu_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4822):**

  ```lm2
  ui.nuklear\nk_menu_item_symbol_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:22233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22233) · [LMX adapter: ui.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4792)

  Source: [nuklear.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3873) · [LMX adapter: ui.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4792) · [nuklear.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3873) · [LMX adapter: ui.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4792)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9d077bcb64a9a864).

  <a id="reading-method-capi_9d077bcb64a9a864"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_menu_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4745)

  **Call shape [`nk_menu_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4745):**

  ```lm2
  ui.nuklear\nk_menu_item_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:22228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22228) · [LMX adapter: ui.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4701)

  Source: [nuklear.h:3872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3872) · [LMX adapter: ui.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4701) · [nuklear.h:3872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3872) · [LMX adapter: ui.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4701)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3307bd533382ecbf).

  <a id="reading-method-capi_3307bd533382ecbf"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_select_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6420)

  **Call shape [`nk_select_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6420):**

  ```lm2
  ui.nuklear\nk_select_image_label(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  **Implementation in header:** [nuklear.h:26362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26362) · [LMX adapter: ui.lm2:6405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6405)

  Source: [nuklear.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3468) · [LMX adapter: ui.lm2:6405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6405) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6405)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_bc7cd47094929870).

  <a id="reading-method-capi_bc7cd47094929870"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_select_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6323)

  **Call shape [`nk_select_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6323):**

  ```lm2
  ui.nuklear\nk_select_image_text(input_arg1 input_arg2 input_arg3 input_arg4 input_align input_value)
  ```

  **Implementation in header:** [nuklear.h:26367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26367) · [LMX adapter: ui.lm2:6306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6306)

  Source: [nuklear.h:3469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3469) · [LMX adapter: ui.lm2:6306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6306) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6306)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e21860d3cf741265).

  <a id="reading-method-capi_e21860d3cf741265"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_select_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4857)

  **Call shape [`nk_select_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4857):**

  ```lm2
  ui.nuklear\nk_select_symbol_label(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  **Implementation in header:** [nuklear.h:26379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26379) · [LMX adapter: ui.lm2:4843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4843)

  Source: [nuklear.h:3470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3470) · [LMX adapter: ui.lm2:4843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4843) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4843)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8acc460ed6ad5bef).

  <a id="reading-method-capi_8acc460ed6ad5bef"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_select_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4766)

  **Call shape [`nk_select_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4766):**

  ```lm2
  ui.nuklear\nk_select_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_align input_value)
  ```

  **Implementation in header:** [nuklear.h:26373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26373) · [LMX adapter: ui.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4750)

  Source: [nuklear.h:3471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3471) · [LMX adapter: ui.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4750) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4750)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_124fe27d38804293).

  <a id="reading-method-capi_124fe27d38804293"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_selectable_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6440)

  **Call shape [`nk_selectable_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6440):**

  ```lm2
  ui.nuklear\nk_selectable_image_label(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  **Implementation in header:** [nuklear.h:26353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26353) · [LMX adapter: ui.lm2:6425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6425)

  Source: [nuklear.h:3461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3461) · [LMX adapter: ui.lm2:6425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6425) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6425)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_38b4cb85e8ee2d69).

  <a id="reading-method-capi_38b4cb85e8ee2d69"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_selectable_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6345)

  **Call shape [`nk_selectable_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6345):**

  ```lm2
  ui.nuklear\nk_selectable_image_text(input_arg1 input_arg2 input_arg3 input_arg4 input_align input_value)
  ```

  **Implementation in header:** [nuklear.h:26281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26281) · [LMX adapter: ui.lm2:6328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6328)

  Source: [nuklear.h:3462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3462) · [LMX adapter: ui.lm2:6328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6328) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6328)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f01d4142f75808a6).

  <a id="reading-method-capi_f01d4142f75808a6"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_selectable_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4876)

  **Upstream usage excerpt:**

  ```c
              for (i = 0; i < 4; ++i)
                  sel_nodes[i] = node_select;
          }
          nk_layout_row_static(ctx, 18, 100, 1);
          for (j = 0; j < 4; ++j)
              nk_selectable_symbol_label(ctx, NK_SYMBOL_CIRCLE_SOLID, (sel_nodes[j]) ? "Selected": "Unselected", NK_TEXT_RIGHT, &sel_nodes[j]);
          nk_tree_element_pop(ctx);
      }
      nk_layout_row_static(ctx, 18, 100, 1);
      for (i = 1; i < 8; ++i)
          nk_selectable_symbol_label(ctx, NK_SYMBOL_CIRCLE_SOLID, (selected[i]) ? "Selected": "Unselected", NK_TEXT_RIGHT, &selected[i]);
      nk_tree_element_pop(ctx);
  }
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_selectable_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4876):**

  ```lm2
  ui.nuklear\nk_selectable_symbol_label(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  **Implementation in header:** [nuklear.h:26339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26339) · [LMX adapter: ui.lm2:4862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4862)

  Source: [nuklear.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3463) · [LMX adapter: ui.lm2:4862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4862) · [overview.c:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-1122)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_72e0edde69be8ebb).

  <a id="reading-method-capi_72e0edde69be8ebb"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_selectable_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4787)

  **Call shape [`nk_selectable_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4787):**

  ```lm2
  ui.nuklear\nk_selectable_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_align input_value)
  ```

  **Implementation in header:** [nuklear.h:26310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26310) · [LMX adapter: ui.lm2:4771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4771)

  Source: [nuklear.h:3464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3464) · [LMX adapter: ui.lm2:4771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4771) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4771)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a0a62d2beefa78e7).

  <a id="reading-method-capi_a0a62d2beefa78e7"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_tree_element_image_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5033)

  **Call shape [`nk_tree_element_image_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5033):**

  ```lm2
  ui.nuklear\nk_tree_element_image_push_hashed(input_arg1 input_arg2 input_arg3 input_title input_initial_state input_selected input_hash input_len input_seed)
  ```

  **Implementation in header:** [nuklear.h:23357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23357) · [LMX adapter: ui.lm2:5011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5011)

  Source: [nuklear.h:3285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3285) · [LMX adapter: ui.lm2:5011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5011) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5011)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8c873117540aa331).

  <a id="reading-method-capi_8c873117540aa331"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_tree_image_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5063)

  # # nk_tree_image_push_hashed Start a collapsible UI section with internal state management with full control over internal unique ID used to store state ```c nk_bool nk_tree_image_push_hashed(struct nk_context*, enum nk_tree_type, struct nk_image, const char *title, enum nk_collapse_states initial_state, const char *hash, int len,int seed); ```

  **Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

  **Call shape [`nk_tree_image_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5063):**

  ```lm2
  ui.nuklear\nk_tree_image_push_hashed(input_arg1 input_arg2 input_arg3 input_title input_initial_state input_hash input_len input_seed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:23200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23200) · [LMX adapter: ui.lm2:5038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5038)

  Source: [nuklear.h:3196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3196) · [LMX adapter: ui.lm2:5038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5038) · [nuklear.h:3217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3217) · [LMX adapter: ui.lm2:5038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5038)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_79dac62e85860ae5).

  <a id="reading-method-capi_79dac62e85860ae5"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_tree_state_image_push`](../../docs/core_catalog/bindings/ui.lm2#L5006)

  # # nk_tree_state_image_push Start a collapsible UI section with image and label header and external state management ```c nk_bool nk_tree_state_image_push(struct nk_context*, enum nk_tree_type, struct nk_image, const char *title, enum nk_collapse_states *state); ```

  **Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

  **Call shape [`nk_tree_state_image_push`](../../docs/core_catalog/bindings/ui.lm2#L5006):**

  ```lm2
  ui.nuklear\nk_tree_state_image_push(input_arg1 input_arg2 input_arg3 input_title input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:23168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23168) · [LMX adapter: ui.lm2:4987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4987)

  Source: [nuklear.h:3250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3250) · [LMX adapter: ui.lm2:4987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4987) · [nuklear.h:3267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3267) · [LMX adapter: ui.lm2:4987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4987)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1b34de6b30d66330).

  <a id="reading-method-capi_1b34de6b30d66330"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

### Images and subimages

An image refers to a renderer resource; a subimage selects a rectangular region.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`ctx`), `arg1` (`b`), `arg1` (`list`) | The destination context or buffer for an image command. |
| `arg2` (`img`), `arg3` (`img`), `texture`, `arg3` (`slc`), `img`, `slice` | The input image or nine-slice description with a separately scaled center. |
| `arg2` (`r`), `arg4` (`col`), `rect`, `arg4` (`color`), `arg3` (`col`), `sub_region` (`r`) | The destination rectangle and color multiplied with the image components. |
| `arg1` (`handle`), `arg1` (`id`), `arg1` (`ptr`) | The constructor takes an existing handle, numeric ID or image-resource pointer. |
| `w`, `h`, `sub_region` (`rgn`) | The full texture’s pixel dimensions and selected rectangular region. |
| `l`, `t`, `r`, `b` | The left, top, right and bottom nine-slice border widths in pixels. |
| `arg3` (`label`), `alignment` (`align`), `arg3` (`text`), `len` | The image item’s label, its byte length and alignment. |

- [`ui.nk_contextual_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6373)

  **Call shape [`nk_contextual_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6373):**

  ```lm2
  ui.nuklear\nk_contextual_item_image_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:21862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21862) · [LMX adapter: ui.lm2:6350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6350)

  Source: [nuklear.h:3828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3828) · [LMX adapter: ui.lm2:6350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6350) · [nuklear.h:3828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3828) · [LMX adapter: ui.lm2:6350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6350)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d8ad3cca82ac1055).

  <a id="reading-method-capi_d8ad3cca82ac1055"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_contextual_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6271)

  **Call shape [`nk_contextual_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6271):**

  ```lm2
  ui.nuklear\nk_contextual_item_image_text(input_arg1 input_arg2 input_arg3 input_len input_alignment)
  ```

  **Implementation in header:** [nuklear.h:21832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21832) · [LMX adapter: ui.lm2:6256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6256)

  Source: [nuklear.h:3829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3829) · [LMX adapter: ui.lm2:6256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6256) · [nuklear.h:3829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3829) · [LMX adapter: ui.lm2:6256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6256)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4c0f1d15c5b96306).

  <a id="reading-method-capi_4c0f1d15c5b96306"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_image`](../../docs/core_catalog/bindings/ui.lm2#L2746)

  misc

  **Call shape [`nk_draw_image`](../../docs/core_catalog/bindings/ui.lm2#L2746):**

  ```lm2
  ui.nuklear\nk_draw_image(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Implementation in header:** [nuklear.h:9688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9688) · [LMX adapter: ui.lm2:2733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2733)

  Source: [nuklear.h:4914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4914) · [LMX adapter: ui.lm2:2733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2733) · [nuklear.h:4915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4915) · [LMX adapter: ui.lm2:2733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2733)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b64894638a7f16a5).

  <a id="reading-method-capi_b64894638a7f16a5"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_add_image`](../../docs/core_catalog/bindings/ui.lm2#L6643)

  misc

  **Call shape [`nk_draw_list_add_image`](../../docs/core_catalog/bindings/ui.lm2#L6643):**

  ```lm2
  ui.nuklear\nk_draw_list_add_image(input_arg1 input_texture input_rect input_arg4)
  ```

  **Implementation in header:** [nuklear.h:10960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10960) · [LMX adapter: ui.lm2:6630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6630)

  Source: [nuklear.h:5125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5125) · [LMX adapter: ui.lm2:6630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6630) · [nuklear.h:5126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5126) · [LMX adapter: ui.lm2:6630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6630)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_98ced45ee9bfddb6).

  <a id="reading-method-capi_98ced45ee9bfddb6"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_nine_slice`](../../docs/core_catalog/bindings/ui.lm2#L2728)

  **Call shape [`nk_draw_nine_slice`](../../docs/core_catalog/bindings/ui.lm2#L2728):**

  ```lm2
  ui.nuklear\nk_draw_nine_slice(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Implementation in header:** [nuklear.h:9711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9711) · [LMX adapter: ui.lm2:2717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2717)

  Source: [nuklear.h:4916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4916) · [LMX adapter: ui.lm2:2717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2717) · [nuklear.h:4888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4888) · [LMX adapter: ui.lm2:2717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2717)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_205f2a48aebfe093).

  <a id="reading-method-capi_205f2a48aebfe093"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_image`](../../docs/core_catalog/bindings/ui.lm2#L6219)

  **Call shape [`nk_image`](../../docs/core_catalog/bindings/ui.lm2#L6219):**

  ```lm2
  ui.nuklear\nk_image(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:24718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24718) · [LMX adapter: ui.lm2:6211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6211)

  Source: [nuklear.h:3364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3364) · [LMX adapter: ui.lm2:6211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6211) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6211)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7e2746b8228d7724).

  <a id="reading-method-capi_7e2746b8228d7724"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_image_color`](../../docs/core_catalog/bindings/ui.lm2#L6455)

  **Call shape [`nk_image_color`](../../docs/core_catalog/bindings/ui.lm2#L6455):**

  ```lm2
  ui.nuklear\nk_image_color(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:24733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24733) · [LMX adapter: ui.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6445)

  Source: [nuklear.h:3365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3365) · [LMX adapter: ui.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6445) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6445)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_27604de57003ef01).

  <a id="reading-method-capi_27604de57003ef01"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_image_handle`](../../docs/core_catalog/bindings/ui.lm2#L7451)

  **Call shape [`nk_image_handle`](../../docs/core_catalog/bindings/ui.lm2#L7451):**

  ```lm2
  ui.nuklear\nk_image_handle(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:24672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24672) · [LMX adapter: ui.lm2:7446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7446)

  Source: [nuklear.h:4023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4023) · [LMX adapter: ui.lm2:7446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7446) · [nuklear.h:24672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24672) · [LMX adapter: ui.lm2:7446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7446)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_08caa56742bf1d25).

  <a id="reading-method-capi_08caa56742bf1d25"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_image_id`](../../docs/core_catalog/bindings/ui.lm2#L1190)

  **Call shape [`nk_image_id`](../../docs/core_catalog/bindings/ui.lm2#L1190):**

  ```lm2
  ui.nuklear\nk_image_id(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:24699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24699) · [LMX adapter: ui.lm2:1185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1185)

  Source: [nuklear.h:4025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4025) · [LMX adapter: ui.lm2:1185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1185) · [nuklear.h:4025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4025) · [LMX adapter: ui.lm2:1185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3271304776b223c3).

  <a id="reading-method-capi_3271304776b223c3"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_image_is_subimage`](../../docs/core_catalog/bindings/ui.lm2#L7808)

  **Call shape [`nk_image_is_subimage`](../../docs/core_catalog/bindings/ui.lm2#L7808):**

  ```lm2
  ui.nuklear\nk_image_is_subimage(input_img)
  ```

  **Implementation in header:** [nuklear.h:24712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24712) · [LMX adapter: ui.lm2:7802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7802)

  Source: [nuklear.h:4026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4026) · [LMX adapter: ui.lm2:7802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7802) · [nuklear.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-465) · [LMX adapter: ui.lm2:7802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7802)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_17d4d056724d1516).

  <a id="reading-method-capi_17d4d056724d1516"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_image_ptr`](../../docs/core_catalog/bindings/ui.lm2#L7521)

  **Call shape [`nk_image_ptr`](../../docs/core_catalog/bindings/ui.lm2#L7521):**

  ```lm2
  ui.nuklear\nk_image_ptr(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:24685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24685) · [LMX adapter: ui.lm2:7516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7516)

  Source: [nuklear.h:4024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4024) · [LMX adapter: ui.lm2:7516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7516) · [nuklear.h:4024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4024) · [LMX adapter: ui.lm2:7516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7516)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_06ec17d396adfa6e).

  <a id="reading-method-capi_06ec17d396adfa6e"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_nine_slice_handle`](../../docs/core_catalog/bindings/ui.lm2#L1456)

  **Call shape [`nk_nine_slice_handle`](../../docs/core_catalog/bindings/ui.lm2#L1456):**

  ```lm2
  ui.nuklear\nk_nine_slice_handle(input_arg1 input_l input_t input_r input_b)
  ```

  **Implementation in header:** [nuklear.h:24803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24803) · [LMX adapter: ui.lm2:1446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1446)

  Source: [nuklear.h:4035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4035) · [LMX adapter: ui.lm2:1446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1446) · [nuklear.h:24803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24803) · [LMX adapter: ui.lm2:1446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1446)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8cdbdba79b0aa8e2).

  <a id="reading-method-capi_8cdbdba79b0aa8e2"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_nine_slice_id`](../../docs/core_catalog/bindings/ui.lm2#L1406)

  **Call shape [`nk_nine_slice_id`](../../docs/core_catalog/bindings/ui.lm2#L1406):**

  ```lm2
  ui.nuklear\nk_nine_slice_id(input_arg1 input_l input_t input_r input_b)
  ```

  **Implementation in header:** [nuklear.h:24834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24834) · [LMX adapter: ui.lm2:1396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1396)

  Source: [nuklear.h:4037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4037) · [LMX adapter: ui.lm2:1396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1396) · [nuklear.h:4037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4037) · [LMX adapter: ui.lm2:1396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1396)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_25e238c1d0646e3f).

  <a id="reading-method-capi_25e238c1d0646e3f"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_nine_slice_is_sub9slice`](../../docs/core_catalog/bindings/ui.lm2#L7829)

  **Call shape [`nk_nine_slice_is_sub9slice`](../../docs/core_catalog/bindings/ui.lm2#L7829):**

  ```lm2
  ui.nuklear\nk_nine_slice_is_sub9slice(input_img)
  ```

  <a id="worked-capi_d1ccab77340b6ed6"></a>
  **LMX example · `nk_nine_slice_is_sub9slice`**

  Record the answer from `nk_nine_slice_is_sub9slice` and count true results.

  ```lm2
  int:
      matches := 0, flag := ui.nuklear\nk_nine_slice_is_sub9slice(img)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [nuklear.h:24849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24849) · [LMX adapter: ui.lm2:7824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7824)

  Source: [nuklear.h:4038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4038) · [LMX adapter: ui.lm2:7824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7824) · [nuklear.h:4038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4038) · [LMX adapter: ui.lm2:7824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7824)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d1ccab77340b6ed6).

  <a id="reading-method-capi_d1ccab77340b6ed6"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_nine_slice_ptr`](../../docs/core_catalog/bindings/ui.lm2#L1520)

  **Call shape [`nk_nine_slice_ptr`](../../docs/core_catalog/bindings/ui.lm2#L1520):**

  ```lm2
  ui.nuklear\nk_nine_slice_ptr(input_arg1 input_l input_t input_r input_b)
  ```

  **Implementation in header:** [nuklear.h:24818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24818) · [LMX adapter: ui.lm2:1510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1510)

  Source: [nuklear.h:4036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4036) · [LMX adapter: ui.lm2:1510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1510) · [nuklear.h:4036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4036) · [LMX adapter: ui.lm2:1510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1510)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f2a6492509f7c39a).

  <a id="reading-method-capi_f2a6492509f7c39a"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_style_item_image`](../../docs/core_catalog/bindings/ui.lm2#L8369)

  **Call shape [`nk_style_item_image`](../../docs/core_catalog/bindings/ui.lm2#L8369):**

  ```lm2
  ui.nuklear\nk_style_item_image(input_img)
  ```

  **Implementation in header:** [nuklear.h:18774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18774) · [LMX adapter: ui.lm2:8363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8363)

  Source: [nuklear.h:5652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5652) · [LMX adapter: ui.lm2:8363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8363) · [nuklear.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-465) · [LMX adapter: ui.lm2:8363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8363)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e719b6fb01b6302d).

  <a id="reading-method-capi_e719b6fb01b6302d"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_style_item_nine_slice`](../../docs/core_catalog/bindings/ui.lm2#L8379)

  **Call shape [`nk_style_item_nine_slice`](../../docs/core_catalog/bindings/ui.lm2#L8379):**

  ```lm2
  ui.nuklear\nk_style_item_nine_slice(input_slice)
  ```

  **Implementation in header:** [nuklear.h:18782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18782) · [LMX adapter: ui.lm2:8374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8374)

  Source: [nuklear.h:5653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5653) · [LMX adapter: ui.lm2:8374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8374) · [nuklear.h:5653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5653) · [LMX adapter: ui.lm2:8374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8374)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_423bf10fd737c163).

  <a id="reading-method-capi_423bf10fd737c163"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_sub9slice_handle`](../../docs/core_catalog/bindings/ui.lm2#L1491)

  **Call shape [`nk_sub9slice_handle`](../../docs/core_catalog/bindings/ui.lm2#L1491):**

  ```lm2
  ui.nuklear\nk_sub9slice_handle(input_arg1 input_w input_h input_sub_region input_l input_t input_r input_b)
  ```

  **Implementation in header:** [nuklear.h:24788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24788) · [LMX adapter: ui.lm2:1476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1476)

  Source: [nuklear.h:4041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4041) · [LMX adapter: ui.lm2:1476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1476) · [nuklear.h:24788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24788) · [LMX adapter: ui.lm2:1476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1476)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_dd63ad3c000448be).

  <a id="reading-method-capi_dd63ad3c000448be"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_sub9slice_id`](../../docs/core_catalog/bindings/ui.lm2#L1441)

  **Call shape [`nk_sub9slice_id`](../../docs/core_catalog/bindings/ui.lm2#L1441):**

  ```lm2
  ui.nuklear\nk_sub9slice_id(input_arg1 input_w input_h input_sub_region input_l input_t input_r input_b)
  ```

  **Implementation in header:** [nuklear.h:24773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24773) · [LMX adapter: ui.lm2:1426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1426)

  Source: [nuklear.h:4040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4040) · [LMX adapter: ui.lm2:1426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1426) · [nuklear.h:4040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4040) · [LMX adapter: ui.lm2:1426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1426)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fc834d1e2a520f42).

  <a id="reading-method-capi_fc834d1e2a520f42"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_sub9slice_ptr`](../../docs/core_catalog/bindings/ui.lm2#L1555)

  **Call shape [`nk_sub9slice_ptr`](../../docs/core_catalog/bindings/ui.lm2#L1555):**

  ```lm2
  ui.nuklear\nk_sub9slice_ptr(input_arg1 input_w input_h input_sub_region input_l input_t input_r input_b)
  ```

  **Implementation in header:** [nuklear.h:24758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24758) · [LMX adapter: ui.lm2:1540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1540)

  Source: [nuklear.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4039) · [LMX adapter: ui.lm2:1540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1540) · [nuklear.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4039) · [LMX adapter: ui.lm2:1540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1540)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1010430f6eae0792).

  <a id="reading-method-capi_1010430f6eae0792"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_subimage_handle`](../../docs/core_catalog/bindings/ui.lm2#L1471)

  **Call shape [`nk_subimage_handle`](../../docs/core_catalog/bindings/ui.lm2#L1471):**

  ```lm2
  ui.nuklear\nk_subimage_handle(input_arg1 input_w input_h input_sub_region)
  ```

  **Implementation in header:** [nuklear.h:24659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24659) · [LMX adapter: ui.lm2:1461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1461)

  Source: [nuklear.h:4029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4029) · [LMX adapter: ui.lm2:1461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1461) · [nuklear.h:24659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24659) · [LMX adapter: ui.lm2:1461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1461)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6f01a5fe3f0b7fdb).

  <a id="reading-method-capi_6f01a5fe3f0b7fdb"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_subimage_id`](../../docs/core_catalog/bindings/ui.lm2#L1421)

  **Call shape [`nk_subimage_id`](../../docs/core_catalog/bindings/ui.lm2#L1421):**

  ```lm2
  ui.nuklear\nk_subimage_id(input_arg1 input_w input_h input_sub_region)
  ```

  **Implementation in header:** [nuklear.h:24646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24646) · [LMX adapter: ui.lm2:1411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1411)

  Source: [nuklear.h:4028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4028) · [LMX adapter: ui.lm2:1411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1411) · [nuklear.h:4028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4028) · [LMX adapter: ui.lm2:1411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1411)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_43b53faa7d23ce6f).

  <a id="reading-method-capi_43b53faa7d23ce6f"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_subimage_ptr`](../../docs/core_catalog/bindings/ui.lm2#L1535)

  **Call shape [`nk_subimage_ptr`](../../docs/core_catalog/bindings/ui.lm2#L1535):**

  ```lm2
  ui.nuklear\nk_subimage_ptr(input_arg1 input_w input_h input_sub_region)
  ```

  **Implementation in header:** [nuklear.h:24633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24633) · [LMX adapter: ui.lm2:1525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1525)

  Source: [nuklear.h:4027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4027) · [LMX adapter: ui.lm2:1525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1525) · [nuklear.h:4027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4027) · [LMX adapter: ui.lm2:1525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1525)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_873069c5c1a6dd91).

  <a id="reading-method-capi_873069c5c1a6dd91"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

### Colors and conversions

Color operations set components and convert between supported representations.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`list`), `rect`, `arg1` (`b`), `arg2` (`rect`) | The draw list/command buffer and rectangle for gradient filling. |
| `left`, `top`, `right`, `bottom` | Four vertex colors: left is upper-left, top upper-right, right lower-right, and bottom lower-left. Color is interpolated between them. |

- [`ui.nk_draw_list_fill_rect_multi_color`](../../docs/core_catalog/bindings/ui.lm2#L6694)

  **Call shape [`nk_draw_list_fill_rect_multi_color`](../../docs/core_catalog/bindings/ui.lm2#L6694):**

  ```lm2
  ui.nuklear\nk_draw_list_fill_rect_multi_color(input_arg1 input_rect input_left input_top input_right input_bottom)
  ```

  **Implementation in header:** [nuklear.h:10834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10834) · [LMX adapter: ui.lm2:6682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6682)

  Source: [nuklear.h:5120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5120) · [LMX adapter: ui.lm2:6682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6682) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:6682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6682)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5fdb33b1933aa75b).

  <a id="reading-method-capi_5fdb33b1933aa75b"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_fill_rect_multi_color`](../../docs/core_catalog/bindings/ui.lm2#L2777)

  **Call shape [`nk_fill_rect_multi_color`](../../docs/core_catalog/bindings/ui.lm2#L2777):**

  ```lm2
  ui.nuklear\nk_fill_rect_multi_color(input_arg1 input_arg2 input_left input_top input_right input_bottom)
  ```

  <a id="worked-capi_4a3a9444a318050c"></a>
  **LMX example · `nk_fill_rect_multi_color`**

  Count calls to `nk_fill_rect_multi_color` while processing the next item.

  ```lm2
  if: hasItem
      ui.nuklear\nk_fill_rect_multi_color(inputStructNkCommandBuffer1 inputStructNkRect2 left top right bottom)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [nuklear.h:9468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9468) · [LMX adapter: ui.lm2:2765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2765)

  Source: [nuklear.h:4908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4908) · [LMX adapter: ui.lm2:2765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2765) · [nuklear.h:4888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4888) · [LMX adapter: ui.lm2:2765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2765)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4a3a9444a318050c).

  <a id="reading-method-capi_4a3a9444a318050c"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

### Lines and outlines

Operations specify path points and outline parameters.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`list`), `arg1` (`b`), `b` | The path list or command buffer receiving geometry. |
| `center`, `radius`, `cx`, `cy` | The input circle/arc center and radius. |
| `a_min`, `a_max` | The arc-angle limits in radians. In path_arc_to_fast they are integer indices of precomputed circle points. |
| `segments`, `num_segments`, `segs` | The number of segments used to approximate an arc or curve. |
| `p2`, `p3`, `p4`, `pos`, `a`, `b`, `p0`, `cp0`, `cp1`, `p1`, `rect`, `c`, `arg2` (`r`), `arg2` (`rect`) | Input points, curve control points or a rectangle. For path_curve_to, the current path point is the start, p2/p3 are controls and p4 is the end. |
| `arg2` (`ax`), `arg3` (`ay`), `arg4` (`ctrl0x`), `arg5` (`ctrl0y`), `arg6` (`ctrl1x`), `arg7` (`ctrl1y`), `arg8` (`bx`), `arg9` (`by`), `x0`, `y0`, `x1`, `y1`, `arg2` (`x0`), `arg3` (`y0`), `arg4` (`x1`), `arg5` (`y1`), `arg6` (`x2`), `arg7` (`y2`) | Scalar coordinates for vertices, line endpoints and the curve’s two control points. |
| `pnts` (`points`), `cnt` (`points_count`), `points`, `point_count` | The point array and count; a float array stores consecutive x/y pairs. |
| `arg2` (`color`), `rounding`, `closed`, `thickness`, `arg4` (`col`), `arg6` (`col`), `arg4` (`color`), `arg5` (`closed`), `arg7` (`aliasing`), `arg3` (`col`), `arg5` (`col`), `arg7` (`c`), `line_thickness`, `arg8` (`c`), `arg4` (`c`), `arg11` (`col`), `col`, `arg5` (`c`), `line_thichness` (`line_thickness`), `arg9` (`c`) | Color, stroke thickness, corner radius, contour closure and anti-aliasing. Line_thichness is the field spelling in stroke_triangle. |
| `arg1` (`ctx`), `title`, `align`, `arg4` (`underline`) | Label links take the context, text, alignment and underline style. |

- [`ui.nk_draw_list_path_arc_to`](../../docs/core_catalog/bindings/ui.lm2#L6724)

  **Call shape [`nk_draw_list_path_arc_to`](../../docs/core_catalog/bindings/ui.lm2#L6724):**

  ```lm2
  ui.nuklear\nk_draw_list_path_arc_to(input_arg1 input_center input_radius input_a_min input_a_max input_segments)
  ```

  **Implementation in header:** [nuklear.h:10673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10673) · [LMX adapter: ui.lm2:6711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6711)

  Source: [nuklear.h:5104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5104) · [LMX adapter: ui.lm2:6711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6711) · [nuklear.h:5104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5104) · [LMX adapter: ui.lm2:6711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6711)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b2dabd51689e566d).

  <a id="reading-method-capi_b2dabd51689e566d"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_path_arc_to_fast`](../../docs/core_catalog/bindings/ui.lm2#L6741)

  **Call shape [`nk_draw_list_path_arc_to_fast`](../../docs/core_catalog/bindings/ui.lm2#L6741):**

  ```lm2
  ui.nuklear\nk_draw_list_path_arc_to_fast(input_arg1 input_center input_radius input_a_min input_a_max)
  ```

  **Implementation in header:** [nuklear.h:10657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10657) · [LMX adapter: ui.lm2:6729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6729)

  Source: [nuklear.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5103) · [LMX adapter: ui.lm2:6729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6729) · [nuklear.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5103) · [LMX adapter: ui.lm2:6729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6729)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1441c396c4e2cd6f).

  <a id="reading-method-capi_1441c396c4e2cd6f"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_path_clear`](../../docs/core_catalog/bindings/ui.lm2#L8192)

  path

  **Call shape [`nk_draw_list_path_clear`](../../docs/core_catalog/bindings/ui.lm2#L8192):**

  ```lm2
  ui.nuklear\nk_draw_list_path_clear(input_arg1)
  ```

  <a id="worked-capi_5ffcdcdfae5c0a2c"></a>
  **LMX example · `nk_draw_list_path_clear`**

  Call `nk_draw_list_path_clear` only after a settings change.

  ```lm2
  if: settingsChanged
      ui.nuklear\nk_draw_list_path_clear(inputStructNkDrawList1)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **Implementation in header:** [nuklear.h:10630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10630) · [LMX adapter: ui.lm2:8179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8179)

  Source: [nuklear.h:5100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5100) · [LMX adapter: ui.lm2:8179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8179) · [nuklear.h:5101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5101) · [LMX adapter: ui.lm2:8179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8179)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5ffcdcdfae5c0a2c).

  <a id="reading-method-capi_5ffcdcdfae5c0a2c"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_path_curve_to`](../../docs/core_catalog/bindings/ui.lm2#L6883)

  **Call shape [`nk_draw_list_path_curve_to`](../../docs/core_catalog/bindings/ui.lm2#L6883):**

  ```lm2
  ui.nuklear\nk_draw_list_path_curve_to(input_arg1 input_p2 input_p3 input_p4 input_num_segments)
  ```

  **Implementation in header:** [nuklear.h:10741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10741) · [LMX adapter: ui.lm2:6872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6872)

  Source: [nuklear.h:5106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5106) · [LMX adapter: ui.lm2:6872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6872) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:6872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6872)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5b436af724cbeead).

  <a id="reading-method-capi_5b436af724cbeead"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_path_fill`](../../docs/core_catalog/bindings/ui.lm2#L6609)

  **Call shape [`nk_draw_list_path_fill`](../../docs/core_catalog/bindings/ui.lm2#L6609):**

  ```lm2
  ui.nuklear\nk_draw_list_path_fill(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:10768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10768) · [LMX adapter: ui.lm2:6602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6602)

  Source: [nuklear.h:5107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5107) · [LMX adapter: ui.lm2:6602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6602) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:6602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6602)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_244679a958cdd273).

  <a id="reading-method-capi_244679a958cdd273"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_path_line_to`](../../docs/core_catalog/bindings/ui.lm2#L6706)

  **Call shape [`nk_draw_list_path_line_to`](../../docs/core_catalog/bindings/ui.lm2#L6706):**

  ```lm2
  ui.nuklear\nk_draw_list_path_line_to(input_arg1 input_pos)
  ```

  **Implementation in header:** [nuklear.h:10639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10639) · [LMX adapter: ui.lm2:6699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6699)

  Source: [nuklear.h:5102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5102) · [LMX adapter: ui.lm2:6699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6699) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:6699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6699)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_51969d82314c1918).

  <a id="reading-method-capi_51969d82314c1918"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_path_rect_to`](../../docs/core_catalog/bindings/ui.lm2#L6794)

  **Call shape [`nk_draw_list_path_rect_to`](../../docs/core_catalog/bindings/ui.lm2#L6794):**

  ```lm2
  ui.nuklear\nk_draw_list_path_rect_to(input_arg1 input_a input_b input_rounding)
  ```

  **Implementation in header:** [nuklear.h:10718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10718) · [LMX adapter: ui.lm2:6784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6784)

  Source: [nuklear.h:5105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5105) · [LMX adapter: ui.lm2:6784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6784) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:6784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6784)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_42a852fd937b7663).

  <a id="reading-method-capi_42a852fd937b7663"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_path_stroke`](../../docs/core_catalog/bindings/ui.lm2#L6625)

  **Call shape [`nk_draw_list_path_stroke`](../../docs/core_catalog/bindings/ui.lm2#L6625):**

  ```lm2
  ui.nuklear\nk_draw_list_path_stroke(input_arg1 input_arg2 input_closed input_thickness)
  ```

  **Implementation in header:** [nuklear.h:10778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10778) · [LMX adapter: ui.lm2:6614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6614)

  Source: [nuklear.h:5108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5108) · [LMX adapter: ui.lm2:6614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6614) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:6614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6614)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4d7ca9c192f3188e).

  <a id="reading-method-capi_4d7ca9c192f3188e"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_stroke_circle`](../../docs/core_catalog/bindings/ui.lm2#L6779)

  **Call shape [`nk_draw_list_stroke_circle`](../../docs/core_catalog/bindings/ui.lm2#L6779):**

  ```lm2
  ui.nuklear\nk_draw_list_stroke_circle(input_arg1 input_center input_radius input_arg4 input_segs input_thickness)
  ```

  **Implementation in header:** [nuklear.h:10901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10901) · [LMX adapter: ui.lm2:6764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6764)

  Source: [nuklear.h:5114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5114) · [LMX adapter: ui.lm2:6764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6764) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:6764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6764)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8afd9f7819a233bc).

  <a id="reading-method-capi_8afd9f7819a233bc"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_stroke_curve`](../../docs/core_catalog/bindings/ui.lm2#L6831)

  **Call shape [`nk_draw_list_stroke_curve`](../../docs/core_catalog/bindings/ui.lm2#L6831):**

  ```lm2
  ui.nuklear\nk_draw_list_stroke_curve(input_arg1 input_p0 input_cp0 input_cp1 input_p1 input_arg6 input_segments input_thickness)
  ```

  **Implementation in header:** [nuklear.h:10912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10912) · [LMX adapter: ui.lm2:6815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6815)

  Source: [nuklear.h:5115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5115) · [LMX adapter: ui.lm2:6815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6815) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:6815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6815)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2f1f161555e7ba62).

  <a id="reading-method-capi_2f1f161555e7ba62"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_stroke_line`](../../docs/core_catalog/bindings/ui.lm2#L6867)

  stroke

  **Call shape [`nk_draw_list_stroke_line`](../../docs/core_catalog/bindings/ui.lm2#L6867):**

  ```lm2
  ui.nuklear\nk_draw_list_stroke_line(input_arg1 input_a input_b input_arg4 input_thickness)
  ```

  **Implementation in header:** [nuklear.h:10790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10790) · [LMX adapter: ui.lm2:6854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6854)

  Source: [nuklear.h:5110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5110) · [LMX adapter: ui.lm2:6854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6854) · [nuklear.h:5111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5111) · [LMX adapter: ui.lm2:6854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6854)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ee4be610d33fd9c6).

  <a id="reading-method-capi_ee4be610d33fd9c6"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_stroke_poly_line`](../../docs/core_catalog/bindings/ui.lm2#L6597)

  **Call shape [`nk_draw_list_stroke_poly_line`](../../docs/core_catalog/bindings/ui.lm2#L6597):**

  ```lm2
  ui.nuklear\nk_draw_list_stroke_poly_line(input_arg1 input_pnts input_cnt input_arg4 input_arg5 input_thickness input_arg7)
  ```

  **Implementation in header:** [nuklear.h:10267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10267) · [LMX adapter: ui.lm2:6579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6579)

  Source: [nuklear.h:5116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5116) · [LMX adapter: ui.lm2:6579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6579) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:6579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6579)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8f2e5e854d9afc3c).

  <a id="reading-method-capi_8f2e5e854d9afc3c"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_stroke_rect`](../../docs/core_catalog/bindings/ui.lm2#L6677)

  **Call shape [`nk_draw_list_stroke_rect`](../../docs/core_catalog/bindings/ui.lm2#L6677):**

  ```lm2
  ui.nuklear\nk_draw_list_stroke_rect(input_arg1 input_rect input_arg3 input_rounding input_thickness)
  ```

  **Implementation in header:** [nuklear.h:10820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10820) · [LMX adapter: ui.lm2:6665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6665)

  Source: [nuklear.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5112) · [LMX adapter: ui.lm2:6665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6665) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:6665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6665)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e5acf309d69f19cd).

  <a id="reading-method-capi_e5acf309d69f19cd"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_draw_list_stroke_triangle`](../../docs/core_catalog/bindings/ui.lm2#L6849)

  **Call shape [`nk_draw_list_stroke_triangle`](../../docs/core_catalog/bindings/ui.lm2#L6849):**

  ```lm2
  ui.nuklear\nk_draw_list_stroke_triangle(input_arg1 input_a input_b input_c input_arg5 input_thickness)
  ```

  **Implementation in header:** [nuklear.h:10879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10879) · [LMX adapter: ui.lm2:6836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6836)

  Source: [nuklear.h:5113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5113) · [LMX adapter: ui.lm2:6836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6836) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:6836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6836)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7727dc5186dc1583).

  <a id="reading-method-capi_7727dc5186dc1583"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_fill_arc`](../../docs/core_catalog/bindings/ui.lm2#L2595)

  **Upstream usage excerpt:**

  ```c
  nk_fill_rect(canvas.painter, nk_rect(x + 20, y + 20, 200, 200), 5, nk_rgb(188, 174, 118));
  /* nk_draw_text(canvas.painter, nk_rect(x + 30, y + 30, 150, 20), "Text to draw", 12, &font->handle, nk_rgb(188,174,118), nk_rgb(0,0,0)); */
  nk_fill_rect(canvas.painter, nk_rect(x + 250, y + 20, 100, 100), 0, nk_rgb(0,0,255));
  nk_fill_circle(canvas.painter, nk_rect(x + 20, y + 250, 100, 100), nk_rgb(255,0,0));
  nk_fill_triangle(canvas.painter, x + 250, y + 250, x + 350, y + 250, x + 300, y + 350, nk_rgb(0,255,0));
  nk_fill_arc(canvas.painter, x + 300, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, nk_rgb(255,255,0));

  {
      float points[12];
      points[0]  = x + 200; points[1]  = y + 250;
      points[2]  = x + 250; points[3]  = y + 350;
      points[4]  = x + 225; points[5]  = y + 350;
      points[6]  = x + 200; points[7]  = y + 300;
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_fill_arc`](../../docs/core_catalog/bindings/ui.lm2#L2595):**

  ```lm2
  ui.nuklear\nk_fill_arc(input_arg1 input_cx input_cy input_radius input_a_min input_a_max input_arg7)
  ```

  **Implementation in header:** [nuklear.h:9554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9554) · [LMX adapter: ui.lm2:2582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2582)

  Source: [nuklear.h:4910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4910) · [LMX adapter: ui.lm2:2582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2582) · [canvas.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-63)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7e4d93b599a365c4).

  <a id="reading-method-capi_7e4d93b599a365c4"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_link_label_hover_underline`](../../docs/core_catalog/bindings/ui.lm2#L3882)

  **Upstream usage excerpt:**

  ```c
  if (nk_tree_push(ctx, NK_TREE_NODE, "Link", NK_MINIMIZED))
  {
      nk_layout_row_dynamic(ctx, 20, 1);
      if (nk_link_label(ctx, "Default underlined link", NK_TEXT_LEFT))
          fprintf(stdout, "Link pressed!\n");
      if (nk_link_label_hover_underline(ctx, "Underline on hover", NK_TEXT_LEFT))
          fprintf(stdout, "Hover-underline link pressed!\n");
      if (nk_link_label_no_underline(ctx, "No underline", NK_TEXT_LEFT))
          fprintf(stdout, "No-underline link pressed!\n");
      if (nk_link_label_colored(ctx, "Colored link", NK_TEXT_LEFT, nk_rgb(100,160,255)))
          fprintf(stdout, "Colored link pressed!\n");

      nk_link_label(ctx, "Left aligned link", NK_TEXT_LEFT);
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_link_label_hover_underline`](../../docs/core_catalog/bindings/ui.lm2#L3882):**

  ```lm2
  ui.nuklear\nk_link_label_hover_underline(input_arg1 input_title input_align)
  ```

  **Implementation in header:** [nuklear.h:24572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24572) · [LMX adapter: ui.lm2:3864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3864)

  Source: [nuklear.h:3395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3395) · [LMX adapter: ui.lm2:3864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3864) · [overview.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5764aa74f3f74a67).

  <a id="reading-method-capi_5764aa74f3f74a67"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_link_label_no_underline`](../../docs/core_catalog/bindings/ui.lm2#L3890)

  **Upstream usage excerpt:**

  ```c
  nk_layout_row_dynamic(ctx, 20, 1);
  if (nk_link_label(ctx, "Default underlined link", NK_TEXT_LEFT))
      fprintf(stdout, "Link pressed!\n");
  if (nk_link_label_hover_underline(ctx, "Underline on hover", NK_TEXT_LEFT))
      fprintf(stdout, "Hover-underline link pressed!\n");
  if (nk_link_label_no_underline(ctx, "No underline", NK_TEXT_LEFT))
      fprintf(stdout, "No-underline link pressed!\n");
  if (nk_link_label_colored(ctx, "Colored link", NK_TEXT_LEFT, nk_rgb(100,160,255)))
      fprintf(stdout, "Colored link pressed!\n");

  nk_link_label(ctx, "Left aligned link", NK_TEXT_LEFT);
  nk_link_label(ctx, "Centered link", NK_TEXT_CENTERED);
  nk_link_label(ctx, "Right aligned link", NK_TEXT_RIGHT);
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_link_label_no_underline`](../../docs/core_catalog/bindings/ui.lm2#L3890):**

  ```lm2
  ui.nuklear\nk_link_label_no_underline(input_arg1 input_title input_align)
  ```

  **Implementation in header:** [nuklear.h:24584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24584) · [LMX adapter: ui.lm2:3864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3864)

  Source: [nuklear.h:3397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3397) · [LMX adapter: ui.lm2:3864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3864) · [overview.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-201)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d1db771203565e44).

  <a id="reading-method-capi_d1db771203565e44"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_link_label_underline`](../../docs/core_catalog/bindings/ui.lm2#L3925)

  **Call shape [`nk_link_label_underline`](../../docs/core_catalog/bindings/ui.lm2#L3925):**

  ```lm2
  ui.nuklear\nk_link_label_underline(input_arg1 input_title input_align input_arg4)
  ```

  **Implementation in header:** [nuklear.h:24560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24560) · [LMX adapter: ui.lm2:3913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3913)

  Source: [nuklear.h:3393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3393) · [LMX adapter: ui.lm2:3913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3913) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3913)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4f7e58ba110b7285).

  <a id="reading-method-capi_4f7e58ba110b7285"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_stroke_arc`](../../docs/core_catalog/bindings/ui.lm2#L2559)

  **Upstream usage excerpt:**

  ```c
              nk_stroke_line(canvas.painter, x + 15, y + 10, x + 200, y + 10, 2.0f, nk_rgb(189,45,75));
              nk_stroke_rect(canvas.painter, nk_rect(x + 370, y + 20, 100, 100), 10, 3, nk_rgb(0,0,255));
              nk_stroke_curve(canvas.painter, x + 380, y + 200, x + 405, y + 270, x + 455, y + 120, x + 480, y + 200, 2, nk_rgb(0,150,220));
              nk_stroke_circle(canvas.painter, nk_rect(x + 20, y + 370, 100, 100), 5, nk_rgb(0,255,120));
              nk_stroke_triangle(canvas.painter, x + 370, y + 250, x + 470, y + 250, x + 420, y + 350, 6, nk_rgb(255,0,143));
              nk_stroke_arc(canvas.painter, x + 420, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, 5, nk_rgb(0,255,255));
          }
          canvas_end(ctx, &canvas);
  }

  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_stroke_arc`](../../docs/core_catalog/bindings/ui.lm2#L2559):**

  ```lm2
  ui.nuklear\nk_stroke_arc(input_arg1 input_cx input_cy input_radius input_a_min input_a_max input_line_thickness input_arg8)
  ```

  **Implementation in header:** [nuklear.h:9537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9537) · [LMX adapter: ui.lm2:2545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2545)

  Source: [nuklear.h:4901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4901) · [LMX adapter: ui.lm2:2545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2545) · [canvas.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-101)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d3c679e961c12238).

  <a id="reading-method-capi_d3c679e961c12238"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_stroke_circle`](../../docs/core_catalog/bindings/ui.lm2#L2680)

  **Upstream usage excerpt:**

  ```c
              }

              nk_stroke_line(canvas.painter, x + 15, y + 10, x + 200, y + 10, 2.0f, nk_rgb(189,45,75));
              nk_stroke_rect(canvas.painter, nk_rect(x + 370, y + 20, 100, 100), 10, 3, nk_rgb(0,0,255));
              nk_stroke_curve(canvas.painter, x + 380, y + 200, x + 405, y + 270, x + 455, y + 120, x + 480, y + 200, 2, nk_rgb(0,150,220));
              nk_stroke_circle(canvas.painter, nk_rect(x + 20, y + 370, 100, 100), 5, nk_rgb(0,255,120));
              nk_stroke_triangle(canvas.painter, x + 370, y + 250, x + 470, y + 250, x + 420, y + 350, 6, nk_rgb(255,0,143));
              nk_stroke_arc(canvas.painter, x + 420, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, 5, nk_rgb(0,255,255));
          }
          canvas_end(ctx, &canvas);
  }

  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_stroke_circle`](../../docs/core_catalog/bindings/ui.lm2#L2680):**

  ```lm2
  ui.nuklear\nk_stroke_circle(input_arg1 input_arg2 input_line_thickness input_arg4)
  ```

  **Implementation in header:** [nuklear.h:9494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9494) · [LMX adapter: ui.lm2:2669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2669)

  Source: [nuklear.h:4900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4900) · [LMX adapter: ui.lm2:2669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2669) · [canvas.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-99)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1d111926d79208b5).

  <a id="reading-method-capi_1d111926d79208b5"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_stroke_curve`](../../docs/core_catalog/bindings/ui.lm2#L2520)

  **Upstream usage excerpt:**

  ```c
                  nk_stroke_polyline(canvas.painter, points, 4, 2, nk_rgb(255,128,0));
              }

              nk_stroke_line(canvas.painter, x + 15, y + 10, x + 200, y + 10, 2.0f, nk_rgb(189,45,75));
              nk_stroke_rect(canvas.painter, nk_rect(x + 370, y + 20, 100, 100), 10, 3, nk_rgb(0,0,255));
              nk_stroke_curve(canvas.painter, x + 380, y + 200, x + 405, y + 270, x + 455, y + 120, x + 480, y + 200, 2, nk_rgb(0,150,220));
              nk_stroke_circle(canvas.painter, nk_rect(x + 20, y + 370, 100, 100), 5, nk_rgb(0,255,120));
              nk_stroke_triangle(canvas.painter, x + 370, y + 250, x + 470, y + 250, x + 420, y + 350, 6, nk_rgb(255,0,143));
              nk_stroke_arc(canvas.painter, x + 420, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, 5, nk_rgb(0,255,255));
          }
          canvas_end(ctx, &canvas);
  }

  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_stroke_curve`](../../docs/core_catalog/bindings/ui.lm2#L2520):**

  ```lm2
  ui.nuklear\nk_stroke_curve(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_line_thickness input_arg11)
  ```

  **Implementation in header:** [nuklear.h:9399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9399) · [LMX adapter: ui.lm2:2503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2503)

  Source: [nuklear.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4898) · [LMX adapter: ui.lm2:2503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2503) · [canvas.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-98)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fa323dbe1b99d4d3).

  <a id="reading-method-capi_fa323dbe1b99d4d3"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_stroke_line`](../../docs/core_catalog/bindings/ui.lm2#L2613)

  shape outlines

  **Upstream usage excerpt:**

  ```c
          points[4]  = x + 325; points[5]  = y + 170;
          points[6]  = x + 350; points[7]  = y + 200;
          nk_stroke_polyline(canvas.painter, points, 4, 2, nk_rgb(255,128,0));
      }

      nk_stroke_line(canvas.painter, x + 15, y + 10, x + 200, y + 10, 2.0f, nk_rgb(189,45,75));
      nk_stroke_rect(canvas.painter, nk_rect(x + 370, y + 20, 100, 100), 10, 3, nk_rgb(0,0,255));
      nk_stroke_curve(canvas.painter, x + 380, y + 200, x + 405, y + 270, x + 455, y + 120, x + 480, y + 200, 2, nk_rgb(0,150,220));
      nk_stroke_circle(canvas.painter, nk_rect(x + 20, y + 370, 100, 100), 5, nk_rgb(0,255,120));
      nk_stroke_triangle(canvas.painter, x + 370, y + 250, x + 470, y + 250, x + 420, y + 350, 6, nk_rgb(255,0,143));
      nk_stroke_arc(canvas.painter, x + 420, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, 5, nk_rgb(0,255,255));
  }
  canvas_end(ctx, &canvas);
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_stroke_line`](../../docs/core_catalog/bindings/ui.lm2#L2613):**

  ```lm2
  ui.nuklear\nk_stroke_line(input_b input_x0 input_y0 input_x1 input_y1 input_line_thickness input_arg7)
  ```

  **Implementation in header:** [nuklear.h:9382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9382) · [LMX adapter: ui.lm2:2599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2599)

  Source: [nuklear.h:4896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4896) · [LMX adapter: ui.lm2:2599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2599) · [nuklear.h:4897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4897) · [LMX adapter: ui.lm2:2599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2599)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_26b2098bee7a2825).

  <a id="reading-method-capi_26b2098bee7a2825"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_stroke_polygon`](../../docs/core_catalog/bindings/ui.lm2#L2465)

  **Upstream usage excerpt:**

  ```c
      points[2]  = x + 250; points[3]  = y + 470;
      points[4]  = x + 225; points[5]  = y + 470;
      points[6]  = x + 200; points[7]  = y + 420;
      points[8]  = x + 175; points[9]  = y + 470;
      points[10] = x + 150; points[11] = y + 470;
      nk_stroke_polygon(canvas.painter, points, 6, 4, nk_rgb(0,0,0));
  }

  {
      float points[8];
      points[0]  = x + 250; points[1]  = y + 200;
      points[2]  = x + 275; points[3]  = y + 220;
      points[4]  = x + 325; points[5]  = y + 170;
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_stroke_polygon`](../../docs/core_catalog/bindings/ui.lm2#L2465):**

  ```lm2
  ui.nuklear\nk_stroke_polygon(input_arg1 input_points input_point_count input_line_thickness input_arg5)
  ```

  **Implementation in header:** [nuklear.h:9625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9625) · [LMX adapter: ui.lm2:2452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2452)

  Source: [nuklear.h:4904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4904) · [LMX adapter: ui.lm2:2452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2452) · [canvas.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-84)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_24bddefac7ef9efc).

  <a id="reading-method-capi_24bddefac7ef9efc"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_stroke_polyline`](../../docs/core_catalog/bindings/ui.lm2#L2482)

  **Upstream usage excerpt:**

  ```c
      float points[8];
      points[0]  = x + 250; points[1]  = y + 200;
      points[2]  = x + 275; points[3]  = y + 220;
      points[4]  = x + 325; points[5]  = y + 170;
      points[6]  = x + 350; points[7]  = y + 200;
      nk_stroke_polyline(canvas.painter, points, 4, 2, nk_rgb(255,128,0));
  }

  nk_stroke_line(canvas.painter, x + 15, y + 10, x + 200, y + 10, 2.0f, nk_rgb(189,45,75));
  nk_stroke_rect(canvas.painter, nk_rect(x + 370, y + 20, 100, 100), 10, 3, nk_rgb(0,0,255));
  nk_stroke_curve(canvas.painter, x + 380, y + 200, x + 405, y + 270, x + 455, y + 120, x + 480, y + 200, 2, nk_rgb(0,150,220));
  nk_stroke_circle(canvas.painter, nk_rect(x + 20, y + 370, 100, 100), 5, nk_rgb(0,255,120));
  nk_stroke_triangle(canvas.painter, x + 370, y + 250, x + 470, y + 250, x + 420, y + 350, 6, nk_rgb(255,0,143));
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_stroke_polyline`](../../docs/core_catalog/bindings/ui.lm2#L2482):**

  ```lm2
  ui.nuklear\nk_stroke_polyline(input_arg1 input_points input_point_count input_line_thickness input_col)
  ```

  **Implementation in header:** [nuklear.h:9667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9667) · [LMX adapter: ui.lm2:2469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2469)

  Source: [nuklear.h:4903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4903) · [LMX adapter: ui.lm2:2469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2469) · [canvas.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-93)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a99f35f7d3c95415).

  <a id="reading-method-capi_a99f35f7d3c95415"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_stroke_rect`](../../docs/core_catalog/bindings/ui.lm2#L2664)

  **Upstream usage excerpt:**

  ```c
                  points[6]  = x + 350; points[7]  = y + 200;
                  nk_stroke_polyline(canvas.painter, points, 4, 2, nk_rgb(255,128,0));
              }

              nk_stroke_line(canvas.painter, x + 15, y + 10, x + 200, y + 10, 2.0f, nk_rgb(189,45,75));
              nk_stroke_rect(canvas.painter, nk_rect(x + 370, y + 20, 100, 100), 10, 3, nk_rgb(0,0,255));
              nk_stroke_curve(canvas.painter, x + 380, y + 200, x + 405, y + 270, x + 455, y + 120, x + 480, y + 200, 2, nk_rgb(0,150,220));
              nk_stroke_circle(canvas.painter, nk_rect(x + 20, y + 370, 100, 100), 5, nk_rgb(0,255,120));
              nk_stroke_triangle(canvas.painter, x + 370, y + 250, x + 470, y + 250, x + 420, y + 350, 6, nk_rgb(255,0,143));
              nk_stroke_arc(canvas.painter, x + 420, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, 5, nk_rgb(0,255,255));
          }
          canvas_end(ctx, &canvas);
  }
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_stroke_rect`](../../docs/core_catalog/bindings/ui.lm2#L2664):**

  ```lm2
  ui.nuklear\nk_stroke_rect(input_arg1 input_arg2 input_rounding input_line_thickness input_arg5)
  ```

  **Implementation in header:** [nuklear.h:9422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9422) · [LMX adapter: ui.lm2:2652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2652)

  Source: [nuklear.h:4899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4899) · [LMX adapter: ui.lm2:2652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2652) · [canvas.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4a98783847176bc7).

  <a id="reading-method-capi_4a98783847176bc7"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

- [`ui.nk_stroke_triangle`](../../docs/core_catalog/bindings/ui.lm2#L2540)

  **Upstream usage excerpt:**

  ```c

              nk_stroke_line(canvas.painter, x + 15, y + 10, x + 200, y + 10, 2.0f, nk_rgb(189,45,75));
              nk_stroke_rect(canvas.painter, nk_rect(x + 370, y + 20, 100, 100), 10, 3, nk_rgb(0,0,255));
              nk_stroke_curve(canvas.painter, x + 380, y + 200, x + 405, y + 270, x + 455, y + 120, x + 480, y + 200, 2, nk_rgb(0,150,220));
              nk_stroke_circle(canvas.painter, nk_rect(x + 20, y + 370, 100, 100), 5, nk_rgb(0,255,120));
              nk_stroke_triangle(canvas.painter, x + 370, y + 250, x + 470, y + 250, x + 420, y + 350, 6, nk_rgb(255,0,143));
              nk_stroke_arc(canvas.painter, x + 420, y + 420, 50, 0, 3.141592654f * 3.0f / 4.0f, 5, nk_rgb(0,255,255));
          }
          canvas_end(ctx, &canvas);
  }

  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_stroke_triangle`](../../docs/core_catalog/bindings/ui.lm2#L2540):**

  ```lm2
  ui.nuklear\nk_stroke_triangle(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_line_thichness input_arg9)
  ```

  **Implementation in header:** [nuklear.h:9571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9571) · [LMX adapter: ui.lm2:2525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2525)

  Source: [nuklear.h:4902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4902) · [LMX adapter: ui.lm2:2525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2525) · [canvas.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-100)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6e16fc3c75d88581).

  <a id="reading-method-capi_6e16fc3c75d88581"></a>

  [Explore: How windows, controls and input devices connect people to programs](../read.html?doc=html/reading/gui.en.md&lang=en)

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
