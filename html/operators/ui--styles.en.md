# Styles and colors

Styles and colors — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui`.

A style stores colors, dimensions, padding and widget appearance. Set a persistent theme in interface state; apply temporary changes with a push/pop pair around the affected widgets.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L9) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L1164) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |

<a id="purpose-styles"></a>
## Styles and colors

### Colors and conversions

Color operations set components and convert between supported representations.

| Arguments | Purpose and use |
| --- | --- |
| `r`, `g`, `b`, `a`, `h`, `s`, `v`, `hsv`, `hsva`, `c`, `rgb`, `rgba` | RGB/HSV constructors read components or a 3/4-component array. Integer/byte components range from 0 to 255; floats from 0 to 1. Hex forms read 6/8 hexadecimal digits. |
| `arg1` (`in`), `arg5` (`in`), `arg2` (`in`), `arg2` (`col`), `arg4` (`in`), `in` | The input color to unpack or convert. Nk_rgba_u32 instead takes a packed integer. |
| `r`, `g`, `b`, `a`, `rgba_out` (`c`) | Nk_color_f/d and *_fv/dv write normalized RGBA components through pointers or into a four-element array. |
| `out_h`, `out_s`, `out_v`, `hsv_out` (`out`), `h`, `s`, `v`, `a`, `hsva_out` (`out`), `out_a`, `h` (`out_h`), `s` (`out_s`), `v` (`out_v`), `a` (`out_a`), `hsva` | Color→HSV/HSVA conversions write 3/4 components. Float outputs range from 0 to 1; byte/int outputs from 0 to 255. |
| `output` | Hex RGB/RGBA writes 6/8 digits plus a terminating NUL: the buffer must hold 7/9 bytes. |
| `col`, `factor` | Rgb_factor takes the input color col and an RGB-component multiplier factor. |
| `arg1` (`c`), `arg1` (`col`) | Style_get_color_by_name takes a color ID and returns its name; style_item_color takes a color and returns a style item. |
| `arg1`, `arg2`, `arg3` | For style_push_color, arg1 is the context, arg2 the address of a color field, and arg3 the temporary value. Style_pop_color takes arg1 and restores the previous value. |

- [`ui\mu_color`](../../docs/core_catalog/bindings/ui.lm2#L18)
- [`ui\nk_color_cf`](../../docs/core_catalog/bindings/ui.lm2#L5704)
- [`ui\nk_color_d`](../../docs/core_catalog/bindings/ui.lm2#L5424)
- [`ui\nk_color_dv`](../../docs/core_catalog/bindings/ui.lm2#L2888)
- [`ui\nk_color_f`](../../docs/core_catalog/bindings/ui.lm2#L5429)
- [`ui\nk_color_fv`](../../docs/core_catalog/bindings/ui.lm2#L2893)
- [`ui\nk_color_hex_rgb`](../../docs/core_catalog/bindings/ui.lm2#L2872)
- [`ui\nk_color_hex_rgba`](../../docs/core_catalog/bindings/ui.lm2#L2877)
- [`ui\nk_color_hsv_b`](../../docs/core_catalog/bindings/ui.lm2#L5191)
- [`ui\nk_color_hsv_bv`](../../docs/core_catalog/bindings/ui.lm2#L2819)
- [`ui\nk_color_hsv_f`](../../docs/core_catalog/bindings/ui.lm2#L5196)
- [`ui\nk_color_hsv_fv`](../../docs/core_catalog/bindings/ui.lm2#L2824)
- [`ui\nk_color_hsv_i`](../../docs/core_catalog/bindings/ui.lm2#L5201)
- [`ui\nk_color_hsv_iv`](../../docs/core_catalog/bindings/ui.lm2#L2829)
- [`ui\nk_color_hsva_b`](../../docs/core_catalog/bindings/ui.lm2#L5377)
- [`ui\nk_color_hsva_bv`](../../docs/core_catalog/bindings/ui.lm2#L2851)
- [`ui\nk_color_hsva_f`](../../docs/core_catalog/bindings/ui.lm2#L5396)
- [`ui\nk_color_hsva_fv`](../../docs/core_catalog/bindings/ui.lm2#L2856)
- [`ui\nk_color_hsva_i`](../../docs/core_catalog/bindings/ui.lm2#L5382)
- [`ui\nk_color_hsva_iv`](../../docs/core_catalog/bindings/ui.lm2#L2861)
- [`ui\nk_color_u32`](../../docs/core_catalog/bindings/ui.lm2#L5709)
- [`ui\nk_colorf_hsva_f`](../../docs/core_catalog/bindings/ui.lm2#L5410)
- [`ui\nk_colorf_hsva_fv`](../../docs/core_catalog/bindings/ui.lm2#L2840)
- [`ui\nk_hsv`](../../docs/core_catalog/bindings/ui.lm2#L1277)
- [`ui\nk_hsv_bv`](../../docs/core_catalog/bindings/ui.lm2#L6591)
- [`ui\nk_hsv_f`](../../docs/core_catalog/bindings/ui.lm2#L1172)
- [`ui\nk_hsv_fv`](../../docs/core_catalog/bindings/ui.lm2#L6596)
- [`ui\nk_hsv_iv`](../../docs/core_catalog/bindings/ui.lm2#L6601)
- [`ui\nk_hsva`](../../docs/core_catalog/bindings/ui.lm2#L1290)
- [`ui\nk_hsva_bv`](../../docs/core_catalog/bindings/ui.lm2#L6611)
- [`ui\nk_hsva_colorf`](../../docs/core_catalog/bindings/ui.lm2#L1185)
- [`ui\nk_hsva_colorfv`](../../docs/core_catalog/bindings/ui.lm2#L6418)
- [`ui\nk_hsva_f`](../../docs/core_catalog/bindings/ui.lm2#L1190)
- [`ui\nk_hsva_fv`](../../docs/core_catalog/bindings/ui.lm2#L6616)
- [`ui\nk_hsva_iv`](../../docs/core_catalog/bindings/ui.lm2#L6621)
- [`ui\nk_rgb`](../../docs/core_catalog/bindings/ui.lm2#L1302)
- [`ui\nk_rgb_bv`](../../docs/core_catalog/bindings/ui.lm2#L6646)
- [`ui\nk_rgb_cf`](../../docs/core_catalog/bindings/ui.lm2#L5734)
- [`ui\nk_rgb_f`](../../docs/core_catalog/bindings/ui.lm2#L1212)
- [`ui\nk_rgb_factor`](../../docs/core_catalog/bindings/ui.lm2#L1398)
- [`ui\nk_rgb_fv`](../../docs/core_catalog/bindings/ui.lm2#L6651)
- [`ui\nk_rgb_hex`](../../docs/core_catalog/bindings/ui.lm2#L6656)
- [`ui\nk_rgb_iv`](../../docs/core_catalog/bindings/ui.lm2#L6661)
- [`ui\nk_rgba`](../../docs/core_catalog/bindings/ui.lm2#L1315)
- [`ui\nk_rgba_bv`](../../docs/core_catalog/bindings/ui.lm2#L6676)
- [`ui\nk_rgba_cf`](../../docs/core_catalog/bindings/ui.lm2#L5739)
- [`ui\nk_rgba_f`](../../docs/core_catalog/bindings/ui.lm2#L1225)
- [`ui\nk_rgba_fv`](../../docs/core_catalog/bindings/ui.lm2#L6681)
- [`ui\nk_rgba_hex`](../../docs/core_catalog/bindings/ui.lm2#L6666)
- [`ui\nk_rgba_iv`](../../docs/core_catalog/bindings/ui.lm2#L6686)
- [`ui\nk_rgba_u32`](../../docs/core_catalog/bindings/ui.lm2#L5786)
- [`ui\nk_style_get_color_by_name`](../../docs/core_catalog/bindings/ui.lm2#L5693)
- [`ui\nk_style_item_color`](../../docs/core_catalog/bindings/ui.lm2#L5724)
- [`ui\nk_style_pop_color`](../../docs/core_catalog/bindings/ui.lm2#L6056)
- [`ui\nk_style_push_color`](../../docs/core_catalog/bindings/ui.lm2#L4665)

### Style state

Style settings apply to subsequent widgets; temporary changes form push/pop pairs.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`ctx`) | The context whose style or cursor is set. |
| `arg2` (`table`) | The input NK_COLOR_COUNT-color table for style_from_table. |
| `arg2` (`cursors`), `arg2` (`cursor`), `arg3` (`c`), `arg2` (`c`) | Load_all_cursors reads NK_CURSOR_COUNT nk_cursor structures. Load_cursor takes a cursor ID and description c; set_cursor takes an ID in its c. |
| `arg1`, `arg2`, `arg3` | For style_push_*, arg1 is the context, arg2 the target-field address, and arg3 the new value of the matching type. The paired pop takes arg1 and restores the field. |

- [`ui\nk_style_default`](../../docs/core_catalog/bindings/ui.lm2#L6046)
- [`ui\nk_style_from_table`](../../docs/core_catalog/bindings/ui.lm2#L6247)
- [`ui\nk_style_load_all_cursors`](../../docs/core_catalog/bindings/ui.lm2#L6252)
- [`ui\nk_style_load_cursor`](../../docs/core_catalog/bindings/ui.lm2#L2539)
- [`ui\nk_style_pop_flags`](../../docs/core_catalog/bindings/ui.lm2#L6061)
- [`ui\nk_style_pop_float`](../../docs/core_catalog/bindings/ui.lm2#L6066)
- [`ui\nk_style_pop_style_item`](../../docs/core_catalog/bindings/ui.lm2#L6076)
- [`ui\nk_style_pop_vec2`](../../docs/core_catalog/bindings/ui.lm2#L6081)
- [`ui\nk_style_push_flags`](../../docs/core_catalog/bindings/ui.lm2#L4821)
- [`ui\nk_style_push_float`](../../docs/core_catalog/bindings/ui.lm2#L3896)
- [`ui\nk_style_push_style_item`](../../docs/core_catalog/bindings/ui.lm2#L4670)
- [`ui\nk_style_push_vec2`](../../docs/core_catalog/bindings/ui.lm2#L4675)
- [`ui\nk_style_set_cursor`](../../docs/core_catalog/bindings/ui.lm2#L2127)

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
