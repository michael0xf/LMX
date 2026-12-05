# Styles and colors

Styles and colors — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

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

- `ui\mu_color`
- `ui\nk_color_cf`
- `ui\nk_color_d`
- `ui\nk_color_dv`
- `ui\nk_color_f`
- `ui\nk_color_fv`
- `ui\nk_color_hex_rgb`
- `ui\nk_color_hex_rgba`
- `ui\nk_color_hsv_b`
- `ui\nk_color_hsv_bv`
- `ui\nk_color_hsv_f`
- `ui\nk_color_hsv_fv`
- `ui\nk_color_hsv_i`
- `ui\nk_color_hsv_iv`
- `ui\nk_color_hsva_b`
- `ui\nk_color_hsva_bv`
- `ui\nk_color_hsva_f`
- `ui\nk_color_hsva_fv`
- `ui\nk_color_hsva_i`
- `ui\nk_color_hsva_iv`
- `ui\nk_color_u32`
- `ui\nk_colorf_hsva_f`
- `ui\nk_colorf_hsva_fv`
- `ui\nk_hsv`
- `ui\nk_hsv_bv`
- `ui\nk_hsv_f`
- `ui\nk_hsv_fv`
- `ui\nk_hsv_iv`
- `ui\nk_hsva`
- `ui\nk_hsva_bv`
- `ui\nk_hsva_colorf`
- `ui\nk_hsva_colorfv`
- `ui\nk_hsva_f`
- `ui\nk_hsva_fv`
- `ui\nk_hsva_iv`
- `ui\nk_rgb`
- `ui\nk_rgb_bv`
- `ui\nk_rgb_cf`
- `ui\nk_rgb_f`
- `ui\nk_rgb_factor`
- `ui\nk_rgb_fv`
- `ui\nk_rgb_hex`
- `ui\nk_rgb_iv`
- `ui\nk_rgba`
- `ui\nk_rgba_bv`
- `ui\nk_rgba_cf`
- `ui\nk_rgba_f`
- `ui\nk_rgba_fv`
- `ui\nk_rgba_hex`
- `ui\nk_rgba_iv`
- `ui\nk_rgba_u32`
- `ui\nk_style_get_color_by_name`
- `ui\nk_style_item_color`
- `ui\nk_style_pop_color`
- `ui\nk_style_push_color`

### Style state

Style settings apply to subsequent widgets; temporary changes form push/pop pairs.

- `ui\nk_style_default`
- `ui\nk_style_from_table`
- `ui\nk_style_load_all_cursors`
- `ui\nk_style_load_cursor`
- `ui\nk_style_pop_flags`
- `ui\nk_style_pop_float`
- `ui\nk_style_pop_style_item`
- `ui\nk_style_pop_vec2`
- `ui\nk_style_push_flags`
- `ui\nk_style_push_float`
- `ui\nk_style_push_style_item`
- `ui\nk_style_push_vec2`
- `ui\nk_style_set_cursor`

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
