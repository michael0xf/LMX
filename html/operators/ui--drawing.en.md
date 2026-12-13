# Drawing and draw lists

Drawing and draw lists — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui`.

Drawing builds commands for lines, shapes, text and images. A path can be accumulated point by point, then stroked or filled; clipping restricts output to the current region. Pass the completed command list to the renderer.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_microui.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L9) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_nuklear.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L916) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |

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

- [`ui\mu_draw_box`](../../docs/core_catalog/bindings/ui.lm2#L480)

  **Call shape [`mu_draw_box`](../../docs/core_catalog/bindings/ui.lm2#L480):**

  ```lm2
  ui\microui\mu_draw_box(input_ctx input_rect input_color)
  ```

  **C implementation:** [microui.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-477)

  Source: [microui.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-251) · [LMX adapter: ui.lm2:472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-472) · [microui.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-251) · [LMX adapter: ui.lm2:472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-472)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_ccba02d05aeb0903).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:251 (microui: mu_draw_box)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-251) · [LMX adapter: ui.lm2:472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-472)

- [`ui\mu_draw_rect`](../../docs/core_catalog/bindings/ui.lm2#L487)

  **Call shape [`mu_draw_rect`](../../docs/core_catalog/bindings/ui.lm2#L487):**

  ```lm2
  ui\microui\mu_draw_rect(input_ctx input_rect input_color)
  ```

  **C implementation:** [microui.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-466)

  Source: [microui.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-250) · [LMX adapter: ui.lm2:472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-472) · [microui.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-250) · [LMX adapter: ui.lm2:472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-472)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_7f31eaa7dc8c1e50).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:250 (microui: mu_draw_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-250) · [LMX adapter: ui.lm2:472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-472)

- [`ui\mu_rect`](../../docs/core_catalog/bindings/ui.lm2#L49)

  **Call shape [`mu_rect`](../../docs/core_catalog/bindings/ui.lm2#L49):**

  ```lm2
  ui\microui\mu_rect(input_x input_y input_w input_h)
  ```

  **C implementation:** [microui.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-83)

  Source: [microui.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-217) · [LMX adapter: ui.lm2:38](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-38) · [microui.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-217) · [LMX adapter: ui.lm2:38](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_6601e60ce9e2b712).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:217 (microui: mu_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-217) · [LMX adapter: ui.lm2:38](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-38)

- [`ui\nk_draw_list_fill_circle`](../../docs/core_catalog/bindings/ui.lm2#L7189)

  **Call shape [`nk_draw_list_fill_circle`](../../docs/core_catalog/bindings/ui.lm2#L7189):**

  ```lm2
  ui\nuklear\nk_draw_list_fill_circle(input_arg1 input_center input_radius input_col input_segs)
  ```

  **Implementation in header:** [nuklear.h:10890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10890) · [LMX adapter: ui.lm2:7176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7176)

  Source: [nuklear.h:5122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5122) · [LMX adapter: ui.lm2:7176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7176) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:7176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7176)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f472eb137f1936f8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5122 (nuklear: nk_draw_list_fill_circle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5122) · [LMX adapter: ui.lm2:7176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7176)

- [`ui\nk_draw_list_fill_poly_convex`](../../docs/core_catalog/bindings/ui.lm2#L6997)

  **Call shape [`nk_draw_list_fill_poly_convex`](../../docs/core_catalog/bindings/ui.lm2#L6997):**

  ```lm2
  ui\nuklear\nk_draw_list_fill_poly_convex(input_arg1 input_points input_count input_arg4 input_arg5)
  ```

  **Implementation in header:** [nuklear.h:10506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10506) · [LMX adapter: ui.lm2:6983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6983)

  Source: [nuklear.h:5123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5123) · [LMX adapter: ui.lm2:6983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6983) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:6983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6983)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_cf12bae55bb47461).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5123 (nuklear: nk_draw_list_fill_poly_convex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5123) · [LMX adapter: ui.lm2:6983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6983)

- [`ui\nk_draw_list_fill_rect`](../../docs/core_catalog/bindings/ui.lm2#L7083)

  fill

  **Call shape [`nk_draw_list_fill_rect`](../../docs/core_catalog/bindings/ui.lm2#L7083):**

  ```lm2
  ui\nuklear\nk_draw_list_fill_rect(input_arg1 input_rect input_arg3 input_rounding)
  ```

  **Implementation in header:** [nuklear.h:10805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10805) · [LMX adapter: ui.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7071)

  Source: [nuklear.h:5118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5118) · [LMX adapter: ui.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7071) · [nuklear.h:5119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5119) · [LMX adapter: ui.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7071)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_628139bff312d49a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5119 (nuklear: nk_draw_list_fill_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5119) · [LMX adapter: ui.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7071)

- [`ui\nk_draw_list_fill_triangle`](../../docs/core_catalog/bindings/ui.lm2#L7243)

  **Call shape [`nk_draw_list_fill_triangle`](../../docs/core_catalog/bindings/ui.lm2#L7243):**

  ```lm2
  ui\nuklear\nk_draw_list_fill_triangle(input_arg1 input_a input_b input_c input_arg5)
  ```

  **Implementation in header:** [nuklear.h:10868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10868) · [LMX adapter: ui.lm2:7230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7230)

  Source: [nuklear.h:5121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5121) · [LMX adapter: ui.lm2:7230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7230) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:7230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7230)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1b23eae63d02dff6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5121 (nuklear: nk_draw_list_fill_triangle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5121) · [LMX adapter: ui.lm2:7230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7230)

- [`ui\nk_fill_circle`](../../docs/core_catalog/bindings/ui.lm2#L3107)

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

  **Call shape [`nk_fill_circle`](../../docs/core_catalog/bindings/ui.lm2#L3107):**

  ```lm2
  ui\nuklear\nk_fill_circle(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:9516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9516) · [LMX adapter: ui.lm2:3098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3098)

  Source: [nuklear.h:4909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4909) · [LMX adapter: ui.lm2:3098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3098) · [canvas.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e222a6085cb8f729).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4909 (nuklear: nk_fill_circle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4909) · [LMX adapter: ui.lm2:3098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3098)

