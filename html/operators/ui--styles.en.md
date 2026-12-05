# Styles and colors

Styles and colors — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui`.

A style stores colors, dimensions, padding and widget appearance. Set a persistent theme in interface state; apply temporary changes with a push/pop pair around the affected widgets.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_microui.lm3) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_nuklear.lm3) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |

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

- [`ui\mu_color`](../../docs/core_catalog/bindings/graphics_microui.lm3#L699)
- [`ui\nk_color_cf`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5981)
- [`ui\nk_color_d`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5993)
- [`ui\nk_color_dv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6009)
- [`ui\nk_color_f`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6022)
- [`ui\nk_color_fv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6038)
- [`ui\nk_color_hex_rgb`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6051)
- [`ui\nk_color_hex_rgba`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6064)
- [`ui\nk_color_hsv_b`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6077)
- [`ui\nk_color_hsv_bv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6092)
- [`ui\nk_color_hsv_f`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6105)
- [`ui\nk_color_hsv_fv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6120)
- [`ui\nk_color_hsv_i`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6133)
- [`ui\nk_color_hsv_iv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6148)
- [`ui\nk_color_hsva_b`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6161)
- [`ui\nk_color_hsva_bv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6177)
- [`ui\nk_color_hsva_f`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6190)
- [`ui\nk_color_hsva_fv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6206)
- [`ui\nk_color_hsva_i`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6219)
- [`ui\nk_color_hsva_iv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6235)
- [`ui\nk_color_u32`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6276)
- [`ui\nk_colorf_hsva_f`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6288)
- [`ui\nk_colorf_hsva_fv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6304)
- [`ui\nk_hsv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8017)
- [`ui\nk_hsv_bv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8031)
- [`ui\nk_hsv_f`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8043)
- [`ui\nk_hsv_fv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8057)
- [`ui\nk_hsv_iv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8069)
- [`ui\nk_hsva`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8081)
- [`ui\nk_hsva_bv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8096)
- [`ui\nk_hsva_colorf`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8108)
- [`ui\nk_hsva_colorfv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8123)
- [`ui\nk_hsva_f`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8135)
- [`ui\nk_hsva_fv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8150)
- [`ui\nk_hsva_iv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8162)
- [`ui\nk_rgb`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10270)
- [`ui\nk_rgb_bv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10284)
- [`ui\nk_rgb_cf`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10296)
- [`ui\nk_rgb_f`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10308)
- [`ui\nk_rgb_factor`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10322)
- [`ui\nk_rgb_fv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10335)
- [`ui\nk_rgb_hex`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10347)
- [`ui\nk_rgb_iv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10359)
- [`ui\nk_rgba`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10371)
- [`ui\nk_rgba_bv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10386)
- [`ui\nk_rgba_cf`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10398)
- [`ui\nk_rgba_f`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10410)
- [`ui\nk_rgba_fv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10425)
- [`ui\nk_rgba_hex`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10437)
- [`ui\nk_rgba_iv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10449)
- [`ui\nk_rgba_u32`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10461)
- [`ui\nk_style_get_color_by_name`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11503)
- [`ui\nk_style_item_color`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11527)
- [`ui\nk_style_pop_color`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11601)
- [`ui\nk_style_push_color`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11673)

### Style state

Style settings apply to subsequent widgets; temporary changes form push/pop pairs.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`ctx`) | The context whose style or cursor is set. |
| `arg2` (`table`) | The input NK_COLOR_COUNT-color table for style_from_table. |
| `arg2` (`cursors`), `arg2` (`cursor`), `arg3` (`c`), `arg2` (`c`) | Load_all_cursors reads NK_CURSOR_COUNT nk_cursor structures. Load_cursor takes a cursor ID and description c; set_cursor takes an ID in its c. |
| `arg1`, `arg2`, `arg3` | For style_push_*, arg1 is the context, arg2 the target-field address, and arg3 the new value of the matching type. The paired pop takes arg1 and restores the field. |

- [`ui\nk_style_default`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11478)
- [`ui\nk_style_from_table`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11490)
- [`ui\nk_style_load_all_cursors`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11574)
- [`ui\nk_style_load_cursor`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11587)
- [`ui\nk_style_pop_flags`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11613)
- [`ui\nk_style_pop_float`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11625)
- [`ui\nk_style_pop_style_item`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11649)
- [`ui\nk_style_pop_vec2`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11661)
- [`ui\nk_style_push_flags`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11687)
- [`ui\nk_style_push_float`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11701)
- [`ui\nk_style_push_style_item`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11728)
- [`ui\nk_style_push_vec2`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11742)
- [`ui\nk_style_set_cursor`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11756)

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
