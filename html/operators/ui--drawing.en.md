# Drawing and draw lists

Drawing and draw lists — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui`.

Drawing builds commands for lines, shapes, text and images. A path can be accumulated point by point, then stroked or filled; clipping restricts output to the current region. Pass the completed command list to the renderer.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L9) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L1164) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |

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

- [`ui\mu_draw_box`](../../docs/core_catalog/bindings/ui.lm2#L233)
- [`ui\mu_draw_rect`](../../docs/core_catalog/bindings/ui.lm2#L238)
- [`ui\mu_rect`](../../docs/core_catalog/bindings/ui.lm2#L42)
- [`ui\nk_draw_list_fill_circle`](../../docs/core_catalog/bindings/ui.lm2#L2982)
- [`ui\nk_draw_list_fill_poly_convex`](../../docs/core_catalog/bindings/ui.lm2#L5616)
- [`ui\nk_draw_list_fill_rect`](../../docs/core_catalog/bindings/ui.lm2#L3366)
- [`ui\nk_draw_list_fill_triangle`](../../docs/core_catalog/bindings/ui.lm2#L3411)
- [`ui\nk_fill_circle`](../../docs/core_catalog/bindings/ui.lm2#L3134)
- [`ui\nk_fill_polygon`](../../docs/core_catalog/bindings/ui.lm2#L4455)
- [`ui\nk_fill_rect`](../../docs/core_catalog/bindings/ui.lm2#L2967)
- [`ui\nk_fill_triangle`](../../docs/core_catalog/bindings/ui.lm2#L1607)
- [`ui\nk_get_null_rect`](../../docs/core_catalog/bindings/ui.lm2#L5677)
- [`ui\nk_input_any_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2712)
- [`ui\nk_input_has_mouse_click_down_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2248)
- [`ui\nk_input_has_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2486)
- [`ui\nk_input_is_mouse_click_down_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2261)
- [`ui\nk_input_is_mouse_click_in_rect`](../../docs/core_catalog/bindings/ui.lm2#L2491)
- [`ui\nk_input_is_mouse_hovering_delay_rect`](../../docs/core_catalog/bindings/ui.lm2#L3319)
- [`ui\nk_input_is_mouse_hovering_rect`](../../docs/core_catalog/bindings/ui.lm2#L2717)
- [`ui\nk_input_is_mouse_hovering_still_delay_clicked_rect`](../../docs/core_catalog/bindings/ui.lm2#L3045)
- [`ui\nk_input_is_mouse_hovering_still_delay_rect`](../../docs/core_catalog/bindings/ui.lm2#L3324)
- [`ui\nk_input_is_mouse_hovering_still_rect`](../../docs/core_catalog/bindings/ui.lm2#L2722)
- [`ui\nk_input_is_mouse_prev_hovering_rect`](../../docs/core_catalog/bindings/ui.lm2#L2727)
- [`ui\nk_layout_space_rect_to_local`](../../docs/core_catalog/bindings/ui.lm2#L2787)
- [`ui\nk_layout_space_rect_to_screen`](../../docs/core_catalog/bindings/ui.lm2#L2792)
- [`ui\nk_rect`](../../docs/core_catalog/bindings/ui.lm2#L1249)
- [`ui\nk_rect_pos`](../../docs/core_catalog/bindings/ui.lm2#L5714)
- [`ui\nk_rect_size`](../../docs/core_catalog/bindings/ui.lm2#L5719)
- [`ui\nk_recta`](../../docs/core_catalog/bindings/ui.lm2#L5760)
- [`ui\nk_recti`](../../docs/core_catalog/bindings/ui.lm2#L1339)
- [`ui\nk_rectiv`](../../docs/core_catalog/bindings/ui.lm2#L6776)
- [`ui\nk_rectv`](../../docs/core_catalog/bindings/ui.lm2#L6781)
- [`ui\nk_triangle_from_direction`](../../docs/core_catalog/bindings/ui.lm2#L2997)

### Command lists and output buffers

Commands are collected in a buffer that the renderer consumes.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`), `arg1` (`canvas`), `arg3` (`canvas`), `arg3` (`ctx`), `arg1` (`list`), `arg1` (`b`) | The context, draw list or command buffer used to prepare, enumerate or append commands. |
| `arg2` (`buffer`), `arg1` (`cmd`) | Buffer holds prepared draw commands; begin/end delimit traversal, while next reads the current cmd and returns the next. |
| `arg2` (`config`), `cmds`, `vertices`, `elements`, `line_aa`, `shape_aa` | Setup takes configuration and initialized output command, vertex and index buffers; line_aa/shape_aa selects line/shape anti-aliasing. |
| `userdata`, `arg3` (`cb`), `usr` | Push_userdata stores a handle on list commands. Push_custom appends callback cb, which receives usr during drawing. |
| `id`, `rect`, `colorid`, `opt`, `color`, `arg2` (`r`), `rounding` | ID selects the item or icon; rect/r is its area. Colorid selects a Microui style color; color supplies one directly. Opt sets options; rule’s rounding rounds its ends. |