- [`ui\nk_fill_polygon`](../../docs/core_catalog/bindings/ui.lm2#L2811)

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

  **Call shape [`nk_fill_polygon`](../../docs/core_catalog/bindings/ui.lm2#L2811):**

  ```lm2
  ui\nuklear\nk_fill_polygon(input_arg1 input_points input_point_count input_arg4)
  ```

  **Implementation in header:** [nuklear.h:9646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9646) · [LMX adapter: ui.lm2:2800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2800)

  Source: [nuklear.h:4912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4912) · [LMX adapter: ui.lm2:2800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2800) · [canvas.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_935a11d991aaa49a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4912 (nuklear: nk_fill_polygon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4912) · [LMX adapter: ui.lm2:2800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2800)

- [`ui\nk_fill_rect`](../../docs/core_catalog/bindings/ui.lm2#L3043)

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

  **Call shape [`nk_fill_rect`](../../docs/core_catalog/bindings/ui.lm2#L3043):**

  ```lm2
  ui\nuklear\nk_fill_rect(input_arg1 input_arg2 input_rounding input_arg4)
  ```

  **Implementation in header:** [nuklear.h:9445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9445) · [LMX adapter: ui.lm2:3031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3031)

  Source: [nuklear.h:4906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4906) · [LMX adapter: ui.lm2:3031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3031) · [nuklear.h:4907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4907) · [LMX adapter: ui.lm2:3031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3031)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_117e44cc097a7762).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4907 (nuklear: nk_fill_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4907) · [LMX adapter: ui.lm2:3031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3031)

- [`ui\nk_fill_triangle`](../../docs/core_catalog/bindings/ui.lm2#L2914)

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

  **Call shape [`nk_fill_triangle`](../../docs/core_catalog/bindings/ui.lm2#L2914):**

  ```lm2
  ui\nuklear\nk_fill_triangle(input_arg1 input_x0 input_y0 input_x1 input_y1 input_x2 input_y2 input_arg8)
  ```

  **Implementation in header:** [nuklear.h:9598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9598) · [LMX adapter: ui.lm2:2895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2895)

  Source: [nuklear.h:4911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4911) · [LMX adapter: ui.lm2:2895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2895) · [canvas.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-62)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4ef062c4e121d69e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4911 (nuklear: nk_fill_triangle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4911) · [LMX adapter: ui.lm2:2895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2895)

- [`ui\nk_get_null_rect`](../../docs/core_catalog/bindings/ui.lm2#L8090)

  **Call shape [`nk_get_null_rect`](../../docs/core_catalog/bindings/ui.lm2#L8090):**

  ```lm2
  ui\nuklear\nk_get_null_rect()
  ```

  **Implementation in header:** [nuklear.h:6718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6718) · [LMX adapter: ui.lm2:8085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8085)

  Source: [nuklear.h:4055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4055) · [LMX adapter: ui.lm2:8085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8085)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d36094e3eb4d3fc2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4055 (nuklear: nk_get_null_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4055) · [LMX adapter: ui.lm2:8085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8085)

- [`ui\nk_input_any_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2333)

  **Call shape [`nk_input_any_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2333):**

  ```lm2
  ui\nuklear\nk_input_any_mouse_click_in_rect(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:18487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18487) · [LMX adapter: ui.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2325)

  Source: [nuklear.h:4966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4966) · [LMX adapter: ui.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2325) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4955) · [LMX adapter: ui.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2325)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4d56cd26de1674ab).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4966 (nuklear: nk_input_any_mouse_click_in_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4966) · [LMX adapter: ui.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2325)

- [`ui\nk_input_has_mouse_click_down_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2277)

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

  **Call shape [`nk_input_has_mouse_click_down_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2277):**

  ```lm2
  ui\nuklear\nk_input_has_mouse_click_down_in_rect(input_arg1 input_arg2 input_arg3 input_down)
  ```

  **Implementation in header:** [nuklear.h:18458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18458) · [LMX adapter: ui.lm2:2265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2265)

  Source: [nuklear.h:4963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4963) · [LMX adapter: ui.lm2:2265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2265) · [node_editor.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=en#line-234)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_464727fac2af597f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4963 (nuklear: nk_input_has_mouse_click_down_in_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4963) · [LMX adapter: ui.lm2:2265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2265)

- [`ui\nk_input_has_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2244)

  **Call shape [`nk_input_has_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2244):**

  ```lm2
  ui\nuklear\nk_input_has_mouse_click_in_rect(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:18431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18431) · [LMX adapter: ui.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2226)

  Source: [nuklear.h:4961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4961) · [LMX adapter: ui.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2226) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4955) · [LMX adapter: ui.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2226)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_68d43e2cdb6ef8d8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4961 (nuklear: nk_input_has_mouse_click_in_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4961) · [LMX adapter: ui.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2226)

- [`ui\nk_input_is_mouse_click_down_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2293)

  **Call shape [`nk_input_is_mouse_click_down_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2293):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_click_down_in_rect(input_i input_id input_b input_down)
  ```

  **Implementation in header:** [nuklear.h:18477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18477) · [LMX adapter: ui.lm2:2281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2281)

  Source: [nuklear.h:4965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4965) · [LMX adapter: ui.lm2:2281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2281) · [nuklear.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-461) · [LMX adapter: ui.lm2:2281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2281)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_bd1c6c553d849b36).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4965 (nuklear: nk_input_is_mouse_click_down_in_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4965) · [LMX adapter: ui.lm2:2281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2281)

- [`ui\nk_input_is_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2252)

  **Call shape [`nk_input_is_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2252):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_click_in_rect(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:18467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18467) · [LMX adapter: ui.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2226)

  Source: [nuklear.h:4964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4964) · [LMX adapter: ui.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2226) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4955) · [LMX adapter: ui.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2226)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c772194526f8abd5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4964 (nuklear: nk_input_is_mouse_click_in_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4964) · [LMX adapter: ui.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2226)

- [`ui\nk_input_is_mouse_hovering_delay_rect`](../../docs/core_catalog/bindings/ui.lm2#L2061)

  **Call shape [`nk_input_is_mouse_hovering_delay_rect`](../../docs/core_catalog/bindings/ui.lm2#L2061):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_hovering_delay_rect(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Implementation in header:** [nuklear.h:18528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18528) · [LMX adapter: ui.lm2:2050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2050)

  Source: [nuklear.h:4970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4970) · [LMX adapter: ui.lm2:2050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2050) · [nuklear.h:18520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18520) · [LMX adapter: ui.lm2:2050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2050)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1861e8d57a8ee7d4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4970 (nuklear: nk_input_is_mouse_hovering_delay_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4970) · [LMX adapter: ui.lm2:2050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2050)

- [`ui\nk_input_is_mouse_hovering_rect`](../../docs/core_catalog/bindings/ui.lm2#L2340)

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

  **Call shape [`nk_input_is_mouse_hovering_rect`](../../docs/core_catalog/bindings/ui.lm2#L2340):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_hovering_rect(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:18495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18495) · [LMX adapter: ui.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2325)

  Source: [nuklear.h:4968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4968) · [LMX adapter: ui.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2325) · [node_editor.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=en#line-260)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1039e1176058c92e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4968 (nuklear: nk_input_is_mouse_hovering_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4968) · [LMX adapter: ui.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2325)

- [`ui\nk_input_is_mouse_hovering_still_delay_clicked_rect`](../../docs/core_catalog/bindings/ui.lm2#L2088)

  **Call shape [`nk_input_is_mouse_hovering_still_delay_clicked_rect`](../../docs/core_catalog/bindings/ui.lm2#L2088):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_hovering_still_delay_clicked_rect(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Implementation in header:** [nuklear.h:18602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18602) · [LMX adapter: ui.lm2:2074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2074)

  Source: [nuklear.h:4972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4972) · [LMX adapter: ui.lm2:2074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2074) · [nuklear.h:18593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18593) · [LMX adapter: ui.lm2:2074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2074)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c11fdfabd399bc11).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4972 (nuklear: nk_input_is_mouse_hovering_still_delay_clicked_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4972) · [LMX adapter: ui.lm2:2074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2074)

- [`ui\nk_input_is_mouse_hovering_still_delay_rect`](../../docs/core_catalog/bindings/ui.lm2#L2069)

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

  **Call shape [`nk_input_is_mouse_hovering_still_delay_rect`](../../docs/core_catalog/bindings/ui.lm2#L2069):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_hovering_still_delay_rect(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Implementation in header:** [nuklear.h:18561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18561) · [LMX adapter: ui.lm2:2050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2050)

  Source: [nuklear.h:4971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4971) · [LMX adapter: ui.lm2:2050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2050) · [overview.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-891)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_efec70ec48a28bac).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4971 (nuklear: nk_input_is_mouse_hovering_still_delay_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4971) · [LMX adapter: ui.lm2:2050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2050)

- [`ui\nk_input_is_mouse_hovering_still_rect`](../../docs/core_catalog/bindings/ui.lm2#L2347)

  **Call shape [`nk_input_is_mouse_hovering_still_rect`](../../docs/core_catalog/bindings/ui.lm2#L2347):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_hovering_still_rect(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:18507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18507) · [LMX adapter: ui.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2325)

  Source: [nuklear.h:4969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4969) · [LMX adapter: ui.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2325) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4955) · [LMX adapter: ui.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2325)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6f3b94e022234f63).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4969 (nuklear: nk_input_is_mouse_hovering_still_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4969) · [LMX adapter: ui.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2325)

- [`ui\nk_input_is_mouse_prev_hovering_rect`](../../docs/core_catalog/bindings/ui.lm2#L2354)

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

  **Call shape [`nk_input_is_mouse_prev_hovering_rect`](../../docs/core_catalog/bindings/ui.lm2#L2354):**

  ```lm2
  ui\nuklear\nk_input_is_mouse_prev_hovering_rect(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:18634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18634) · [LMX adapter: ui.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2325)

  Source: [nuklear.h:4967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4967) · [LMX adapter: ui.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2325) · [overview.c:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-1352)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2cec70e455b1cfb0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4967 (nuklear: nk_input_is_mouse_prev_hovering_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4967) · [LMX adapter: ui.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2325)

- [`ui\nk_layout_space_rect_to_local`](../../docs/core_catalog/bindings/ui.lm2#L2035)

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

  **Call shape [`nk_layout_space_rect_to_local`](../../docs/core_catalog/bindings/ui.lm2#L2035):**

  ```lm2
  ui\nuklear\nk_layout_space_rect_to_local(input_ctx input_bounds)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:22800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22800) · [LMX adapter: ui.lm2:2024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2024)

  Source: [nuklear.h:2768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2768) · [LMX adapter: ui.lm2:2024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2024) · [nuklear.h:2782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2782) · [LMX adapter: ui.lm2:2024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2024)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6f57cc3f1aa15671).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2782 (nuklear: nk_layout_space_rect_to_local)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2782) · [LMX adapter: ui.lm2:2024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2024)

- [`ui\nk_layout_space_rect_to_screen`](../../docs/core_catalog/bindings/ui.lm2#L2045)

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

  **Call shape [`nk_layout_space_rect_to_screen`](../../docs/core_catalog/bindings/ui.lm2#L2045):**

  ```lm2
  ui\nuklear\nk_layout_space_rect_to_screen(input_ctx input_bounds)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:22784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22784) · [LMX adapter: ui.lm2:2024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2024)

  Source: [nuklear.h:2752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2752) · [LMX adapter: ui.lm2:2024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2024) · [nuklear.h:2766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2766) · [LMX adapter: ui.lm2:2024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2024)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d925e97217e6fa61).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2766 (nuklear: nk_layout_space_rect_to_screen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2766) · [LMX adapter: ui.lm2:2024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2024)

- [`ui\nk_rect`](../../docs/core_catalog/bindings/ui.lm2#L1416)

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

  **Call shape [`nk_rect`](../../docs/core_catalog/bindings/ui.lm2#L1416):**

  ```lm2
  ui\nuklear\nk_rect(input_x input_y input_w input_h)
  ```

  **Implementation in header:** [nuklear.h:6723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6723) · [LMX adapter: ui.lm2:1405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1405)

  Source: [nuklear.h:4056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4056) · [LMX adapter: ui.lm2:1405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1405) · [calculator.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcalculator.c&lang=en#line-5)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8f687397fc6da765).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4056 (nuklear: nk_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4056) · [LMX adapter: ui.lm2:1405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1405)

- [`ui\nk_rect_pos`](../../docs/core_catalog/bindings/ui.lm2#L9215)

  **Call shape [`nk_rect_pos`](../../docs/core_catalog/bindings/ui.lm2#L9215):**

  ```lm2
  ui\nuklear\nk_rect_pos(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:6756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6756) · [LMX adapter: ui.lm2:9210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-9210)

  Source: [nuklear.h:4061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4061) · [LMX adapter: ui.lm2:9210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-9210) · [nuklear.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-461) · [LMX adapter: ui.lm2:9210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-9210)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f965509a36425859).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4061 (nuklear: nk_rect_pos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4061) · [LMX adapter: ui.lm2:9210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-9210)

- [`ui\nk_rect_size`](../../docs/core_catalog/bindings/ui.lm2#L9220)

  **Call shape [`nk_rect_size`](../../docs/core_catalog/bindings/ui.lm2#L9220):**

  ```lm2
  ui\nuklear\nk_rect_size(input_arg1)
  ```

  <a id="worked-capi_95bf46e65626fbac"></a>
  **LMX example · `nk_rect_size`**

  Collect the inputs of `nk_rect_size` in one method description.

  ```lm2
  ReadNkRectSize:
      ui\nuklear\struct_nk_rect: inputStructNkRect1
      return: ui\nuklear\struct_nk_vec2
      run:
          return: ui\nuklear\nk_rect_size(inputStructNkRect1)
  ```

  Calling `run` yields a `struct_nk_vec2` value that another method of the same input type can receive.

  **Implementation in header:** [nuklear.h:6763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6763) · [LMX adapter: ui.lm2:9210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-9210)

  Source: [nuklear.h:4062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4062) · [LMX adapter: ui.lm2:9210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-9210) · [nuklear.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-461) · [LMX adapter: ui.lm2:9210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-9210)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_95bf46e65626fbac).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4062 (nuklear: nk_rect_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4062) · [LMX adapter: ui.lm2:9210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-9210)

- [`ui\nk_recta`](../../docs/core_catalog/bindings/ui.lm2#L9312)

  **Call shape [`nk_recta`](../../docs/core_catalog/bindings/ui.lm2#L9312):**

  ```lm2
  ui\nuklear\nk_recta(input_pos input_size)
  ```

  **Implementation in header:** [nuklear.h:6741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6741) · [LMX adapter: ui.lm2:9305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-9305)

  Source: [nuklear.h:4058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4058) · [LMX adapter: ui.lm2:9305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-9305)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f6b5b004204bd5a1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4058 (nuklear: nk_recta)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4058) · [LMX adapter: ui.lm2:9305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-9305)

- [`ui\nk_recti`](../../docs/core_catalog/bindings/ui.lm2#L1517)

  **Call shape [`nk_recti`](../../docs/core_catalog/bindings/ui.lm2#L1517):**

  ```lm2
  ui\nuklear\nk_recti(input_x input_y input_w input_h)
  ```

  **Implementation in header:** [nuklear.h:6731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6731) · [LMX adapter: ui.lm2:1506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1506)

  Source: [nuklear.h:4057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4057) · [LMX adapter: ui.lm2:1506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1506) · [nuklear.h:4057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4057) · [LMX adapter: ui.lm2:1506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1506)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_748af6d966dd51c9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4057 (nuklear: nk_recti)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4057) · [LMX adapter: ui.lm2:1506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1506)

- [`ui\nk_rectiv`](../../docs/core_catalog/bindings/ui.lm2#L1089)

  **Call shape [`nk_rectiv`](../../docs/core_catalog/bindings/ui.lm2#L1089):**

  ```lm2
  ui\nuklear\nk_rectiv(input_xywh)
  ```

  **Implementation in header:** [nuklear.h:6751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6751) · [LMX adapter: ui.lm2:1084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1084)

  Source: [nuklear.h:4060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4060) · [LMX adapter: ui.lm2:1084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1084) · [nuklear.h:4060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4060) · [LMX adapter: ui.lm2:1084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1084)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1dc61381afc91398).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4060 (nuklear: nk_rectiv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4060) · [LMX adapter: ui.lm2:1084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1084)

- [`ui\nk_rectv`](../../docs/core_catalog/bindings/ui.lm2#L1034)

  **Call shape [`nk_rectv`](../../docs/core_catalog/bindings/ui.lm2#L1034):**

  ```lm2
  ui\nuklear\nk_rectv(input_xywh)
  ```

  **Implementation in header:** [nuklear.h:6746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6746) · [LMX adapter: ui.lm2:1029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1029)

  Source: [nuklear.h:4059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4059) · [LMX adapter: ui.lm2:1029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1029) · [nuklear.h:4059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4059) · [LMX adapter: ui.lm2:1029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1029)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b3518efc05bd7e5e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4059 (nuklear: nk_rectv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4059) · [LMX adapter: ui.lm2:1029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1029)

- [`ui\nk_triangle_from_direction`](../../docs/core_catalog/bindings/ui.lm2#L7875)

  **Call shape [`nk_triangle_from_direction`](../../docs/core_catalog/bindings/ui.lm2#L7875):**

  ```lm2
  ui\nuklear\nk_triangle_from_direction(input_result input_r input_pad_x input_pad_y input_arg5)
  ```

  **Implementation in header:** [nuklear.h:6831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-6831) · [LMX adapter: ui.lm2:7863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7863)

  Source: [nuklear.h:4048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4048) · [LMX adapter: ui.lm2:7863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7863) · [nuklear.h:4048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4048) · [LMX adapter: ui.lm2:7863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7863)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e9b574c66e59db49).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4048 (nuklear: nk_triangle_from_direction)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4048) · [LMX adapter: ui.lm2:7863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7863)

### Command lists and output buffers

Commands are collected in a buffer that the renderer consumes.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`), `arg1` (`canvas`), `arg3` (`canvas`), `arg3` (`ctx`), `arg1` (`list`), `arg1` (`b`) | The context, draw list or command buffer used to prepare, enumerate or append commands. |
| `arg2` (`buffer`), `arg1` (`cmd`) | Buffer holds prepared draw commands; begin/end delimit traversal, while next reads the current cmd and returns the next. |
| `arg2` (`config`), `cmds`, `vertices`, `elements`, `line_aa`, `shape_aa` | Setup takes configuration and initialized output command, vertex and index buffers; line_aa/shape_aa selects line/shape anti-aliasing. |
| `userdata`, `arg3` (`cb`), `usr` | Push_userdata stores a handle on list commands. Push_custom appends callback cb, which receives usr during drawing. |
| `id`, `rect`, `colorid`, `opt`, `color`, `arg2` (`r`), `rounding` | ID selects the item or icon; rect/r is its area. Colorid selects a Microui style color; color supplies one directly. Opt sets options; rule’s rounding rounds its ends. |

- [`ui\mu_draw_control_frame`](../../docs/core_catalog/bindings/ui.lm2#L415)

  **Call shape [`mu_draw_control_frame`](../../docs/core_catalog/bindings/ui.lm2#L415):**

  ```lm2
  ui\microui\mu_draw_control_frame(input_ctx input_id input_rect input_colorid input_opt)
  ```

  **C implementation:** [microui.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-643)

  Source: [microui.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-263) · [LMX adapter: ui.lm2:403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-403) · [microui.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-263) · [LMX adapter: ui.lm2:403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-403)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_9c527178352816c4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:263 (microui: mu_draw_control_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-263) · [LMX adapter: ui.lm2:403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-403)

- [`ui\mu_draw_icon`](../../docs/core_catalog/bindings/ui.lm2#L353)

  **Call shape [`mu_draw_icon`](../../docs/core_catalog/bindings/ui.lm2#L353):**

  ```lm2
  ui\microui\mu_draw_icon(input_ctx input_id input_rect input_color)
  ```

  **C implementation:** [microui.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-507)

  Source: [microui.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-253) · [LMX adapter: ui.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-343) · [microui.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-253) · [LMX adapter: ui.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-343)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_c87d5671af99e7ed).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:253 (microui: mu_draw_icon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-253) · [LMX adapter: ui.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-343)

- [`ui\nk__draw_begin`](../../docs/core_catalog/bindings/ui.lm2#L1979)

  Returns a draw vertex command buffer iterator to iterate over the vertex draw command buffer

  **Result:** vertex draw command pointer pointing to the first command inside the vertex draw command buffer

  **Call shape [`nk__draw_begin`](../../docs/core_catalog/bindings/ui.lm2#L1979):**

  ```lm2
  ui\nuklear\nk__draw_begin(input_arg1 input_arg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  const struct nk_draw_command* nk__draw_begin(const struct nk_context*, const struct nk_buffer*);
  ```

  </details>

  **Implementation in header:** [nuklear.h:11173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-11173) · [LMX adapter: ui.lm2:1968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1968)

  Source: [nuklear.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1301) · [LMX adapter: ui.lm2:1968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1968) · [nuklear.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1314) · [LMX adapter: ui.lm2:1968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1968)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0a5c906e0133d699).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1314 (nuklear: nk__draw_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1314) · [LMX adapter: ui.lm2:1968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1968)

- [`ui\nk__draw_end`](../../docs/core_catalog/bindings/ui.lm2#L1992)

  # # nk__draw_end

  **Result:** the vertex draw command at the end of the vertex draw command buffer

  ```c
  const struct nk_draw_command* nk__draw_end(const struct nk_context *ctx, const struct nk_buffer *buf);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------
  vertex draw command pointer pointing to the end of the last vertex draw command inside the vertex draw command buffer

  **Call shape [`nk__draw_end`](../../docs/core_catalog/bindings/ui.lm2#L1992):**

  ```lm2
  ui\nuklear\nk__draw_end(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:11179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-11179) · [LMX adapter: ui.lm2:1968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1968)

  Source: [nuklear.h:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1316) · [LMX adapter: ui.lm2:1968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1968) · [nuklear.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1333) · [LMX adapter: ui.lm2:1968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1968)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_090abb47290cb244).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1333 (nuklear: nk__draw_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1333) · [LMX adapter: ui.lm2:1968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1968)

- [`ui\nk__draw_list_begin`](../../docs/core_catalog/bindings/ui.lm2#L2166)

  drawing

  **Call shape [`nk__draw_list_begin`](../../docs/core_catalog/bindings/ui.lm2#L2166):**

  ```lm2
  ui\nuklear\nk__draw_list_begin(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:9903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9903) · [LMX adapter: ui.lm2:2156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2156)

  Source: [nuklear.h:5094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5094) · [LMX adapter: ui.lm2:2156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2156) · [nuklear.h:5096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5096) · [LMX adapter: ui.lm2:2156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2156)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c66e3e7d0f41a2f9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5096 (nuklear: nk__draw_list_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5096) · [LMX adapter: ui.lm2:2156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2156)

- [`ui\nk__draw_list_end`](../../docs/core_catalog/bindings/ui.lm2#L2174)

  **Call shape [`nk__draw_list_end`](../../docs/core_catalog/bindings/ui.lm2#L2174):**

  ```lm2
  ui\nuklear\nk__draw_list_end(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:9919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9919) · [LMX adapter: ui.lm2:2156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2156)

  Source: [nuklear.h:5098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5098) · [LMX adapter: ui.lm2:2156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2156) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:2156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2156)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fe1690feace5f35e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5098 (nuklear: nk__draw_list_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5098) · [LMX adapter: ui.lm2:2156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2156)

- [`ui\nk__draw_list_next`](../../docs/core_catalog/bindings/ui.lm2#L2151)

  **Call shape [`nk__draw_list_next`](../../docs/core_catalog/bindings/ui.lm2#L2151):**

  ```lm2
  ui\nuklear\nk__draw_list_next(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:9939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9939) · [LMX adapter: ui.lm2:2139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2139)

  Source: [nuklear.h:5097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5097) · [LMX adapter: ui.lm2:2139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2139) · [nuklear.h:5056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5056) · [LMX adapter: ui.lm2:2139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2139)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a4f45640f3264e72).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5097 (nuklear: nk__draw_list_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5097) · [LMX adapter: ui.lm2:2139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2139)

- [`ui\nk__draw_next`](../../docs/core_catalog/bindings/ui.lm2#L2134)

  # # nk__draw_next Increments the vertex draw command buffer iterator

  **Result:** vertex draw command pointer pointing to the end of the last vertex draw command inside the vertex draw command buffer

  **Call shape [`nk__draw_next`](../../docs/core_catalog/bindings/ui.lm2#L2134):**

  ```lm2
  ui\nuklear\nk__draw_next(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  const struct nk_draw_command* nk__draw_next(const struct nk_draw_command*, const struct nk_buffer*, const struct nk_context*);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:11184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-11184) · [LMX adapter: ui.lm2:2119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2119)

  Source: [nuklear.h:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1335) · [LMX adapter: ui.lm2:2119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2119) · [nuklear.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1352) · [LMX adapter: ui.lm2:2119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2119)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3dd132601429835f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1352 (nuklear: nk__draw_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1352) · [LMX adapter: ui.lm2:2119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2119)

- [`ui\nk_draw_list_init`](../../docs/core_catalog/bindings/ui.lm2#L8781)

  draw list

  **Call shape [`nk_draw_list_init`](../../docs/core_catalog/bindings/ui.lm2#L8781):**

  ```lm2
  ui\nuklear\nk_draw_list_init(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:9862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9862) · [LMX adapter: ui.lm2:8775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8775)

  Source: [nuklear.h:5090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5090) · [LMX adapter: ui.lm2:8775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8775) · [nuklear.h:5091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5091) · [LMX adapter: ui.lm2:8775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8775)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e7e11cfb4d43f71f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5091 (nuklear: nk_draw_list_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5091) · [LMX adapter: ui.lm2:8775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8775)

- [`ui\nk_draw_list_push_userdata`](../../docs/core_catalog/bindings/ui.lm2#L6929)

  **Call shape [`nk_draw_list_push_userdata`](../../docs/core_catalog/bindings/ui.lm2#L6929):**

  ```lm2
  ui\nuklear\nk_draw_list_push_userdata(input_arg1 input_userdata)
  ```

  **Implementation in header:** [nuklear.h:10064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10064) · [LMX adapter: ui.lm2:6922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6922)

  Source: [nuklear.h:5129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5129) · [LMX adapter: ui.lm2:6922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6922) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:6922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6922)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a8bcc23b4616dfcf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5129 (nuklear: nk_draw_list_push_userdata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5129) · [LMX adapter: ui.lm2:6922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6922)

- [`ui\nk_draw_list_setup`](../../docs/core_catalog/bindings/ui.lm2#L6955)

  **Call shape [`nk_draw_list_setup`](../../docs/core_catalog/bindings/ui.lm2#L6955):**

  ```lm2
  ui\nuklear\nk_draw_list_setup(input_arg1 input_arg2 input_cmds input_vertices input_elements input_line_aa input_shape_aa)
  ```

  **Implementation in header:** [nuklear.h:9875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9875) · [LMX adapter: ui.lm2:6934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6934)

  Source: [nuklear.h:5092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5092) · [LMX adapter: ui.lm2:6934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6934) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:6934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6934)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_54b9e1f98a7038cd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5092 (nuklear: nk_draw_list_setup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5092) · [LMX adapter: ui.lm2:6934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6934)

- [`ui\nk_push_custom`](../../docs/core_catalog/bindings/ui.lm2#L3059)

  **Call shape [`nk_push_custom`](../../docs/core_catalog/bindings/ui.lm2#L3059):**

  ```lm2
  ui\nuklear\nk_push_custom(input_arg1 input_arg2 input_arg3 input_usr)
  ```

  **Implementation in header:** [nuklear.h:9788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9788) · [LMX adapter: ui.lm2:3048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3048)

  Source: [nuklear.h:4919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4919) · [LMX adapter: ui.lm2:3048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3048) · [nuklear.h:4888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4888) · [LMX adapter: ui.lm2:3048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3048)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0c98889bf49eb63f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4919 (nuklear: nk_push_custom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4919) · [LMX adapter: ui.lm2:3048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3048)

- [`ui\nk_rule_horizontal`](../../docs/core_catalog/bindings/ui.lm2#L6580)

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

  **Call shape [`nk_rule_horizontal`](../../docs/core_catalog/bindings/ui.lm2#L6580):**

  ```lm2
  ui\nuklear\nk_rule_horizontal(input_ctx input_color input_rounding)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter       | Description
  ----------------|-------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21450) · [LMX adapter: ui.lm2:6570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6570)

  Source: [nuklear.h:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2151) · [LMX adapter: ui.lm2:6570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6570) · [nuklear.h:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2164) · [LMX adapter: ui.lm2:6570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6570)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b304b3cdf65b998a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2164 (nuklear: nk_rule_horizontal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2164) · [LMX adapter: ui.lm2:6570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6570)

- [`ui\nk_window_get_canvas`](../../docs/core_catalog/bindings/ui.lm2#L8297)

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

  **Call shape [`nk_window_get_canvas`](../../docs/core_catalog/bindings/ui.lm2#L8297):**

  ```lm2
  ui\nuklear\nk_window_get_canvas(input_ctx)
  ```

  <a id="worked-capi_11c04f70d2b9ff7c"></a>
  **LMX example · `nk_window_get_canvas`**

  Save the address returned by `nk_window_get_canvas` and check it before accessing the data.

  ```lm2
  @ui\nuklear\struct_nk_command_buffer: address := ui\nuklear\nk_window_get_canvas(ctx)
  int: hasAddress := address != 0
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

  **Implementation in header:** [nuklear.h:21168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21168) · [LMX adapter: ui.lm2:8289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8289)

  Source: [nuklear.h:1816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1816) · [LMX adapter: ui.lm2:8289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8289) · [nuklear.h:1833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1833) · [LMX adapter: ui.lm2:8289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8289)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_11c04f70d2b9ff7c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1833 (nuklear: nk_window_get_canvas)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1833) · [LMX adapter: ui.lm2:8289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8289)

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

- [`ui\mu_draw_control_text`](../../docs/core_catalog/bindings/ui.lm2#L186)

  **Call shape [`mu_draw_control_text`](../../docs/core_catalog/bindings/ui.lm2#L186):**

  ```lm2
  ui\microui\mu_draw_control_text(input_ctx input_str input_rect input_colorid input_opt)
  ```

  **C implementation:** [microui.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-652)

  Source: [microui.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-264) · [LMX adapter: ui.lm2:174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-174) · [microui.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-264) · [LMX adapter: ui.lm2:174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-174)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_c5d789809e7c95ec).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:264 (microui: mu_draw_control_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-264) · [LMX adapter: ui.lm2:174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-174)

- [`ui\mu_draw_text`](../../docs/core_catalog/bindings/ui.lm2#L372)

  **Call shape [`mu_draw_text`](../../docs/core_catalog/bindings/ui.lm2#L372):**

  ```lm2
  ui\microui\mu_draw_text(input_ctx input_font input_str input_len input_pos input_color)
  ```

  **C implementation:** [microui.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-485)

  Source: [microui.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-252) · [LMX adapter: ui.lm2:358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-358) · [microui.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-252) · [LMX adapter: ui.lm2:358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-358)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_0f5f7940de6338f7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:252 (microui: mu_draw_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-252) · [LMX adapter: ui.lm2:358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-358)

- [`ui\nk_contextual_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5206)

  **Call shape [`nk_contextual_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5206):**

  ```lm2
  ui\nuklear\nk_contextual_item_symbol_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:21898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21898) · [LMX adapter: ui.lm2:5185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5185)

  Source: [nuklear.h:3830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3830) · [LMX adapter: ui.lm2:5185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5185) · [nuklear.h:3830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3830) · [LMX adapter: ui.lm2:5185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d8b71a3df39fb06c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3830 (nuklear: nk_contextual_item_symbol_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3830) · [LMX adapter: ui.lm2:5185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5185)

- [`ui\nk_contextual_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5128)

  **Call shape [`nk_contextual_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5128):**

  ```lm2
  ui\nuklear\nk_contextual_item_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:21868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21868) · [LMX adapter: ui.lm2:5094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5094)

  Source: [nuklear.h:3831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3831) · [LMX adapter: ui.lm2:5094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5094) · [nuklear.h:3831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3831) · [LMX adapter: ui.lm2:5094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5094)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_41b6475d87ad1fc8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3831 (nuklear: nk_contextual_item_symbol_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3831) · [LMX adapter: ui.lm2:5094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5094)

- [`ui\nk_draw_list_add_text`](../../docs/core_catalog/bindings/ui.lm2#L6978)

  **Call shape [`nk_draw_list_add_text`](../../docs/core_catalog/bindings/ui.lm2#L6978):**

  ```lm2
  ui\nuklear\nk_draw_list_add_text(input_arg1 input_arg2 input_arg3 input_text input_len input_font_height input_arg7)
  ```

  **Implementation in header:** [nuklear.h:10981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10981) · [LMX adapter: ui.lm2:6960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6960)

  Source: [nuklear.h:5127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5127) · [LMX adapter: ui.lm2:6960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6960) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:6960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6960)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_aa191de0c8f3aed1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5127 (nuklear: nk_draw_list_add_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5127) · [LMX adapter: ui.lm2:6960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6960)

- [`ui\nk_draw_text`](../../docs/core_catalog/bindings/ui.lm2#L2993)

  **Call shape [`nk_draw_text`](../../docs/core_catalog/bindings/ui.lm2#L2993):**

  ```lm2
  ui\nuklear\nk_draw_text(input_arg1 input_arg2 input_text input_len input_arg5 input_arg6 input_arg7)
  ```

  **Implementation in header:** [nuklear.h:9811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9811) · [LMX adapter: ui.lm2:2975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2975)

  Source: [nuklear.h:4917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4917) · [LMX adapter: ui.lm2:2975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2975) · [nuklear.h:4888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4888) · [LMX adapter: ui.lm2:2975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2975)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5a66c1a1c724fe5b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4917 (nuklear: nk_draw_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4917) · [LMX adapter: ui.lm2:2975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2975)

- [`ui\nk_link_text_hover_underline`](../../docs/core_catalog/bindings/ui.lm2#L3788)

  **Call shape [`nk_link_text_hover_underline`](../../docs/core_catalog/bindings/ui.lm2#L3788):**

  ```lm2
  ui\nuklear\nk_link_text_hover_underline(input_arg1 input_title input_len input_align)
  ```

  **Implementation in header:** [nuklear.h:24566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24566) · [LMX adapter: ui.lm2:3767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3767)

  Source: [nuklear.h:3394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3394) · [LMX adapter: ui.lm2:3767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3767) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3767)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1534efba5304cc11).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3394 (nuklear: nk_link_text_hover_underline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3394) · [LMX adapter: ui.lm2:3767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3767)

- [`ui\nk_link_text_no_underline`](../../docs/core_catalog/bindings/ui.lm2#L3797)

  **Call shape [`nk_link_text_no_underline`](../../docs/core_catalog/bindings/ui.lm2#L3797):**

  ```lm2
  ui\nuklear\nk_link_text_no_underline(input_arg1 input_title input_len input_align)
  ```

  <a id="worked-capi_7c1a3190459d4c0a"></a>
  **LMX example · `nk_link_text_no_underline`**

  Record the answer from `nk_link_text_no_underline` and count true results.

  ```lm2
  int: matches := 0
  ui\nuklear\nk_bool: flag := ui\nuklear\nk_link_text_no_underline(inputStructNkContext1 title len align)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [nuklear.h:24578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24578) · [LMX adapter: ui.lm2:3767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3767)

  Source: [nuklear.h:3396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3396) · [LMX adapter: ui.lm2:3767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3767) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3767)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7c1a3190459d4c0a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3396 (nuklear: nk_link_text_no_underline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3396) · [LMX adapter: ui.lm2:3767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3767)

- [`ui\nk_link_text_underline`](../../docs/core_catalog/bindings/ui.lm2#L3816)

  **Call shape [`nk_link_text_underline`](../../docs/core_catalog/bindings/ui.lm2#L3816):**

  ```lm2
  ui\nuklear\nk_link_text_underline(input_arg1 input_title input_len input_align input_arg5)
  ```

  **Implementation in header:** [nuklear.h:24549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24549) · [LMX adapter: ui.lm2:3802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3802)

  Source: [nuklear.h:3392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3392) · [LMX adapter: ui.lm2:3802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3802) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3802)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2ae17296c103b0dc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3392 (nuklear: nk_link_text_underline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3392) · [LMX adapter: ui.lm2:3802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3802)

### Clipping and scrolling

Clipping bounds and scroll offsets determine the visible part of the content.

| Arguments | Purpose and use |
| --- | --- |
| `ctx` | The context containing the clipping-rectangle stack. Get reads its top; pop removes it. |
| `rect` | The new input rectangle for push_clip_rect. |

- [`ui\mu_get_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L735)

  **Call shape [`mu_get_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L735):**

  ```lm2
  ui\microui\mu_get_clip_rect(input_ctx)
  ```

  <a id="worked-capi_461d2d4ceb40b242"></a>
  **LMX example · `mu_get_clip_rect`**

  Collect the inputs of `mu_get_clip_rect` in one method description.

  ```lm2
  ReadMuGetClipRect:
      @ui\microui\mu_Context: ctx
      return: ui\microui\mu_Rect
      run:
          return: ui\microui\mu_get_clip_rect(ctx)
  ```

  Calling `run` yields a `mu_Rect` value that another method of the same input type can receive.

  **C implementation:** [microui.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-260)

  Source: [microui.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-229) · [LMX adapter: ui.lm2:730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-730)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_461d2d4ceb40b242).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:229 (microui: mu_get_clip_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-229) · [LMX adapter: ui.lm2:730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-730)

- [`ui\mu_pop_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L802)

  **Call shape [`mu_pop_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L802):**

  ```lm2
  ui\microui\mu_pop_clip_rect(input_ctx)
  ```

  **C implementation:** [microui.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-255)

  Source: [microui.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-228) · [LMX adapter: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_e40bc8f105fa114f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:228 (microui: mu_pop_clip_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-228) · [LMX adapter: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

- [`ui\mu_push_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L448)

  **Call shape [`mu_push_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L448):**

  ```lm2
  ui\microui\mu_push_clip_rect(input_ctx input_rect)
  ```

  **C implementation:** [microui.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-249)

  Source: [microui.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-227) · [LMX adapter: ui.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-442) · [microui.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-227) · [LMX adapter: ui.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-442)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_df4e3077e5acb394).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:227 (microui: mu_push_clip_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-227) · [LMX adapter: ui.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-442)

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

- [`ui\nk_button_image`](../../docs/core_catalog/bindings/ui.lm2#L6652)

  **Call shape [`nk_button_image`](../../docs/core_catalog/bindings/ui.lm2#L6652):**

  ```lm2
  ui\nuklear\nk_button_image(input_arg1 input_img)
  ```

  <a id="worked-capi_669a3ac3f8f755da"></a>
  **LMX example · `nk_button_image`**

  Record the answer from `nk_button_image` and count true results.

  ```lm2
  int: matches := 0
  ui\nuklear\nk_bool: flag := ui\nuklear\nk_button_image(inputStructNkContext1 img)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [nuklear.h:25513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25513) · [LMX adapter: ui.lm2:6643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6643)

  Source: [nuklear.h:3409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3409) · [LMX adapter: ui.lm2:6643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6643) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6643)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_669a3ac3f8f755da).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3409 (nuklear: nk_button_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3409) · [LMX adapter: ui.lm2:6643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6643)

- [`ui\nk_button_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6820)

  **Call shape [`nk_button_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6820):**

  ```lm2
  ui\nuklear\nk_button_image_label(input_arg1 input_img input_arg3 input_text_alignment)
  ```

  **Implementation in header:** [nuklear.h:25600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25600) · [LMX adapter: ui.lm2:6807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6807)

  Source: [nuklear.h:3412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3412) · [LMX adapter: ui.lm2:6807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6807) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6807)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d2ca9534610702bb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3412 (nuklear: nk_button_image_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3412) · [LMX adapter: ui.lm2:6807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6807)

- [`ui\nk_button_image_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L6215)

  **Call shape [`nk_button_image_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L6215):**

  ```lm2
  ui\nuklear\nk_button_image_label_styled(input_arg1 input_arg2 input_img input_arg4 input_text_alignment)
  ```

  **Implementation in header:** [nuklear.h:25605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25605) · [LMX adapter: ui.lm2:6199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6199)

  Source: [nuklear.h:3420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3420) · [LMX adapter: ui.lm2:6199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6199) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6199)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a53d326aed207009).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3420 (nuklear: nk_button_image_label_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3420) · [LMX adapter: ui.lm2:6199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6199)

- [`ui\nk_button_image_styled`](../../docs/core_catalog/bindings/ui.lm2#L6255)

  **Call shape [`nk_button_image_styled`](../../docs/core_catalog/bindings/ui.lm2#L6255):**

  ```lm2
  ui\nuklear\nk_button_image_styled(input_arg1 input_arg2 input_img)
  ```

  **Implementation in header:** [nuklear.h:25487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25487) · [LMX adapter: ui.lm2:6243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6243)

  Source: [nuklear.h:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3417) · [LMX adapter: ui.lm2:6243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6243) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6243)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_dd62c03b54494562).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3417 (nuklear: nk_button_image_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3417) · [LMX adapter: ui.lm2:6243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6243)

- [`ui\nk_button_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6721)

  **Call shape [`nk_button_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6721):**

  ```lm2
  ui\nuklear\nk_button_image_text(input_arg1 input_img input_arg3 input_arg4 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:25595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25595) · [LMX adapter: ui.lm2:6706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6706)

  Source: [nuklear.h:3413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3413) · [LMX adapter: ui.lm2:6706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6706) · [nuklear.h:3413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3413) · [LMX adapter: ui.lm2:6706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6706)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0a79b53754dffbc6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3413 (nuklear: nk_button_image_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3413) · [LMX adapter: ui.lm2:6706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6706)

- [`ui\nk_button_image_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L6238)

  **Call shape [`nk_button_image_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L6238):**

  ```lm2
  ui\nuklear\nk_button_image_text_styled(input_arg1 input_arg2 input_img input_arg4 input_arg5 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:25567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25567) · [LMX adapter: ui.lm2:6220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6220)

  Source: [nuklear.h:3421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3421) · [LMX adapter: ui.lm2:6220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6220) · [nuklear.h:3421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3421) · [LMX adapter: ui.lm2:6220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6220)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f1ee757b274b5182).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3421 (nuklear: nk_button_image_text_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3421) · [LMX adapter: ui.lm2:6220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6220)

- [`ui\nk_button_symbol`](../../docs/core_catalog/bindings/ui.lm2#L5089)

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

  **Call shape [`nk_button_symbol`](../../docs/core_catalog/bindings/ui.lm2#L5089):**

  ```lm2
  ui\nuklear\nk_button_symbol(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:25480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25480) · [LMX adapter: ui.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5081)

  Source: [nuklear.h:3408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3408) · [LMX adapter: ui.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5081) · [overview.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-229)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_190b7df37937f621).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3408 (nuklear: nk_button_symbol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3408) · [LMX adapter: ui.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5081)

- [`ui\nk_button_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5231)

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

  **Call shape [`nk_button_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5231):**

  ```lm2
  ui\nuklear\nk_button_symbol_label(input_arg1 input_arg2 input_arg3 input_text_alignment)
  ```

  **Implementation in header:** [nuklear.h:25555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25555) · [LMX adapter: ui.lm2:5219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5219)

  Source: [nuklear.h:3410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3410) · [LMX adapter: ui.lm2:5219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5219) · [overview.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-252)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6116f36634073d55).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3410 (nuklear: nk_button_symbol_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3410) · [LMX adapter: ui.lm2:5219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5219)

- [`ui\nk_button_symbol_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L6178)

  **Call shape [`nk_button_symbol_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L6178):**

  ```lm2
  ui\nuklear\nk_button_symbol_label_styled(input_ctx input_style input_symbol input_title input_align)
  ```

  **Implementation in header:** [nuklear.h:25560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25560) · [LMX adapter: ui.lm2:6164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6164)

  Source: [nuklear.h:3419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3419) · [LMX adapter: ui.lm2:6164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6164) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6164)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_385de5a965399f1b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3419 (nuklear: nk_button_symbol_label_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3419) · [LMX adapter: ui.lm2:6164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6164)

- [`ui\nk_button_symbol_styled`](../../docs/core_catalog/bindings/ui.lm2#L6194)

  **Call shape [`nk_button_symbol_styled`](../../docs/core_catalog/bindings/ui.lm2#L6194):**

  ```lm2
  ui\nuklear\nk_button_symbol_styled(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:25455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25455) · [LMX adapter: ui.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6183)

  Source: [nuklear.h:3416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3416) · [LMX adapter: ui.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6183) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6183)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e27ea3ac1b836cde).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3416 (nuklear: nk_button_symbol_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3416) · [LMX adapter: ui.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6183)

- [`ui\nk_button_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5108)

  **Call shape [`nk_button_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5108):**

  ```lm2
  ui\nuklear\nk_button_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:25548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25548) · [LMX adapter: ui.lm2:5094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5094)

  Source: [nuklear.h:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3411) · [LMX adapter: ui.lm2:5094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5094) · [nuklear.h:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3411) · [LMX adapter: ui.lm2:5094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5094)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f84ab1d01417d6ac).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3411 (nuklear: nk_button_symbol_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3411) · [LMX adapter: ui.lm2:5094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5094)

- [`ui\nk_button_symbol_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L6159)

  **Call shape [`nk_button_symbol_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L6159):**

  ```lm2
  ui\nuklear\nk_button_symbol_text_styled(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:25520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25520) · [LMX adapter: ui.lm2:6142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6142)

  Source: [nuklear.h:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3418) · [LMX adapter: ui.lm2:6142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6142) · [nuklear.h:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3418) · [LMX adapter: ui.lm2:6142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6142)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ac6fe29bf7bb8123).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3418 (nuklear: nk_button_symbol_text_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3418) · [LMX adapter: ui.lm2:6142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6142)

- [`ui\nk_combo_begin_image`](../../docs/core_catalog/bindings/ui.lm2#L6891)

  **Call shape [`nk_combo_begin_image`](../../docs/core_catalog/bindings/ui.lm2#L6891):**

  ```lm2
  ui\nuklear\nk_combo_begin_image(input_arg1 input_img input_size)
  ```

  **Implementation in header:** [nuklear.h:30786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30786) · [LMX adapter: ui.lm2:6880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6880)

  Source: [nuklear.h:3809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3809) · [LMX adapter: ui.lm2:6880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6880) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6880)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ea7cea38a829a87b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3809 (nuklear: nk_combo_begin_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3809) · [LMX adapter: ui.lm2:6880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6880)

- [`ui\nk_combo_begin_image_label`](../../docs/core_catalog/bindings/ui.lm2#L4628)

  **Call shape [`nk_combo_begin_image_label`](../../docs/core_catalog/bindings/ui.lm2#L4628):**

  ```lm2
  ui\nuklear\nk_combo_begin_image_label(input_arg1 input_selected input_arg3 input_size)
  ```

  **Implementation in header:** [nuklear.h:30992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30992) · [LMX adapter: ui.lm2:4615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4615)

  Source: [nuklear.h:3810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3810) · [LMX adapter: ui.lm2:4615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4615) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4615)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d80b5d5560be332c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3810 (nuklear: nk_combo_begin_image_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3810) · [LMX adapter: ui.lm2:4615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4615)

- [`ui\nk_combo_begin_image_text`](../../docs/core_catalog/bindings/ui.lm2#L4112)

  **Call shape [`nk_combo_begin_image_text`](../../docs/core_catalog/bindings/ui.lm2#L4112):**

  ```lm2
  ui\nuklear\nk_combo_begin_image_text(input_arg1 input_selected input_arg3 input_arg4 input_size)
  ```

  **Implementation in header:** [nuklear.h:30877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30877) · [LMX adapter: ui.lm2:4097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4097)

  Source: [nuklear.h:3811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3811) · [LMX adapter: ui.lm2:4097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4097) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4097)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0b24cd258c5fb79a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3811 (nuklear: nk_combo_begin_image_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3811) · [LMX adapter: ui.lm2:4097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4097)

- [`ui\nk_combo_begin_symbol`](../../docs/core_catalog/bindings/ui.lm2#L5284)

  **Call shape [`nk_combo_begin_symbol`](../../docs/core_catalog/bindings/ui.lm2#L5284):**

  ```lm2
  ui\nuklear\nk_combo_begin_symbol(input_arg1 input_arg2 input_size)
  ```

  **Implementation in header:** [nuklear.h:30583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30583) · [LMX adapter: ui.lm2:5274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5274)

  Source: [nuklear.h:3806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3806) · [LMX adapter: ui.lm2:5274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5274) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5274)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fb415f2398271656).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3806 (nuklear: nk_combo_begin_symbol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3806) · [LMX adapter: ui.lm2:5274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5274)

- [`ui\nk_combo_begin_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L3424)

  **Call shape [`nk_combo_begin_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L3424):**

  ```lm2
  ui\nuklear\nk_combo_begin_symbol_label(input_arg1 input_selected input_arg3 input_size)
  ```

  **Implementation in header:** [nuklear.h:30986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30986) · [LMX adapter: ui.lm2:3412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3412)

  Source: [nuklear.h:3807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3807) · [LMX adapter: ui.lm2:3412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3412) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3412)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_674e8a21940c1e43).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3807 (nuklear: nk_combo_begin_symbol_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3807) · [LMX adapter: ui.lm2:3412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3412)

- [`ui\nk_combo_begin_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L3571)

  **Call shape [`nk_combo_begin_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L3571):**

  ```lm2
  ui\nuklear\nk_combo_begin_symbol_text(input_arg1 input_selected input_arg3 input_arg4 input_size)
  ```

  **Implementation in header:** [nuklear.h:30679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30679) · [LMX adapter: ui.lm2:3557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3557)

  Source: [nuklear.h:3808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3808) · [LMX adapter: ui.lm2:3557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3557) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3557)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_33852513f11ea04c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3808 (nuklear: nk_combo_begin_symbol_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3808) · [LMX adapter: ui.lm2:3557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3557)

- [`ui\nk_combo_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6783)

  **Call shape [`nk_combo_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6783):**

  ```lm2
  ui\nuklear\nk_combo_item_image_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:31014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31014) · [LMX adapter: ui.lm2:6770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6770)

  Source: [nuklear.h:3814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3814) · [LMX adapter: ui.lm2:6770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6770) · [nuklear.h:3814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3814) · [LMX adapter: ui.lm2:6770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6770)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_696855704329b567).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3814 (nuklear: nk_combo_item_image_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3814) · [LMX adapter: ui.lm2:6770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6770)

- [`ui\nk_combo_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6672)

  **Call shape [`nk_combo_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6672):**

  ```lm2
  ui\nuklear\nk_combo_item_image_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:31008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31008) · [LMX adapter: ui.lm2:6657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6657)

  Source: [nuklear.h:3815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3815) · [LMX adapter: ui.lm2:6657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6657) · [nuklear.h:3815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3815) · [LMX adapter: ui.lm2:6657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6657)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ff7e9f3842714c00).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3815 (nuklear: nk_combo_item_image_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3815) · [LMX adapter: ui.lm2:6657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6657)

- [`ui\nk_combo_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5197)

  **Call shape [`nk_combo_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5197):**

  ```lm2
  ui\nuklear\nk_combo_item_symbol_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:31026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31026) · [LMX adapter: ui.lm2:5185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5185)

  Source: [nuklear.h:3816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3816) · [LMX adapter: ui.lm2:5185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5185) · [nuklear.h:3816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3816) · [LMX adapter: ui.lm2:5185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ec0b7c1c7e97e77e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3816 (nuklear: nk_combo_item_symbol_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3816) · [LMX adapter: ui.lm2:5185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5185)

- [`ui\nk_combo_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5118)

  **Call shape [`nk_combo_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5118):**

  ```lm2
  ui\nuklear\nk_combo_item_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:31020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31020) · [LMX adapter: ui.lm2:5094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5094)

  Source: [nuklear.h:3817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3817) · [LMX adapter: ui.lm2:5094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5094) · [nuklear.h:3817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3817) · [LMX adapter: ui.lm2:5094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5094)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_12e67b14eceeb38b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3817 (nuklear: nk_combo_item_symbol_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3817) · [LMX adapter: ui.lm2:5094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5094)

- [`ui\nk_input_has_mouse_click_in_button_rect`](../../docs/core_catalog/bindings/ui.lm2#L2236)

  **Call shape [`nk_input_has_mouse_click_in_button_rect`](../../docs/core_catalog/bindings/ui.lm2#L2236):**

  ```lm2
  ui\nuklear\nk_input_has_mouse_click_in_button_rect(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:18442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18442) · [LMX adapter: ui.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2226)

  Source: [nuklear.h:4962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4962) · [LMX adapter: ui.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2226) · [nuklear.h:4955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4955) · [LMX adapter: ui.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2226)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d5df41636853b6eb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4962 (nuklear: nk_input_has_mouse_click_in_button_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4962) · [LMX adapter: ui.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2226)

- [`ui\nk_menu_begin_image`](../../docs/core_catalog/bindings/ui.lm2#L4611)

  **Call shape [`nk_menu_begin_image`](../../docs/core_catalog/bindings/ui.lm2#L4611):**

  ```lm2
  ui\nuklear\nk_menu_begin_image(input_arg1 input_arg2 input_arg3 input_size)
  ```

  **Implementation in header:** [nuklear.h:22093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22093) · [LMX adapter: ui.lm2:4598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4598)

  Source: [nuklear.h:3862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3862) · [LMX adapter: ui.lm2:4598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4598) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4598)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_28eecd3368adbfe7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3862 (nuklear: nk_menu_begin_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3862) · [LMX adapter: ui.lm2:4598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4598)

- [`ui\nk_menu_begin_image_label`](../../docs/core_catalog/bindings/ui.lm2#L4409)

  **Call shape [`nk_menu_begin_image_label`](../../docs/core_catalog/bindings/ui.lm2#L4409):**

  ```lm2
  ui\nuklear\nk_menu_begin_image_label(input_arg1 input_arg2 input_align input_arg4 input_size)
  ```

  **Implementation in header:** [nuklear.h:22169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22169) · [LMX adapter: ui.lm2:4394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4394)

  Source: [nuklear.h:3864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3864) · [LMX adapter: ui.lm2:4394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4394) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4394)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_87e2c9e27229c15e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3864 (nuklear: nk_menu_begin_image_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3864) · [LMX adapter: ui.lm2:4394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4394)

- [`ui\nk_menu_begin_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3933)

  **Call shape [`nk_menu_begin_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3933):**

  ```lm2
  ui\nuklear\nk_menu_begin_image_text(input_arg1 input_arg2 input_arg3 input_align input_arg5 input_size)
  ```

  **Implementation in header:** [nuklear.h:22143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22143) · [LMX adapter: ui.lm2:3916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3916)

  Source: [nuklear.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3863) · [LMX adapter: ui.lm2:3916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3916) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3916)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_939c584234419add).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3863 (nuklear: nk_menu_begin_image_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3863) · [LMX adapter: ui.lm2:3916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3916)

- [`ui\nk_menu_begin_symbol`](../../docs/core_catalog/bindings/ui.lm2#L3408)

  **Call shape [`nk_menu_begin_symbol`](../../docs/core_catalog/bindings/ui.lm2#L3408):**

  ```lm2
  ui\nuklear\nk_menu_begin_symbol(input_arg1 input_arg2 input_arg3 input_size)
  ```

  **Implementation in header:** [nuklear.h:22118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22118) · [LMX adapter: ui.lm2:3396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3396)

  Source: [nuklear.h:3865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3865) · [LMX adapter: ui.lm2:3396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3396) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3396)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1cd4507be05780e6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3865 (nuklear: nk_menu_begin_symbol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3865) · [LMX adapter: ui.lm2:3396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3396)

- [`ui\nk_menu_begin_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4323)

  **Call shape [`nk_menu_begin_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4323):**

  ```lm2
  ui\nuklear\nk_menu_begin_symbol_label(input_arg1 input_arg2 input_align input_arg4 input_size)
  ```

  **Implementation in header:** [nuklear.h:22201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22201) · [LMX adapter: ui.lm2:4309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4309)

  Source: [nuklear.h:3867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3867) · [LMX adapter: ui.lm2:4309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4309) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4309)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_366f9f7bcf3ae631).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3867 (nuklear: nk_menu_begin_symbol_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3867) · [LMX adapter: ui.lm2:4309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4309)

- [`ui\nk_menu_begin_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L3837)

  **Call shape [`nk_menu_begin_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L3837):**

  ```lm2
  ui\nuklear\nk_menu_begin_symbol_text(input_arg1 input_arg2 input_arg3 input_align input_arg5 input_size)
  ```

  **Implementation in header:** [nuklear.h:22175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22175) · [LMX adapter: ui.lm2:3821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3821)

  Source: [nuklear.h:3866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3866) · [LMX adapter: ui.lm2:3821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3821) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3821)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4d675b963e750088).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3866 (nuklear: nk_menu_begin_symbol_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3866) · [LMX adapter: ui.lm2:3821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3821)

- [`ui\nk_menu_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6803)

  **Call shape [`nk_menu_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6803):**

  ```lm2
  ui\nuklear\nk_menu_item_image_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:22217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22217) · [LMX adapter: ui.lm2:6770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6770)

  Source: [nuklear.h:3870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3870) · [LMX adapter: ui.lm2:6770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6770) · [nuklear.h:3870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3870) · [LMX adapter: ui.lm2:6770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6770)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f96446b2f3315ba3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3870 (nuklear: nk_menu_item_image_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3870) · [LMX adapter: ui.lm2:6770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6770)

- [`ui\nk_menu_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6702)

  **Call shape [`nk_menu_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6702):**

  ```lm2
  ui\nuklear\nk_menu_item_image_text(input_arg1 input_arg2 input_arg3 input_len input_alignment)
  ```

  **Implementation in header:** [nuklear.h:22223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22223) · [LMX adapter: ui.lm2:6676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6676)

  Source: [nuklear.h:3871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3871) · [LMX adapter: ui.lm2:6676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6676) · [nuklear.h:3871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3871) · [LMX adapter: ui.lm2:6676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6676)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_44dc2e0f494c05e5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3871 (nuklear: nk_menu_item_image_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3871) · [LMX adapter: ui.lm2:6676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6676)

- [`ui\nk_menu_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5215)

  **Call shape [`nk_menu_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5215):**

  ```lm2
  ui\nuklear\nk_menu_item_symbol_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:22233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22233) · [LMX adapter: ui.lm2:5185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5185)

  Source: [nuklear.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3873) · [LMX adapter: ui.lm2:5185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5185) · [nuklear.h:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3873) · [LMX adapter: ui.lm2:5185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9d077bcb64a9a864).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3873 (nuklear: nk_menu_item_symbol_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3873) · [LMX adapter: ui.lm2:5185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5185)

- [`ui\nk_menu_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5138)

  **Call shape [`nk_menu_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5138):**

  ```lm2
  ui\nuklear\nk_menu_item_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:22228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22228) · [LMX adapter: ui.lm2:5094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5094)

  Source: [nuklear.h:3872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3872) · [LMX adapter: ui.lm2:5094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5094) · [nuklear.h:3872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3872) · [LMX adapter: ui.lm2:5094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5094)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3307bd533382ecbf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3872 (nuklear: nk_menu_item_symbol_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3872) · [LMX adapter: ui.lm2:5094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5094)

- [`ui\nk_select_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6840)

  **Call shape [`nk_select_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6840):**

  ```lm2
  ui\nuklear\nk_select_image_label(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  **Implementation in header:** [nuklear.h:26362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26362) · [LMX adapter: ui.lm2:6825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6825)

  Source: [nuklear.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3468) · [LMX adapter: ui.lm2:6825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6825) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6825)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_bc7cd47094929870).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3468 (nuklear: nk_select_image_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3468) · [LMX adapter: ui.lm2:6825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6825)

- [`ui\nk_select_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6743)

  **Call shape [`nk_select_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6743):**

  ```lm2
  ui\nuklear\nk_select_image_text(input_arg1 input_arg2 input_arg3 input_arg4 input_align input_value)
  ```

  **Implementation in header:** [nuklear.h:26367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26367) · [LMX adapter: ui.lm2:6726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6726)

  Source: [nuklear.h:3469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3469) · [LMX adapter: ui.lm2:6726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6726) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6726)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e21860d3cf741265).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3469 (nuklear: nk_select_image_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3469) · [LMX adapter: ui.lm2:6726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6726)

- [`ui\nk_select_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5250)

  **Call shape [`nk_select_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5250):**

  ```lm2
  ui\nuklear\nk_select_symbol_label(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  **Implementation in header:** [nuklear.h:26379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26379) · [LMX adapter: ui.lm2:5236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5236)

  Source: [nuklear.h:3470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3470) · [LMX adapter: ui.lm2:5236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5236) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5236)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8acc460ed6ad5bef).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3470 (nuklear: nk_select_symbol_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3470) · [LMX adapter: ui.lm2:5236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5236)

- [`ui\nk_select_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5159)

  **Call shape [`nk_select_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5159):**

  ```lm2
  ui\nuklear\nk_select_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_align input_value)
  ```

  **Implementation in header:** [nuklear.h:26373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26373) · [LMX adapter: ui.lm2:5143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5143)

  Source: [nuklear.h:3471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3471) · [LMX adapter: ui.lm2:5143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5143) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5143)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_124fe27d38804293).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3471 (nuklear: nk_select_symbol_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3471) · [LMX adapter: ui.lm2:5143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5143)

- [`ui\nk_selectable_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6860)

  **Call shape [`nk_selectable_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6860):**

  ```lm2
  ui\nuklear\nk_selectable_image_label(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  **Implementation in header:** [nuklear.h:26353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26353) · [LMX adapter: ui.lm2:6845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6845)

  Source: [nuklear.h:3461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3461) · [LMX adapter: ui.lm2:6845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6845) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6845)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_38b4cb85e8ee2d69).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3461 (nuklear: nk_selectable_image_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3461) · [LMX adapter: ui.lm2:6845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6845)

- [`ui\nk_selectable_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6765)

  **Call shape [`nk_selectable_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6765):**

  ```lm2
  ui\nuklear\nk_selectable_image_text(input_arg1 input_arg2 input_arg3 input_arg4 input_align input_value)
  ```

  **Implementation in header:** [nuklear.h:26281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26281) · [LMX adapter: ui.lm2:6748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6748)

  Source: [nuklear.h:3462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3462) · [LMX adapter: ui.lm2:6748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6748) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6748)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f01d4142f75808a6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3462 (nuklear: nk_selectable_image_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3462) · [LMX adapter: ui.lm2:6748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6748)

- [`ui\nk_selectable_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5269)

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

  **Call shape [`nk_selectable_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5269):**

  ```lm2
  ui\nuklear\nk_selectable_symbol_label(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  **Implementation in header:** [nuklear.h:26339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26339) · [LMX adapter: ui.lm2:5255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5255)

  Source: [nuklear.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3463) · [LMX adapter: ui.lm2:5255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5255) · [overview.c:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-1122)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_72e0edde69be8ebb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3463 (nuklear: nk_selectable_symbol_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3463) · [LMX adapter: ui.lm2:5255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5255)

- [`ui\nk_selectable_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5180)

  **Call shape [`nk_selectable_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L5180):**

  ```lm2
  ui\nuklear\nk_selectable_symbol_text(input_arg1 input_arg2 input_arg3 input_arg4 input_align input_value)
  ```

  **Implementation in header:** [nuklear.h:26310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26310) · [LMX adapter: ui.lm2:5164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5164)

  Source: [nuklear.h:3464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3464) · [LMX adapter: ui.lm2:5164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5164) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5164)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a0a62d2beefa78e7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3464 (nuklear: nk_selectable_symbol_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3464) · [LMX adapter: ui.lm2:5164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5164)

- [`ui\nk_tree_element_image_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5429)

  **Call shape [`nk_tree_element_image_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5429):**

  ```lm2
  ui\nuklear\nk_tree_element_image_push_hashed(input_arg1 input_arg2 input_arg3 input_title input_initial_state input_selected input_hash input_len input_seed)
  ```

  **Implementation in header:** [nuklear.h:23357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23357) · [LMX adapter: ui.lm2:5406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5406)

  Source: [nuklear.h:3285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3285) · [LMX adapter: ui.lm2:5406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5406) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5406)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8c873117540aa331).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3285 (nuklear: nk_tree_element_image_push_hashed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3285) · [LMX adapter: ui.lm2:5406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5406)

- [`ui\nk_tree_image_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5460)

  # # nk_tree_image_push_hashed Start a collapsible UI section with internal state management with full control over internal unique ID used to store state ```c nk_bool nk_tree_image_push_hashed(struct nk_context*, enum nk_tree_type, struct nk_image, const char *title, enum nk_collapse_states initial_state, const char *hash, int len,int seed); ```

  **Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

  **Call shape [`nk_tree_image_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5460):**

  ```lm2
  ui\nuklear\nk_tree_image_push_hashed(input_arg1 input_arg2 input_arg3 input_title input_initial_state input_hash input_len input_seed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:23200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23200) · [LMX adapter: ui.lm2:5434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5434)

  Source: [nuklear.h:3196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3196) · [LMX adapter: ui.lm2:5434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5434) · [nuklear.h:3217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3217) · [LMX adapter: ui.lm2:5434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5434)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_79dac62e85860ae5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3217 (nuklear: nk_tree_image_push_hashed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3217) · [LMX adapter: ui.lm2:5434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5434)

- [`ui\nk_tree_state_image_push`](../../docs/core_catalog/bindings/ui.lm2#L5401)

  # # nk_tree_state_image_push Start a collapsible UI section with image and label header and external state management ```c nk_bool nk_tree_state_image_push(struct nk_context*, enum nk_tree_type, struct nk_image, const char *title, enum nk_collapse_states *state); ```

  **Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

  **Call shape [`nk_tree_state_image_push`](../../docs/core_catalog/bindings/ui.lm2#L5401):**

  ```lm2
  ui\nuklear\nk_tree_state_image_push(input_arg1 input_arg2 input_arg3 input_title input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:23168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23168) · [LMX adapter: ui.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5382)

  Source: [nuklear.h:3250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3250) · [LMX adapter: ui.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5382) · [nuklear.h:3267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3267) · [LMX adapter: ui.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5382)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1b34de6b30d66330).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3267 (nuklear: nk_tree_state_image_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3267) · [LMX adapter: ui.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5382)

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

- [`ui\nk_contextual_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6793)

  **Call shape [`nk_contextual_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L6793):**

  ```lm2
  ui\nuklear\nk_contextual_item_image_label(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:21862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21862) · [LMX adapter: ui.lm2:6770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6770)

  Source: [nuklear.h:3828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3828) · [LMX adapter: ui.lm2:6770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6770) · [nuklear.h:3828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3828) · [LMX adapter: ui.lm2:6770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6770)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d8ad3cca82ac1055).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3828 (nuklear: nk_contextual_item_image_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3828) · [LMX adapter: ui.lm2:6770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6770)

- [`ui\nk_contextual_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6691)

  **Call shape [`nk_contextual_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L6691):**

  ```lm2
  ui\nuklear\nk_contextual_item_image_text(input_arg1 input_arg2 input_arg3 input_len input_alignment)
  ```

  **Implementation in header:** [nuklear.h:21832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21832) · [LMX adapter: ui.lm2:6676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6676)

  Source: [nuklear.h:3829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3829) · [LMX adapter: ui.lm2:6676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6676) · [nuklear.h:3829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3829) · [LMX adapter: ui.lm2:6676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6676)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4c0f1d15c5b96306).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3829 (nuklear: nk_contextual_item_image_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3829) · [LMX adapter: ui.lm2:6676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6676)

- [`ui\nk_draw_image`](../../docs/core_catalog/bindings/ui.lm2#L3093)

  misc

  **Call shape [`nk_draw_image`](../../docs/core_catalog/bindings/ui.lm2#L3093):**

  ```lm2
  ui\nuklear\nk_draw_image(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Implementation in header:** [nuklear.h:9688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9688) · [LMX adapter: ui.lm2:3080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3080)

  Source: [nuklear.h:4914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4914) · [LMX adapter: ui.lm2:3080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3080) · [nuklear.h:4915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4915) · [LMX adapter: ui.lm2:3080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3080)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b64894638a7f16a5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4915 (nuklear: nk_draw_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4915) · [LMX adapter: ui.lm2:3080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3080)

- [`ui\nk_draw_list_add_image`](../../docs/core_catalog/bindings/ui.lm2#L7066)

  misc

  **Call shape [`nk_draw_list_add_image`](../../docs/core_catalog/bindings/ui.lm2#L7066):**

  ```lm2
  ui\nuklear\nk_draw_list_add_image(input_arg1 input_texture input_rect input_arg4)
  ```

  **Implementation in header:** [nuklear.h:10960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10960) · [LMX adapter: ui.lm2:7053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7053)

  Source: [nuklear.h:5125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5125) · [LMX adapter: ui.lm2:7053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7053) · [nuklear.h:5126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5126) · [LMX adapter: ui.lm2:7053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7053)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_98ced45ee9bfddb6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5126 (nuklear: nk_draw_list_add_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5126) · [LMX adapter: ui.lm2:7053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7053)

- [`ui\nk_draw_nine_slice`](../../docs/core_catalog/bindings/ui.lm2#L3075)

  **Call shape [`nk_draw_nine_slice`](../../docs/core_catalog/bindings/ui.lm2#L3075):**

  ```lm2
  ui\nuklear\nk_draw_nine_slice(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Implementation in header:** [nuklear.h:9711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9711) · [LMX adapter: ui.lm2:3064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3064)

  Source: [nuklear.h:4916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4916) · [LMX adapter: ui.lm2:3064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3064) · [nuklear.h:4888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4888) · [LMX adapter: ui.lm2:3064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3064)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_205f2a48aebfe093).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4916 (nuklear: nk_draw_nine_slice)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4916) · [LMX adapter: ui.lm2:3064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3064)

- [`ui\nk_image`](../../docs/core_catalog/bindings/ui.lm2#L6639)

  **Call shape [`nk_image`](../../docs/core_catalog/bindings/ui.lm2#L6639):**

  ```lm2
  ui\nuklear\nk_image(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:24718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24718) · [LMX adapter: ui.lm2:6631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6631)

  Source: [nuklear.h:3364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3364) · [LMX adapter: ui.lm2:6631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6631) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6631)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7e2746b8228d7724).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3364 (nuklear: nk_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3364) · [LMX adapter: ui.lm2:6631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6631)

- [`ui\nk_image_color`](../../docs/core_catalog/bindings/ui.lm2#L6875)

  **Call shape [`nk_image_color`](../../docs/core_catalog/bindings/ui.lm2#L6875):**

  ```lm2
  ui\nuklear\nk_image_color(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:24733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24733) · [LMX adapter: ui.lm2:6865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6865)

  Source: [nuklear.h:3365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3365) · [LMX adapter: ui.lm2:6865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6865) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6865)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_27604de57003ef01).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3365 (nuklear: nk_image_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3365) · [LMX adapter: ui.lm2:6865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6865)

- [`ui\nk_image_handle`](../../docs/core_catalog/bindings/ui.lm2#L7977)

  **Call shape [`nk_image_handle`](../../docs/core_catalog/bindings/ui.lm2#L7977):**

  ```lm2
  ui\nuklear\nk_image_handle(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:24672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24672) · [LMX adapter: ui.lm2:7972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7972)

  Source: [nuklear.h:4023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4023) · [LMX adapter: ui.lm2:7972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7972) · [nuklear.h:24672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24672) · [LMX adapter: ui.lm2:7972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7972)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_08caa56742bf1d25).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4023 (nuklear: nk_image_handle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4023) · [LMX adapter: ui.lm2:7972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7972)

- [`ui\nk_image_id`](../../docs/core_catalog/bindings/ui.lm2#L1435)

  **Call shape [`nk_image_id`](../../docs/core_catalog/bindings/ui.lm2#L1435):**

  ```lm2
  ui\nuklear\nk_image_id(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:24699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24699) · [LMX adapter: ui.lm2:1430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1430)

  Source: [nuklear.h:4025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4025) · [LMX adapter: ui.lm2:1430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1430) · [nuklear.h:4025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4025) · [LMX adapter: ui.lm2:1430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1430)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3271304776b223c3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4025 (nuklear: nk_image_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4025) · [LMX adapter: ui.lm2:1430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1430)

- [`ui\nk_image_is_subimage`](../../docs/core_catalog/bindings/ui.lm2#L8404)

  **Call shape [`nk_image_is_subimage`](../../docs/core_catalog/bindings/ui.lm2#L8404):**

  ```lm2
  ui\nuklear\nk_image_is_subimage(input_img)
  ```

  **Implementation in header:** [nuklear.h:24712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24712) · [LMX adapter: ui.lm2:8398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8398)

  Source: [nuklear.h:4026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4026) · [LMX adapter: ui.lm2:8398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8398) · [nuklear.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-465) · [LMX adapter: ui.lm2:8398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8398)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_17d4d056724d1516).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4026 (nuklear: nk_image_is_subimage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4026) · [LMX adapter: ui.lm2:8398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8398)

- [`ui\nk_image_ptr`](../../docs/core_catalog/bindings/ui.lm2#L8117)

  **Call shape [`nk_image_ptr`](../../docs/core_catalog/bindings/ui.lm2#L8117):**

  ```lm2
  ui\nuklear\nk_image_ptr(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:24685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24685) · [LMX adapter: ui.lm2:8112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8112)

  Source: [nuklear.h:4024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4024) · [LMX adapter: ui.lm2:8112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8112) · [nuklear.h:4024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4024) · [LMX adapter: ui.lm2:8112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8112)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_06ec17d396adfa6e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4024 (nuklear: nk_image_ptr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4024) · [LMX adapter: ui.lm2:8112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8112)

- [`ui\nk_nine_slice_handle`](../../docs/core_catalog/bindings/ui.lm2#L1729)

  **Call shape [`nk_nine_slice_handle`](../../docs/core_catalog/bindings/ui.lm2#L1729):**

  ```lm2
  ui\nuklear\nk_nine_slice_handle(input_arg1 input_l input_t input_r input_b)
  ```

  **Implementation in header:** [nuklear.h:24803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24803) · [LMX adapter: ui.lm2:1716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1716)

  Source: [nuklear.h:4035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4035) · [LMX adapter: ui.lm2:1716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1716) · [nuklear.h:24803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24803) · [LMX adapter: ui.lm2:1716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1716)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8cdbdba79b0aa8e2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4035 (nuklear: nk_nine_slice_handle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4035) · [LMX adapter: ui.lm2:1716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1716)

- [`ui\nk_nine_slice_id`](../../docs/core_catalog/bindings/ui.lm2#L1671)

  **Call shape [`nk_nine_slice_id`](../../docs/core_catalog/bindings/ui.lm2#L1671):**

  ```lm2
  ui\nuklear\nk_nine_slice_id(input_arg1 input_l input_t input_r input_b)
  ```

  **Implementation in header:** [nuklear.h:24834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24834) · [LMX adapter: ui.lm2:1658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1658)

  Source: [nuklear.h:4037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4037) · [LMX adapter: ui.lm2:1658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1658) · [nuklear.h:4037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4037) · [LMX adapter: ui.lm2:1658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1658)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_25e238c1d0646e3f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4037 (nuklear: nk_nine_slice_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4037) · [LMX adapter: ui.lm2:1658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1658)

- [`ui\nk_nine_slice_is_sub9slice`](../../docs/core_catalog/bindings/ui.lm2#L8425)

  **Call shape [`nk_nine_slice_is_sub9slice`](../../docs/core_catalog/bindings/ui.lm2#L8425):**

  ```lm2
  ui\nuklear\nk_nine_slice_is_sub9slice(input_img)
  ```

  <a id="worked-capi_d1ccab77340b6ed6"></a>
  **LMX example · `nk_nine_slice_is_sub9slice`**

  Record the answer from `nk_nine_slice_is_sub9slice` and count true results.

  ```lm2
  int: matches := 0
  int: flag := ui\nuklear\nk_nine_slice_is_sub9slice(img)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [nuklear.h:24849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24849) · [LMX adapter: ui.lm2:8420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8420)

  Source: [nuklear.h:4038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4038) · [LMX adapter: ui.lm2:8420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8420) · [nuklear.h:4038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4038) · [LMX adapter: ui.lm2:8420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8420)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d1ccab77340b6ed6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4038 (nuklear: nk_nine_slice_is_sub9slice)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4038) · [LMX adapter: ui.lm2:8420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8420)

- [`ui\nk_nine_slice_ptr`](../../docs/core_catalog/bindings/ui.lm2#L1801)

  **Call shape [`nk_nine_slice_ptr`](../../docs/core_catalog/bindings/ui.lm2#L1801):**

  ```lm2
  ui\nuklear\nk_nine_slice_ptr(input_arg1 input_l input_t input_r input_b)
  ```

  **Implementation in header:** [nuklear.h:24818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24818) · [LMX adapter: ui.lm2:1788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1788)

  Source: [nuklear.h:4036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4036) · [LMX adapter: ui.lm2:1788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1788) · [nuklear.h:4036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4036) · [LMX adapter: ui.lm2:1788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1788)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f2a6492509f7c39a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4036 (nuklear: nk_nine_slice_ptr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4036) · [LMX adapter: ui.lm2:1788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1788)

- [`ui\nk_style_item_image`](../../docs/core_catalog/bindings/ui.lm2#L9135)

  **Call shape [`nk_style_item_image`](../../docs/core_catalog/bindings/ui.lm2#L9135):**

  ```lm2
  ui\nuklear\nk_style_item_image(input_img)
  ```

  **Implementation in header:** [nuklear.h:18774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18774) · [LMX adapter: ui.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-9129)

  Source: [nuklear.h:5652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5652) · [LMX adapter: ui.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-9129) · [nuklear.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-465) · [LMX adapter: ui.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-9129)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e719b6fb01b6302d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5652 (nuklear: nk_style_item_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5652) · [LMX adapter: ui.lm2:9129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-9129)

- [`ui\nk_style_item_nine_slice`](../../docs/core_catalog/bindings/ui.lm2#L9185)

  **Call shape [`nk_style_item_nine_slice`](../../docs/core_catalog/bindings/ui.lm2#L9185):**

  ```lm2
  ui\nuklear\nk_style_item_nine_slice(input_slice)
  ```

  **Implementation in header:** [nuklear.h:18782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18782) · [LMX adapter: ui.lm2:9180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-9180)

  Source: [nuklear.h:5653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5653) · [LMX adapter: ui.lm2:9180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-9180) · [nuklear.h:5653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5653) · [LMX adapter: ui.lm2:9180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-9180)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_423bf10fd737c163).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5653 (nuklear: nk_style_item_nine_slice)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5653) · [LMX adapter: ui.lm2:9180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-9180)

- [`ui\nk_sub9slice_handle`](../../docs/core_catalog/bindings/ui.lm2#L1769)

  **Call shape [`nk_sub9slice_handle`](../../docs/core_catalog/bindings/ui.lm2#L1769):**

  ```lm2
  ui\nuklear\nk_sub9slice_handle(input_arg1 input_w input_h input_sub_region input_l input_t input_r input_b)
  ```

  **Implementation in header:** [nuklear.h:24788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24788) · [LMX adapter: ui.lm2:1750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1750)

  Source: [nuklear.h:4041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4041) · [LMX adapter: ui.lm2:1750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1750) · [nuklear.h:24788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24788) · [LMX adapter: ui.lm2:1750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1750)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_dd63ad3c000448be).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4041 (nuklear: nk_sub9slice_handle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4041) · [LMX adapter: ui.lm2:1750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1750)

- [`ui\nk_sub9slice_id`](../../docs/core_catalog/bindings/ui.lm2#L1711)

  **Call shape [`nk_sub9slice_id`](../../docs/core_catalog/bindings/ui.lm2#L1711):**

  ```lm2
  ui\nuklear\nk_sub9slice_id(input_arg1 input_w input_h input_sub_region input_l input_t input_r input_b)
  ```

  **Implementation in header:** [nuklear.h:24773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24773) · [LMX adapter: ui.lm2:1692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1692)

  Source: [nuklear.h:4040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4040) · [LMX adapter: ui.lm2:1692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1692) · [nuklear.h:4040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4040) · [LMX adapter: ui.lm2:1692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1692)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fc834d1e2a520f42).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4040 (nuklear: nk_sub9slice_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4040) · [LMX adapter: ui.lm2:1692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1692)

- [`ui\nk_sub9slice_ptr`](../../docs/core_catalog/bindings/ui.lm2#L1841)

  **Call shape [`nk_sub9slice_ptr`](../../docs/core_catalog/bindings/ui.lm2#L1841):**

  ```lm2
  ui\nuklear\nk_sub9slice_ptr(input_arg1 input_w input_h input_sub_region input_l input_t input_r input_b)
  ```

  **Implementation in header:** [nuklear.h:24758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24758) · [LMX adapter: ui.lm2:1822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1822)

  Source: [nuklear.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4039) · [LMX adapter: ui.lm2:1822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1822) · [nuklear.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4039) · [LMX adapter: ui.lm2:1822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1822)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1010430f6eae0792).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4039 (nuklear: nk_sub9slice_ptr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4039) · [LMX adapter: ui.lm2:1822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1822)

- [`ui\nk_subimage_handle`](../../docs/core_catalog/bindings/ui.lm2#L1745)

  **Call shape [`nk_subimage_handle`](../../docs/core_catalog/bindings/ui.lm2#L1745):**

  ```lm2
  ui\nuklear\nk_subimage_handle(input_arg1 input_w input_h input_sub_region)
  ```

  **Implementation in header:** [nuklear.h:24659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24659) · [LMX adapter: ui.lm2:1734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1734)

  Source: [nuklear.h:4029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4029) · [LMX adapter: ui.lm2:1734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1734) · [nuklear.h:24659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24659) · [LMX adapter: ui.lm2:1734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1734)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6f01a5fe3f0b7fdb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4029 (nuklear: nk_subimage_handle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4029) · [LMX adapter: ui.lm2:1734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1734)

- [`ui\nk_subimage_id`](../../docs/core_catalog/bindings/ui.lm2#L1687)

  **Call shape [`nk_subimage_id`](../../docs/core_catalog/bindings/ui.lm2#L1687):**

  ```lm2
  ui\nuklear\nk_subimage_id(input_arg1 input_w input_h input_sub_region)
  ```

  **Implementation in header:** [nuklear.h:24646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24646) · [LMX adapter: ui.lm2:1676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1676)

  Source: [nuklear.h:4028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4028) · [LMX adapter: ui.lm2:1676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1676) · [nuklear.h:4028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4028) · [LMX adapter: ui.lm2:1676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1676)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_43b53faa7d23ce6f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4028 (nuklear: nk_subimage_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4028) · [LMX adapter: ui.lm2:1676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1676)

- [`ui\nk_subimage_ptr`](../../docs/core_catalog/bindings/ui.lm2#L1817)

  **Call shape [`nk_subimage_ptr`](../../docs/core_catalog/bindings/ui.lm2#L1817):**

  ```lm2
  ui\nuklear\nk_subimage_ptr(input_arg1 input_w input_h input_sub_region)
  ```

  **Implementation in header:** [nuklear.h:24633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24633) · [LMX adapter: ui.lm2:1806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1806)

  Source: [nuklear.h:4027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4027) · [LMX adapter: ui.lm2:1806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1806) · [nuklear.h:4027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4027) · [LMX adapter: ui.lm2:1806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1806)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_873069c5c1a6dd91).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4027 (nuklear: nk_subimage_ptr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4027) · [LMX adapter: ui.lm2:1806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1806)

### Colors and conversions

Color operations set components and convert between supported representations.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`list`), `rect`, `arg1` (`b`), `arg2` (`rect`) | The draw list/command buffer and rectangle for gradient filling. |
| `left`, `top`, `right`, `bottom` | Four vertex colors: left is upper-left, top upper-right, right lower-right, and bottom lower-left. Color is interpolated between them. |

- [`ui\nk_draw_list_fill_rect_multi_color`](../../docs/core_catalog/bindings/ui.lm2#L7121)

  **Call shape [`nk_draw_list_fill_rect_multi_color`](../../docs/core_catalog/bindings/ui.lm2#L7121):**

  ```lm2
  ui\nuklear\nk_draw_list_fill_rect_multi_color(input_arg1 input_rect input_left input_top input_right input_bottom)
  ```

  **Implementation in header:** [nuklear.h:10834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10834) · [LMX adapter: ui.lm2:7106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7106)

  Source: [nuklear.h:5120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5120) · [LMX adapter: ui.lm2:7106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7106) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:7106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7106)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5fdb33b1933aa75b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5120 (nuklear: nk_draw_list_fill_rect_multi_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5120) · [LMX adapter: ui.lm2:7106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7106)

- [`ui\nk_fill_rect_multi_color`](../../docs/core_catalog/bindings/ui.lm2#L3127)

  **Call shape [`nk_fill_rect_multi_color`](../../docs/core_catalog/bindings/ui.lm2#L3127):**

  ```lm2
  ui\nuklear\nk_fill_rect_multi_color(input_arg1 input_arg2 input_left input_top input_right input_bottom)
  ```

  <a id="worked-capi_4a3a9444a318050c"></a>
  **LMX example · `nk_fill_rect_multi_color`**

  Count calls to `nk_fill_rect_multi_color` while processing the next item.

  ```lm2
  if: hasItem
      ui\nuklear\nk_fill_rect_multi_color(inputStructNkCommandBuffer1 inputStructNkRect2 left top right bottom)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [nuklear.h:9468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9468) · [LMX adapter: ui.lm2:3112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3112)

  Source: [nuklear.h:4908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4908) · [LMX adapter: ui.lm2:3112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3112) · [nuklear.h:4888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4888) · [LMX adapter: ui.lm2:3112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3112)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4a3a9444a318050c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4908 (nuklear: nk_fill_rect_multi_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4908) · [LMX adapter: ui.lm2:3112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3112)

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

- [`ui\nk_draw_list_path_arc_to`](../../docs/core_catalog/bindings/ui.lm2#L7153)

  **Call shape [`nk_draw_list_path_arc_to`](../../docs/core_catalog/bindings/ui.lm2#L7153):**

  ```lm2
  ui\nuklear\nk_draw_list_path_arc_to(input_arg1 input_center input_radius input_a_min input_a_max input_segments)
  ```

  **Implementation in header:** [nuklear.h:10673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10673) · [LMX adapter: ui.lm2:7138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7138)

  Source: [nuklear.h:5104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5104) · [LMX adapter: ui.lm2:7138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7138) · [nuklear.h:5104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5104) · [LMX adapter: ui.lm2:7138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7138)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b2dabd51689e566d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5104 (nuklear: nk_draw_list_path_arc_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5104) · [LMX adapter: ui.lm2:7138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7138)

- [`ui\nk_draw_list_path_arc_to_fast`](../../docs/core_catalog/bindings/ui.lm2#L7171)

  **Call shape [`nk_draw_list_path_arc_to_fast`](../../docs/core_catalog/bindings/ui.lm2#L7171):**

  ```lm2
  ui\nuklear\nk_draw_list_path_arc_to_fast(input_arg1 input_center input_radius input_a_min input_a_max)
  ```

  **Implementation in header:** [nuklear.h:10657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10657) · [LMX adapter: ui.lm2:7158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7158)

  Source: [nuklear.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5103) · [LMX adapter: ui.lm2:7158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7158) · [nuklear.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5103) · [LMX adapter: ui.lm2:7158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7158)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1441c396c4e2cd6f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5103 (nuklear: nk_draw_list_path_arc_to_fast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5103) · [LMX adapter: ui.lm2:7158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7158)

- [`ui\nk_draw_list_path_clear`](../../docs/core_catalog/bindings/ui.lm2#L8788)

  path

  **Call shape [`nk_draw_list_path_clear`](../../docs/core_catalog/bindings/ui.lm2#L8788):**

  ```lm2
  ui\nuklear\nk_draw_list_path_clear(input_arg1)
  ```

  <a id="worked-capi_5ffcdcdfae5c0a2c"></a>
  **LMX example · `nk_draw_list_path_clear`**

  Call `nk_draw_list_path_clear` only after a settings change.

  ```lm2
  if: settingsChanged
      ui\nuklear\nk_draw_list_path_clear(inputStructNkDrawList1)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **Implementation in header:** [nuklear.h:10630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10630) · [LMX adapter: ui.lm2:8775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8775)

  Source: [nuklear.h:5100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5100) · [LMX adapter: ui.lm2:8775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8775) · [nuklear.h:5101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5101) · [LMX adapter: ui.lm2:8775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8775)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5ffcdcdfae5c0a2c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5101 (nuklear: nk_draw_list_path_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5101) · [LMX adapter: ui.lm2:8775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8775)

- [`ui\nk_draw_list_path_curve_to`](../../docs/core_catalog/bindings/ui.lm2#L7324)

  **Call shape [`nk_draw_list_path_curve_to`](../../docs/core_catalog/bindings/ui.lm2#L7324):**

  ```lm2
  ui\nuklear\nk_draw_list_path_curve_to(input_arg1 input_p2 input_p3 input_p4 input_num_segments)
  ```

  **Implementation in header:** [nuklear.h:10741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10741) · [LMX adapter: ui.lm2:7311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7311)

  Source: [nuklear.h:5106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5106) · [LMX adapter: ui.lm2:7311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7311) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:7311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7311)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5b436af724cbeead).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5106 (nuklear: nk_draw_list_path_curve_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5106) · [LMX adapter: ui.lm2:7311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7311)

- [`ui\nk_draw_list_path_fill`](../../docs/core_catalog/bindings/ui.lm2#L7032)

  **Call shape [`nk_draw_list_path_fill`](../../docs/core_catalog/bindings/ui.lm2#L7032):**

  ```lm2
  ui\nuklear\nk_draw_list_path_fill(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:10768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10768) · [LMX adapter: ui.lm2:7025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7025)

  Source: [nuklear.h:5107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5107) · [LMX adapter: ui.lm2:7025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7025) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:7025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7025)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_244679a958cdd273).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5107 (nuklear: nk_draw_list_path_fill)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5107) · [LMX adapter: ui.lm2:7025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7025)

- [`ui\nk_draw_list_path_line_to`](../../docs/core_catalog/bindings/ui.lm2#L7133)

  **Call shape [`nk_draw_list_path_line_to`](../../docs/core_catalog/bindings/ui.lm2#L7133):**

  ```lm2
  ui\nuklear\nk_draw_list_path_line_to(input_arg1 input_pos)
  ```

  **Implementation in header:** [nuklear.h:10639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10639) · [LMX adapter: ui.lm2:7126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7126)

  Source: [nuklear.h:5102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5102) · [LMX adapter: ui.lm2:7126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7126) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:7126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7126)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_51969d82314c1918).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5102 (nuklear: nk_draw_list_path_line_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5102) · [LMX adapter: ui.lm2:7126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7126)

- [`ui\nk_draw_list_path_rect_to`](../../docs/core_catalog/bindings/ui.lm2#L7225)

  **Call shape [`nk_draw_list_path_rect_to`](../../docs/core_catalog/bindings/ui.lm2#L7225):**

  ```lm2
  ui\nuklear\nk_draw_list_path_rect_to(input_arg1 input_a input_b input_rounding)
  ```

  **Implementation in header:** [nuklear.h:10718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10718) · [LMX adapter: ui.lm2:7214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7214)

  Source: [nuklear.h:5105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5105) · [LMX adapter: ui.lm2:7214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7214) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:7214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7214)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_42a852fd937b7663).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5105 (nuklear: nk_draw_list_path_rect_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5105) · [LMX adapter: ui.lm2:7214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7214)

- [`ui\nk_draw_list_path_stroke`](../../docs/core_catalog/bindings/ui.lm2#L7048)

  **Call shape [`nk_draw_list_path_stroke`](../../docs/core_catalog/bindings/ui.lm2#L7048):**

  ```lm2
  ui\nuklear\nk_draw_list_path_stroke(input_arg1 input_arg2 input_closed input_thickness)
  ```

  **Implementation in header:** [nuklear.h:10778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10778) · [LMX adapter: ui.lm2:7037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7037)

  Source: [nuklear.h:5108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5108) · [LMX adapter: ui.lm2:7037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7037) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:7037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7037)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4d7ca9c192f3188e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5108 (nuklear: nk_draw_list_path_stroke)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5108) · [LMX adapter: ui.lm2:7037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7037)

- [`ui\nk_draw_list_stroke_circle`](../../docs/core_catalog/bindings/ui.lm2#L7209)

  **Call shape [`nk_draw_list_stroke_circle`](../../docs/core_catalog/bindings/ui.lm2#L7209):**

  ```lm2
  ui\nuklear\nk_draw_list_stroke_circle(input_arg1 input_center input_radius input_arg4 input_segs input_thickness)
  ```

  **Implementation in header:** [nuklear.h:10901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10901) · [LMX adapter: ui.lm2:7194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7194)

  Source: [nuklear.h:5114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5114) · [LMX adapter: ui.lm2:7194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7194) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:7194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7194)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8afd9f7819a233bc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5114 (nuklear: nk_draw_list_stroke_circle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5114) · [LMX adapter: ui.lm2:7194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7194)

- [`ui\nk_draw_list_stroke_curve`](../../docs/core_catalog/bindings/ui.lm2#L7267)

  **Call shape [`nk_draw_list_stroke_curve`](../../docs/core_catalog/bindings/ui.lm2#L7267):**

  ```lm2
  ui\nuklear\nk_draw_list_stroke_curve(input_arg1 input_p0 input_cp0 input_cp1 input_p1 input_arg6 input_segments input_thickness)
  ```

  **Implementation in header:** [nuklear.h:10912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10912) · [LMX adapter: ui.lm2:7248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7248)

  Source: [nuklear.h:5115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5115) · [LMX adapter: ui.lm2:7248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7248) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:7248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7248)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2f1f161555e7ba62).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5115 (nuklear: nk_draw_list_stroke_curve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5115) · [LMX adapter: ui.lm2:7248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7248)

- [`ui\nk_draw_list_stroke_line`](../../docs/core_catalog/bindings/ui.lm2#L7306)

  stroke

  **Call shape [`nk_draw_list_stroke_line`](../../docs/core_catalog/bindings/ui.lm2#L7306):**

  ```lm2
  ui\nuklear\nk_draw_list_stroke_line(input_arg1 input_a input_b input_arg4 input_thickness)
  ```

  **Implementation in header:** [nuklear.h:10790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10790) · [LMX adapter: ui.lm2:7292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7292)

  Source: [nuklear.h:5110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5110) · [LMX adapter: ui.lm2:7292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7292) · [nuklear.h:5111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5111) · [LMX adapter: ui.lm2:7292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7292)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ee4be610d33fd9c6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5111 (nuklear: nk_draw_list_stroke_line)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5111) · [LMX adapter: ui.lm2:7292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7292)

- [`ui\nk_draw_list_stroke_poly_line`](../../docs/core_catalog/bindings/ui.lm2#L7020)

  **Call shape [`nk_draw_list_stroke_poly_line`](../../docs/core_catalog/bindings/ui.lm2#L7020):**

  ```lm2
  ui\nuklear\nk_draw_list_stroke_poly_line(input_arg1 input_pnts input_cnt input_arg4 input_arg5 input_thickness input_arg7)
  ```

  **Implementation in header:** [nuklear.h:10267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10267) · [LMX adapter: ui.lm2:7002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7002)

  Source: [nuklear.h:5116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5116) · [LMX adapter: ui.lm2:7002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7002) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:7002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7002)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8f2e5e854d9afc3c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5116 (nuklear: nk_draw_list_stroke_poly_line)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5116) · [LMX adapter: ui.lm2:7002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7002)

- [`ui\nk_draw_list_stroke_rect`](../../docs/core_catalog/bindings/ui.lm2#L7101)

  **Call shape [`nk_draw_list_stroke_rect`](../../docs/core_catalog/bindings/ui.lm2#L7101):**

  ```lm2
  ui\nuklear\nk_draw_list_stroke_rect(input_arg1 input_rect input_arg3 input_rounding input_thickness)
  ```

  **Implementation in header:** [nuklear.h:10820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10820) · [LMX adapter: ui.lm2:7088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7088)

  Source: [nuklear.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5112) · [LMX adapter: ui.lm2:7088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7088) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:7088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7088)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e5acf309d69f19cd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5112 (nuklear: nk_draw_list_stroke_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5112) · [LMX adapter: ui.lm2:7088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7088)

- [`ui\nk_draw_list_stroke_triangle`](../../docs/core_catalog/bindings/ui.lm2#L7287)

  **Call shape [`nk_draw_list_stroke_triangle`](../../docs/core_catalog/bindings/ui.lm2#L7287):**

  ```lm2
  ui\nuklear\nk_draw_list_stroke_triangle(input_arg1 input_a input_b input_c input_arg5 input_thickness)
  ```

  **Implementation in header:** [nuklear.h:10879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-10879) · [LMX adapter: ui.lm2:7272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7272)

  Source: [nuklear.h:5113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5113) · [LMX adapter: ui.lm2:7272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7272) · [nuklear.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5065) · [LMX adapter: ui.lm2:7272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7272)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7727dc5186dc1583).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5113 (nuklear: nk_draw_list_stroke_triangle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5113) · [LMX adapter: ui.lm2:7272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7272)

- [`ui\nk_fill_arc`](../../docs/core_catalog/bindings/ui.lm2#L2936)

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

  **Call shape [`nk_fill_arc`](../../docs/core_catalog/bindings/ui.lm2#L2936):**

  ```lm2
  ui\nuklear\nk_fill_arc(input_arg1 input_cx input_cy input_radius input_a_min input_a_max input_arg7)
  ```

  **Implementation in header:** [nuklear.h:9554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9554) · [LMX adapter: ui.lm2:2919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2919)

  Source: [nuklear.h:4910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4910) · [LMX adapter: ui.lm2:2919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2919) · [canvas.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-63)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7e4d93b599a365c4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4910 (nuklear: nk_fill_arc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4910) · [LMX adapter: ui.lm2:2919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2919)

- [`ui\nk_link_label_hover_underline`](../../docs/core_catalog/bindings/ui.lm2#L4261)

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

  **Call shape [`nk_link_label_hover_underline`](../../docs/core_catalog/bindings/ui.lm2#L4261):**

  ```lm2
  ui\nuklear\nk_link_label_hover_underline(input_arg1 input_title input_align)
  ```

  **Implementation in header:** [nuklear.h:24572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24572) · [LMX adapter: ui.lm2:4243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4243)

  Source: [nuklear.h:3395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3395) · [LMX adapter: ui.lm2:4243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4243) · [overview.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5764aa74f3f74a67).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3395 (nuklear: nk_link_label_hover_underline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3395) · [LMX adapter: ui.lm2:4243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4243)

- [`ui\nk_link_label_no_underline`](../../docs/core_catalog/bindings/ui.lm2#L4269)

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

  **Call shape [`nk_link_label_no_underline`](../../docs/core_catalog/bindings/ui.lm2#L4269):**

  ```lm2
  ui\nuklear\nk_link_label_no_underline(input_arg1 input_title input_align)
  ```

  **Implementation in header:** [nuklear.h:24584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24584) · [LMX adapter: ui.lm2:4243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4243)

  Source: [nuklear.h:3397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3397) · [LMX adapter: ui.lm2:4243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4243) · [overview.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-201)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d1db771203565e44).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3397 (nuklear: nk_link_label_no_underline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3397) · [LMX adapter: ui.lm2:4243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4243)

- [`ui\nk_link_label_underline`](../../docs/core_catalog/bindings/ui.lm2#L4304)

  **Call shape [`nk_link_label_underline`](../../docs/core_catalog/bindings/ui.lm2#L4304):**

  ```lm2
  ui\nuklear\nk_link_label_underline(input_arg1 input_title input_align input_arg4)
  ```

  **Implementation in header:** [nuklear.h:24560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24560) · [LMX adapter: ui.lm2:4292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4292)

  Source: [nuklear.h:3393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3393) · [LMX adapter: ui.lm2:4292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4292) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4292)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4f7e58ba110b7285).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3393 (nuklear: nk_link_label_underline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3393) · [LMX adapter: ui.lm2:4292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4292)

- [`ui\nk_stroke_arc`](../../docs/core_catalog/bindings/ui.lm2#L2891)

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

  **Call shape [`nk_stroke_arc`](../../docs/core_catalog/bindings/ui.lm2#L2891):**

  ```lm2
  ui\nuklear\nk_stroke_arc(input_arg1 input_cx input_cy input_radius input_a_min input_a_max input_line_thickness input_arg8)
  ```

  **Implementation in header:** [nuklear.h:9537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9537) · [LMX adapter: ui.lm2:2872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2872)

  Source: [nuklear.h:4901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4901) · [LMX adapter: ui.lm2:2872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2872) · [canvas.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-101)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d3c679e961c12238).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4901 (nuklear: nk_stroke_arc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4901) · [LMX adapter: ui.lm2:2872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2872)

- [`ui\nk_stroke_circle`](../../docs/core_catalog/bindings/ui.lm2#L3027)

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

  **Call shape [`nk_stroke_circle`](../../docs/core_catalog/bindings/ui.lm2#L3027):**

  ```lm2
  ui\nuklear\nk_stroke_circle(input_arg1 input_arg2 input_line_thickness input_arg4)
  ```

  **Implementation in header:** [nuklear.h:9494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9494) · [LMX adapter: ui.lm2:3016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3016)

  Source: [nuklear.h:4900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4900) · [LMX adapter: ui.lm2:3016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3016) · [canvas.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-99)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1d111926d79208b5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4900 (nuklear: nk_stroke_circle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4900) · [LMX adapter: ui.lm2:3016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3016)

- [`ui\nk_stroke_curve`](../../docs/core_catalog/bindings/ui.lm2#L2841)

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

  **Call shape [`nk_stroke_curve`](../../docs/core_catalog/bindings/ui.lm2#L2841):**

  ```lm2
  ui\nuklear\nk_stroke_curve(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_line_thickness input_arg11)
  ```

  **Implementation in header:** [nuklear.h:9399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9399) · [LMX adapter: ui.lm2:2816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2816)

  Source: [nuklear.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4898) · [LMX adapter: ui.lm2:2816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2816) · [canvas.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-98)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fa323dbe1b99d4d3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4898 (nuklear: nk_stroke_curve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4898) · [LMX adapter: ui.lm2:2816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2816)

- [`ui\nk_stroke_line`](../../docs/core_catalog/bindings/ui.lm2#L2958)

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

  **Call shape [`nk_stroke_line`](../../docs/core_catalog/bindings/ui.lm2#L2958):**

  ```lm2
  ui\nuklear\nk_stroke_line(input_b input_x0 input_y0 input_x1 input_y1 input_line_thickness input_arg7)
  ```

  **Implementation in header:** [nuklear.h:9382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9382) · [LMX adapter: ui.lm2:2940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2940)

  Source: [nuklear.h:4896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4896) · [LMX adapter: ui.lm2:2940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2940) · [nuklear.h:4897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4897) · [LMX adapter: ui.lm2:2940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2940)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_26b2098bee7a2825).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4897 (nuklear: nk_stroke_line)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4897) · [LMX adapter: ui.lm2:2940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2940)

- [`ui\nk_stroke_polygon`](../../docs/core_catalog/bindings/ui.lm2#L2778)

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

  **Call shape [`nk_stroke_polygon`](../../docs/core_catalog/bindings/ui.lm2#L2778):**

  ```lm2
  ui\nuklear\nk_stroke_polygon(input_arg1 input_points input_point_count input_line_thickness input_arg5)
  ```

  **Implementation in header:** [nuklear.h:9625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9625) · [LMX adapter: ui.lm2:2765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2765)

  Source: [nuklear.h:4904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4904) · [LMX adapter: ui.lm2:2765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2765) · [canvas.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-84)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_24bddefac7ef9efc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4904 (nuklear: nk_stroke_polygon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4904) · [LMX adapter: ui.lm2:2765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2765)

- [`ui\nk_stroke_polyline`](../../docs/core_catalog/bindings/ui.lm2#L2795)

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

  **Call shape [`nk_stroke_polyline`](../../docs/core_catalog/bindings/ui.lm2#L2795):**

  ```lm2
  ui\nuklear\nk_stroke_polyline(input_arg1 input_points input_point_count input_line_thickness input_col)
  ```

  **Implementation in header:** [nuklear.h:9667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9667) · [LMX adapter: ui.lm2:2782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2782)

  Source: [nuklear.h:4903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4903) · [LMX adapter: ui.lm2:2782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2782) · [canvas.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-93)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a99f35f7d3c95415).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4903 (nuklear: nk_stroke_polyline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4903) · [LMX adapter: ui.lm2:2782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2782)

- [`ui\nk_stroke_rect`](../../docs/core_catalog/bindings/ui.lm2#L3011)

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

  **Call shape [`nk_stroke_rect`](../../docs/core_catalog/bindings/ui.lm2#L3011):**

  ```lm2
  ui\nuklear\nk_stroke_rect(input_arg1 input_arg2 input_rounding input_line_thickness input_arg5)
  ```

  **Implementation in header:** [nuklear.h:9422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9422) · [LMX adapter: ui.lm2:2998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2998)

  Source: [nuklear.h:4899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4899) · [LMX adapter: ui.lm2:2998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2998) · [canvas.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4a98783847176bc7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4899 (nuklear: nk_stroke_rect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4899) · [LMX adapter: ui.lm2:2998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2998)

- [`ui\nk_stroke_triangle`](../../docs/core_catalog/bindings/ui.lm2#L2867)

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

  **Call shape [`nk_stroke_triangle`](../../docs/core_catalog/bindings/ui.lm2#L2867):**

  ```lm2
  ui\nuklear\nk_stroke_triangle(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_line_thichness input_arg9)
  ```

  **Implementation in header:** [nuklear.h:9571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9571) · [LMX adapter: ui.lm2:2846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2846)

  Source: [nuklear.h:4902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4902) · [LMX adapter: ui.lm2:2846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2846) · [canvas.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-100)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6e16fc3c75d88581).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4902 (nuklear: nk_stroke_triangle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4902) · [LMX adapter: ui.lm2:2846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2846)

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