- [`ui\mu_draw_control_frame`](../../docs/core_catalog/bindings/ui.lm2#L461)
- [`ui\mu_draw_icon`](../../docs/core_catalog/bindings/ui.lm2#L144)
- [`ui\nk__draw_begin`](../../docs/core_catalog/bindings/ui.lm2#L6182) — Returns a draw vertex command buffer iterator to iterate over the vertex draw command buffer
- [`ui\nk__draw_end`](../../docs/core_catalog/bindings/ui.lm2#L6187)
- [`ui\nk__draw_list_begin`](../../docs/core_catalog/bindings/ui.lm2#L6192)
- [`ui\nk__draw_list_end`](../../docs/core_catalog/bindings/ui.lm2#L6197)
- [`ui\nk__draw_list_next`](../../docs/core_catalog/bindings/ui.lm2#L6301)
- [`ui\nk__draw_next`](../../docs/core_catalog/bindings/ui.lm2#L6306)
- [`ui\nk_draw_list_init`](../../docs/core_catalog/bindings/ui.lm2#L5881)
- [`ui\nk_draw_list_push_userdata`](../../docs/core_catalog/bindings/ui.lm2#L3615)
- [`ui\nk_draw_list_setup`](../../docs/core_catalog/bindings/ui.lm2#L5460)
- [`ui\nk_push_custom`](../../docs/core_catalog/bindings/ui.lm2#L3271)
- [`ui\nk_rule_horizontal`](../../docs/core_catalog/bindings/ui.lm2#L3519)
- [`ui\nk_window_get_canvas`](../../docs/core_catalog/bindings/ui.lm2#L6468)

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

- [`ui\mu_draw_control_text`](../../docs/core_catalog/bindings/ui.lm2#L403)
- [`ui\mu_draw_text`](../../docs/core_catalog/bindings/ui.lm2#L220)
- [`ui\nk_contextual_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L2310)
- [`ui\nk_contextual_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L2680)
- [`ui\nk_draw_list_add_text`](../../docs/core_catalog/bindings/ui.lm2#L5137)
- [`ui\nk_draw_text`](../../docs/core_catalog/bindings/ui.lm2#L3180)
- [`ui\nk_link_text_hover_underline`](../../docs/core_catalog/bindings/ui.lm2#L4549)
- [`ui\nk_link_text_no_underline`](../../docs/core_catalog/bindings/ui.lm2#L4554)
- [`ui\nk_link_text_underline`](../../docs/core_catalog/bindings/ui.lm2#L4238)

### Clipping and scrolling

Clipping bounds and scroll offsets determine the visible part of the content.

| Arguments | Purpose and use |
| --- | --- |
| `ctx` | The context containing the clipping-rectangle stack. Get reads its top; pop removes it. |
| `rect` | The new input rectangle for push_clip_rect. |

- [`ui\mu_get_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L502)
- [`ui\mu_pop_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L532)
- [`ui\mu_push_clip_rect`](../../docs/core_catalog/bindings/ui.lm2#L186)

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

- [`ui\nk_button_image`](../../docs/core_catalog/bindings/ui.lm2#L2754)
- [`ui\nk_button_image_label`](../../docs/core_catalog/bindings/ui.lm2#L3448)
- [`ui\nk_button_image_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5216)
- [`ui\nk_button_image_styled`](../../docs/core_catalog/bindings/ui.lm2#L4687)
- [`ui\nk_button_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3243)
- [`ui\nk_button_image_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5036)
- [`ui\nk_button_symbol`](../../docs/core_catalog/bindings/ui.lm2#L2087)
- [`ui\nk_button_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L2328)
- [`ui\nk_button_symbol_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5080)
- [`ui\nk_button_symbol_styled`](../../docs/core_catalog/bindings/ui.lm2#L4601)
- [`ui\nk_button_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L2670)
- [`ui\nk_button_symbol_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5332)
- [`ui\nk_combo_begin_image`](../../docs/core_catalog/bindings/ui.lm2#L3163)
- [`ui\nk_combo_begin_image_label`](../../docs/core_catalog/bindings/ui.lm2#L5487)
- [`ui\nk_combo_begin_image_text`](../../docs/core_catalog/bindings/ui.lm2#L4208)
- [`ui\nk_combo_begin_symbol`](../../docs/core_catalog/bindings/ui.lm2#L2508)
- [`ui\nk_combo_begin_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L4972)
- [`ui\nk_combo_begin_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4299)
- [`ui\nk_combo_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L3425)
- [`ui\nk_combo_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3210)
- [`ui\nk_combo_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L2305)
- [`ui\nk_combo_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L2675)
- [`ui\nk_input_has_mouse_click_in_button_rect`](../../docs/core_catalog/bindings/ui.lm2#L2481)
- [`ui\nk_menu_begin_image`](../../docs/core_catalog/bindings/ui.lm2#L5474)
- [`ui\nk_menu_begin_image_label`](../../docs/core_catalog/bindings/ui.lm2#L5020)
- [`ui\nk_menu_begin_image_text`](../../docs/core_catalog/bindings/ui.lm2#L4177)
- [`ui\nk_menu_begin_symbol`](../../docs/core_catalog/bindings/ui.lm2#L4959)
- [`ui\nk_menu_begin_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L5301)
- [`ui\nk_menu_begin_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L4428)
- [`ui\nk_menu_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L3435)
- [`ui\nk_menu_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3229)
- [`ui\nk_menu_item_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L2315)
- [`ui\nk_menu_item_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L2685)
- [`ui\nk_select_image_label`](../../docs/core_catalog/bindings/ui.lm2#L3105)
- [`ui\nk_select_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3464)
- [`ui\nk_select_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L2405)
- [`ui\nk_select_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L2375)
- [`ui\nk_selectable_image_label`](../../docs/core_catalog/bindings/ui.lm2#L3479)
- [`ui\nk_selectable_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3121)
- [`ui\nk_selectable_symbol_label`](../../docs/core_catalog/bindings/ui.lm2#L2359)
- [`ui\nk_selectable_symbol_text`](../../docs/core_catalog/bindings/ui.lm2#L2468)
- [`ui\nk_tree_element_image_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L2655)
- [`ui\nk_tree_image_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L2604)
- [`ui\nk_tree_state_image_push`](../../docs/core_catalog/bindings/ui.lm2#L2276)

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

- [`ui\nk_contextual_item_image_label`](../../docs/core_catalog/bindings/ui.lm2#L3430)
- [`ui\nk_contextual_item_image_text`](../../docs/core_catalog/bindings/ui.lm2#L3224)
- [`ui\nk_draw_image`](../../docs/core_catalog/bindings/ui.lm2#L3300)
- [`ui\nk_draw_list_add_image`](../../docs/core_catalog/bindings/ui.lm2#L3257)
- [`ui\nk_draw_nine_slice`](../../docs/core_catalog/bindings/ui.lm2#L3305)
- [`ui\nk_image`](../../docs/core_catalog/bindings/ui.lm2#L2707)
- [`ui\nk_image_color`](../../docs/core_catalog/bindings/ui.lm2#L3139)
- [`ui\nk_image_handle`](../../docs/core_catalog/bindings/ui.lm2#L5781)
- [`ui\nk_image_id`](../../docs/core_catalog/bindings/ui.lm2#L1265)
- [`ui\nk_image_is_subimage`](../../docs/core_catalog/bindings/ui.lm2#L6631)
- [`ui\nk_image_ptr`](../../docs/core_catalog/bindings/ui.lm2#L5931)
- [`ui\nk_nine_slice_handle`](../../docs/core_catalog/bindings/ui.lm2#L5800)
- [`ui\nk_nine_slice_id`](../../docs/core_catalog/bindings/ui.lm2#L1354)
- [`ui\nk_nine_slice_is_sub9slice`](../../docs/core_catalog/bindings/ui.lm2#L6636)
- [`ui\nk_nine_slice_ptr`](../../docs/core_catalog/bindings/ui.lm2#L3687)
- [`ui\nk_style_item_image`](../../docs/core_catalog/bindings/ui.lm2#L5749)
- [`ui\nk_style_item_nine_slice`](../../docs/core_catalog/bindings/ui.lm2#L5770)
- [`ui\nk_sub9slice_handle`](../../docs/core_catalog/bindings/ui.lm2#L1430)
- [`ui\nk_sub9slice_id`](../../docs/core_catalog/bindings/ui.lm2#L1372)
- [`ui\nk_sub9slice_ptr`](../../docs/core_catalog/bindings/ui.lm2#L3793)
- [`ui\nk_subimage_handle`](../../docs/core_catalog/bindings/ui.lm2#L1412)
- [`ui\nk_subimage_id`](../../docs/core_catalog/bindings/ui.lm2#L1386)
- [`ui\nk_subimage_ptr`](../../docs/core_catalog/bindings/ui.lm2#L3658)

### Colors and conversions

Color operations set components and convert between supported representations.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`list`), `rect`, `arg1` (`b`), `arg2` (`rect`) | The draw list/command buffer and rectangle for gradient filling. |
| `left`, `top`, `right`, `bottom` | Four vertex colors: left is upper-left, top upper-right, right lower-right, and bottom lower-left. Color is interpolated between them. |

- [`ui\nk_draw_list_fill_rect_multi_color`](../../docs/core_catalog/bindings/ui.lm2#L3090)
- [`ui\nk_fill_rect_multi_color`](../../docs/core_catalog/bindings/ui.lm2#L3075)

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

- [`ui\nk_draw_list_path_arc_to`](../../docs/core_catalog/bindings/ui.lm2#L2909)
- [`ui\nk_draw_list_path_arc_to_fast`](../../docs/core_catalog/bindings/ui.lm2#L3012)
- [`ui\nk_draw_list_path_clear`](../../docs/core_catalog/bindings/ui.lm2#L5886)
- [`ui\nk_draw_list_path_curve_to`](../../docs/core_catalog/bindings/ui.lm2#L3195)
- [`ui\nk_draw_list_path_fill`](../../docs/core_catalog/bindings/ui.lm2#L2702)
- [`ui\nk_draw_list_path_line_to`](../../docs/core_catalog/bindings/ui.lm2#L2765)
- [`ui\nk_draw_list_path_rect_to`](../../docs/core_catalog/bindings/ui.lm2#L3353)
- [`ui\nk_draw_list_path_stroke`](../../docs/core_catalog/bindings/ui.lm2#L3506)
- [`ui\nk_draw_list_stroke_circle`](../../docs/core_catalog/bindings/ui.lm2#L2940)
- [`ui\nk_draw_list_stroke_curve`](../../docs/core_catalog/bindings/ui.lm2#L3030)
- [`ui\nk_draw_list_stroke_line`](../../docs/core_catalog/bindings/ui.lm2#L3339)
- [`ui\nk_draw_list_stroke_poly_line`](../../docs/core_catalog/bindings/ui.lm2#L5633)
- [`ui\nk_draw_list_stroke_rect`](../../docs/core_catalog/bindings/ui.lm2#L3286)
- [`ui\nk_draw_list_stroke_triangle`](../../docs/core_catalog/bindings/ui.lm2#L3396)
- [`ui\nk_fill_arc`](../../docs/core_catalog/bindings/ui.lm2#L1645)
- [`ui\nk_link_label_hover_underline`](../../docs/core_catalog/bindings/ui.lm2#L4882)
- [`ui\nk_link_label_no_underline`](../../docs/core_catalog/bindings/ui.lm2#L4887)
- [`ui\nk_link_label_underline`](../../docs/core_catalog/bindings/ui.lm2#L5362)
- [`ui\nk_stroke_arc`](../../docs/core_catalog/bindings/ui.lm2#L1590)
- [`ui\nk_stroke_circle`](../../docs/core_catalog/bindings/ui.lm2#L2954)
- [`ui\nk_stroke_curve`](../../docs/core_catalog/bindings/ui.lm2#L1628)
- [`ui\nk_stroke_line`](../../docs/core_catalog/bindings/ui.lm2#L1661)
- [`ui\nk_stroke_polygon`](../../docs/core_catalog/bindings/ui.lm2#L4082)
- [`ui\nk_stroke_polyline`](../../docs/core_catalog/bindings/ui.lm2#L4096)
- [`ui\nk_stroke_rect`](../../docs/core_catalog/bindings/ui.lm2#L2924)
- [`ui\nk_stroke_triangle`](../../docs/core_catalog/bindings/ui.lm2#L1572)

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
