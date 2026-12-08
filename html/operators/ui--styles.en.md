# Styles and colors

Styles and colors — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui`.

A style stores colors, dimensions, padding and widget appearance. Set a persistent theme in interface state; apply temporary changes with a push/pop pair around the affected widgets.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lm2) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L9) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L916) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |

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

- [`ui\mu_color`](../../docs/core_catalog/bindings/ui.lm2#L23)

  **Call shape [`mu_color`](../../docs/core_catalog/bindings/ui.lm2#L23):**

  ```lm2
  ui\microui\mu_color(input_r input_g input_b input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-90)

  Source: [microui.h:218](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L218) · [microui.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_b443fcf4cc0970b5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_color](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L218)

- [`ui\nk_color_cf`](../../docs/core_catalog/bindings/ui.lm2#L9187)

  **Call shape [`nk_color_cf`](../../docs/core_catalog/bindings/ui.lm2#L9187):**

  ```lm2
  ui\nuklear\nk_color_cf(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8286)

  Source: [nuklear.h:3995](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3995) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a15376dbc751539b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_cf](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3995)

- [`ui\nk_color_d`](../../docs/core_catalog/bindings/ui.lm2#L2719)

  **Call shape [`nk_color_d`](../../docs/core_catalog/bindings/ui.lm2#L2719):**

  ```lm2
  ui\nuklear\nk_color_d(input_r input_g input_b input_a input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8293)

  Source: [nuklear.h:3996](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3996) · [nuklear.h:3996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3996)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_29a48e9e4733a413).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_d](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3996)

- [`ui\nk_color_dv`](../../docs/core_catalog/bindings/ui.lm2#L2730)

  **Call shape [`nk_color_dv`](../../docs/core_catalog/bindings/ui.lm2#L2730):**

  ```lm2
  ui\nuklear\nk_color_dv(input_rgba_out input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8302)

  Source: [nuklear.h:3997](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3997) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5506a065a8649e62).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_dv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3997)

- [`ui\nk_color_f`](../../docs/core_catalog/bindings/ui.lm2#L2764)

  color (conversion nuklear --> user)

  **Call shape [`nk_color_f`](../../docs/core_catalog/bindings/ui.lm2#L2764):**

  ```lm2
  ui\nuklear\nk_color_f(input_r input_g input_b input_a input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8272)

  Source: [nuklear.h:3992](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3992) · [nuklear.h:3993](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3993)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1ed666d79dafab75).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_f](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3993)

- [`ui\nk_color_fv`](../../docs/core_catalog/bindings/ui.lm2#L2827)

  **Call shape [`nk_color_fv`](../../docs/core_catalog/bindings/ui.lm2#L2827):**

  ```lm2
  ui\nuklear\nk_color_fv(input_rgba_out input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8281)

  Source: [nuklear.h:3994](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3994) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a5b09c1deccac6e7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_fv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3994)

- [`ui\nk_color_hex_rgb`](../../docs/core_catalog/bindings/ui.lm2#L2102)

  **Call shape [`nk_color_hex_rgb`](../../docs/core_catalog/bindings/ui.lm2#L2102):**

  ```lm2
  ui\nuklear\nk_color_hex_rgb(input_output input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8083)

  Source: [nuklear.h:4001](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4001) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_68804166819f5f00).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_hex_rgb](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4001)

- [`ui\nk_color_hex_rgba`](../../docs/core_catalog/bindings/ui.lm2#L2108)

  **Call shape [`nk_color_hex_rgba`](../../docs/core_catalog/bindings/ui.lm2#L2108):**

  ```lm2
  ui\nuklear\nk_color_hex_rgba(input_output input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8068)

  Source: [nuklear.h:4000](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4000) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8ddd3f628badb982).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_hex_rgba](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4000)

- [`ui\nk_color_hsv_b`](../../docs/core_catalog/bindings/ui.lm2#L2923)

  **Call shape [`nk_color_hsv_b`](../../docs/core_catalog/bindings/ui.lm2#L2923):**

  ```lm2
  ui\nuklear\nk_color_hsv_b(input_out_h input_out_s input_out_v input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8400)

  Source: [nuklear.h:4004](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4004) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_adaeaf0cfc12bc3d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_hsv_b](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4004)

- [`ui\nk_color_hsv_bv`](../../docs/core_catalog/bindings/ui.lm2#L2934)

  **Call shape [`nk_color_hsv_bv`](../../docs/core_catalog/bindings/ui.lm2#L2934):**

  ```lm2
  ui\nuklear\nk_color_hsv_bv(input_hsv_out input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8414)

  Source: [nuklear.h:4006](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4006) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_75cf8f1ce1503f98).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_hsv_bv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4006)

- [`ui\nk_color_hsv_f`](../../docs/core_catalog/bindings/ui.lm2#L2796)

  **Call shape [`nk_color_hsv_f`](../../docs/core_catalog/bindings/ui.lm2#L2796):**

  ```lm2
  ui\nuklear\nk_color_hsv_f(input_out_h input_out_s input_out_v input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8307)

  Source: [nuklear.h:4007](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4007) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_20f124cf16cca9c1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_hsv_f](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4007)

- [`ui\nk_color_hsv_fv`](../../docs/core_catalog/bindings/ui.lm2#L2807)

  **Call shape [`nk_color_hsv_fv`](../../docs/core_catalog/bindings/ui.lm2#L2807):**

  ```lm2
  ui\nuklear\nk_color_hsv_fv(input_hsv_out input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8313)

  Source: [nuklear.h:4008](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4008) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_aa2f2ed705af0edf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_hsv_fv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4008)

- [`ui\nk_color_hsv_i`](../../docs/core_catalog/bindings/ui.lm2#L2870)

  **Call shape [`nk_color_hsv_i`](../../docs/core_catalog/bindings/ui.lm2#L2870):**

  ```lm2
  ui\nuklear\nk_color_hsv_i(input_out_h input_out_s input_out_v input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8394)

  Source: [nuklear.h:4003](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4003) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_95b970ba83a95117).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_hsv_i](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4003)

- [`ui\nk_color_hsv_iv`](../../docs/core_catalog/bindings/ui.lm2#L2881)

  **Call shape [`nk_color_hsv_iv`](../../docs/core_catalog/bindings/ui.lm2#L2881):**

  ```lm2
  ui\nuklear\nk_color_hsv_iv(input_hsv_out input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8409)

  Source: [nuklear.h:4005](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4005) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_43face6545da4a10).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_hsv_iv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4005)

- [`ui\nk_color_hsva_b`](../../docs/core_catalog/bindings/ui.lm2#L2908)

  **Call shape [`nk_color_hsva_b`](../../docs/core_catalog/bindings/ui.lm2#L2908):**

  ```lm2
  ui\nuklear\nk_color_hsva_b(input_h input_s input_v input_a input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8384)

  Source: [nuklear.h:4011](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4011) · [nuklear.h:4011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4011)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_44ab7ede144a38ff).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_hsva_b](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4011)

- [`ui\nk_color_hsva_bv`](../../docs/core_catalog/bindings/ui.lm2#L2944)

  **Call shape [`nk_color_hsva_bv`](../../docs/core_catalog/bindings/ui.lm2#L2944):**

  ```lm2
  ui\nuklear\nk_color_hsva_bv(input_hsva_out input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8374)

  Source: [nuklear.h:4013](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4013) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ff83acbf36f0ce72).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_hsva_bv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4013)

- [`ui\nk_color_hsva_f`](../../docs/core_catalog/bindings/ui.lm2#L2747)

  **Call shape [`nk_color_hsva_f`](../../docs/core_catalog/bindings/ui.lm2#L2747):**

  ```lm2
  ui\nuklear\nk_color_hsva_f(input_out_h input_out_s input_out_v input_out_a input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8345)

  Source: [nuklear.h:4014](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4014) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6a09c9d78f3b5379).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_hsva_f](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4014)

- [`ui\nk_color_hsva_fv`](../../docs/core_catalog/bindings/ui.lm2#L2817)

  **Call shape [`nk_color_hsva_fv`](../../docs/core_catalog/bindings/ui.lm2#L2817):**

  ```lm2
  ui\nuklear\nk_color_hsva_fv(input_hsva_out input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8353)

  Source: [nuklear.h:4015](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4015) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4c28c160b5b19679).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_hsva_fv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4015)

- [`ui\nk_color_hsva_i`](../../docs/core_catalog/bindings/ui.lm2#L2855)

  **Call shape [`nk_color_hsva_i`](../../docs/core_catalog/bindings/ui.lm2#L2855):**

  ```lm2
  ui\nuklear\nk_color_hsva_i(input_h input_s input_v input_a input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8358)

  Source: [nuklear.h:4010](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4010) · [nuklear.h:4010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4010)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_85e5dda63eeb4017).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_hsva_i](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4010)

- [`ui\nk_color_hsva_iv`](../../docs/core_catalog/bindings/ui.lm2#L2891)

  **Call shape [`nk_color_hsva_iv`](../../docs/core_catalog/bindings/ui.lm2#L2891):**

  ```lm2
  ui\nuklear\nk_color_hsva_iv(input_hsva_out input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8369)

  Source: [nuklear.h:4012](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4012) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_df16eaee5cdc8e47).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_hsva_iv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4012)

- [`ui\nk_color_u32`](../../docs/core_catalog/bindings/ui.lm2#L9178)

  **Call shape [`nk_color_u32`](../../docs/core_catalog/bindings/ui.lm2#L9178):**

  ```lm2
  ui\nuklear\nk_color_u32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8263)

  Source: [nuklear.h:3999](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3999) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6f3677648d63bcac).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_u32](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3999)

- [`ui\nk_colorf_hsva_f`](../../docs/core_catalog/bindings/ui.lm2#L2781)

  **Call shape [`nk_colorf_hsva_f`](../../docs/core_catalog/bindings/ui.lm2#L2781):**

  ```lm2
  ui\nuklear\nk_colorf_hsva_f(input_out_h input_out_s input_out_v input_out_a input_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8319)

  Source: [nuklear.h:3977](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3977) · [nuklear.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L458)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ceb7a6bedf9925b5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_colorf_hsva_f](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3977)

- [`ui\nk_colorf_hsva_fv`](../../docs/core_catalog/bindings/ui.lm2#L2838)

  **Upstream usage excerpt:**

  ```c
      combo_color2.g = nk_propertyf(ctx, "#G:", 0, combo_color2.g, 1.0f, 0.01f,0.005f);
      combo_color2.b = nk_propertyf(ctx, "#B:", 0, combo_color2.b, 1.0f, 0.01f,0.005f);
      combo_color2.a = nk_propertyf(ctx, "#A:", 0, combo_color2.a, 1.0f, 0.01f,0.005f);
  } else {
      float hsva[4];
      nk_colorf_hsva_fv(hsva, combo_color2);
      hsva[0] = nk_propertyf(ctx, "#H:", 0, hsva[0], 1.0f, 0.01f,0.05f);
      hsva[1] = nk_propertyf(ctx, "#S:", 0, hsva[1], 1.0f, 0.01f,0.05f);
      hsva[2] = nk_propertyf(ctx, "#V:", 0, hsva[2], 1.0f, 0.01f,0.05f);
      hsva[3] = nk_propertyf(ctx, "#A:", 0, hsva[3], 1.0f, 0.01f,0.05f);
      combo_color2 = nk_hsva_colorfv(hsva);
  }
  nk_combo_end(ctx);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_colorf_hsva_fv`](../../docs/core_catalog/bindings/ui.lm2#L2838):**

  ```lm2
  ui\nuklear\nk_colorf_hsva_fv(input_hsva input_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8340)

  Source: [nuklear.h:3978](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3978) · [overview.c:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L467)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f00c8bb4770355ba).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_colorf_hsva_fv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3978)

- [`ui\nk_hsv`](../../docs/core_catalog/bindings/ui.lm2#L1698)

  **Call shape [`nk_hsv`](../../docs/core_catalog/bindings/ui.lm2#L1698):**

  ```lm2
  ui\nuklear\nk_hsv(input_h input_s input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8176)

  Source: [nuklear.h:3980](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3980) · [nuklear.h:3980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3980)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ac591a093b82b70f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_hsv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3980)

- [`ui\nk_hsv_bv`](../../docs/core_catalog/bindings/ui.lm2#L8364)

  **Call shape [`nk_hsv_bv`](../../docs/core_catalog/bindings/ui.lm2#L8364):**

  ```lm2
  ui\nuklear\nk_hsv_bv(input_hsv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8186)

  Source: [nuklear.h:3982](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3982) · [nuklear.h:3982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3982)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e85dd5e94a74ec6b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_hsv_bv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3982)

- [`ui\nk_hsv_f`](../../docs/core_catalog/bindings/ui.lm2#L1573)

  **Call shape [`nk_hsv_f`](../../docs/core_catalog/bindings/ui.lm2#L1573):**

  ```lm2
  ui\nuklear\nk_hsv_f(input_h input_s input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8191)

  Source: [nuklear.h:3983](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3983) · [nuklear.h:3983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3983)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9b10eee5dbe1b1b6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_hsv_f](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3983)

- [`ui\nk_hsv_fv`](../../docs/core_catalog/bindings/ui.lm2#L999)

  **Call shape [`nk_hsv_fv`](../../docs/core_catalog/bindings/ui.lm2#L999):**

  ```lm2
  ui\nuklear\nk_hsv_fv(input_hsv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8196)

  Source: [nuklear.h:3984](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3984) · [nuklear.h:3984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3984)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_dfa0d71a8a80a6cb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_hsv_fv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3984)

- [`ui\nk_hsv_iv`](../../docs/core_catalog/bindings/ui.lm2#L1054)

  **Call shape [`nk_hsv_iv`](../../docs/core_catalog/bindings/ui.lm2#L1054):**

  ```lm2
  ui\nuklear\nk_hsv_iv(input_hsv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8181)

  Source: [nuklear.h:3981](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3981) · [nuklear.h:3981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3981)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2b2276d440ccf77c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_hsv_iv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3981)

- [`ui\nk_hsva`](../../docs/core_catalog/bindings/ui.lm2#L1713)

  **Call shape [`nk_hsva`](../../docs/core_catalog/bindings/ui.lm2#L1713):**

  ```lm2
  ui\nuklear\nk_hsva(input_h input_s input_v input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8201)

  Source: [nuklear.h:3986](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3986) · [nuklear.h:3986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3986)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_aa6e6d83a5557c22).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_hsva](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3986)

- [`ui\nk_hsva_bv`](../../docs/core_catalog/bindings/ui.lm2#L8373)

  **Call shape [`nk_hsva_bv`](../../docs/core_catalog/bindings/ui.lm2#L8373):**

  ```lm2
  ui\nuklear\nk_hsva_bv(input_hsva)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8215)

  Source: [nuklear.h:3988](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3988) · [nuklear.h:3988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3988)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_31f38fcb2ee37a18).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_hsva_bv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3988)

- [`ui\nk_hsva_colorf`](../../docs/core_catalog/bindings/ui.lm2#L1603)

  **Call shape [`nk_hsva_colorf`](../../docs/core_catalog/bindings/ui.lm2#L1603):**

  ```lm2
  ui\nuklear\nk_hsva_colorf(input_h input_s input_v input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8220)

  Source: [nuklear.h:3975](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3975) · [nuklear.h:3975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3975)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d864a24d1cf154dc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_hsva_colorf](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3975)

- [`ui\nk_hsva_colorfv`](../../docs/core_catalog/bindings/ui.lm2#L990)

  **Upstream usage excerpt:**

  ```c
          nk_colorf_hsva_fv(hsva, combo_color2);
          hsva[0] = nk_propertyf(ctx, "#H:", 0, hsva[0], 1.0f, 0.01f,0.05f);
          hsva[1] = nk_propertyf(ctx, "#S:", 0, hsva[1], 1.0f, 0.01f,0.05f);
          hsva[2] = nk_propertyf(ctx, "#V:", 0, hsva[2], 1.0f, 0.01f,0.05f);
          hsva[3] = nk_propertyf(ctx, "#A:", 0, hsva[3], 1.0f, 0.01f,0.05f);
          combo_color2 = nk_hsva_colorfv(hsva);
      }
      nk_combo_end(ctx);
  }
  /* progressbar combobox */
  sum = prog_a + prog_b + prog_c + prog_d;
  sprintf(buffer, "%lu", sum);
  if (nk_combo_begin_label(ctx, buffer, nk_vec2(200,200))) {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_hsva_colorfv`](../../docs/core_catalog/bindings/ui.lm2#L990):**

  ```lm2
  ui\nuklear\nk_hsva_colorfv(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8247)

  Source: [nuklear.h:3976](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3976) · [overview.c:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L472)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3c9a377283576eae).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_hsva_colorfv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3976)

- [`ui\nk_hsva_f`](../../docs/core_catalog/bindings/ui.lm2#L1588)

  **Call shape [`nk_hsva_f`](../../docs/core_catalog/bindings/ui.lm2#L1588):**

  ```lm2
  ui\nuklear\nk_hsva_f(input_h input_s input_v input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8252)

  Source: [nuklear.h:3989](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3989) · [nuklear.h:3989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3989)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_71aa825ef40148bd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_hsva_f](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3989)

- [`ui\nk_hsva_fv`](../../docs/core_catalog/bindings/ui.lm2#L1008)

  **Call shape [`nk_hsva_fv`](../../docs/core_catalog/bindings/ui.lm2#L1008):**

  ```lm2
  ui\nuklear\nk_hsva_fv(input_hsva)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8258)

  Source: [nuklear.h:3990](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3990) · [nuklear.h:3990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3990)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_62e15260e9cee9f3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_hsva_fv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3990)

- [`ui\nk_hsva_iv`](../../docs/core_catalog/bindings/ui.lm2#L1063)

  **Call shape [`nk_hsva_iv`](../../docs/core_catalog/bindings/ui.lm2#L1063):**

  ```lm2
  ui\nuklear\nk_hsva_iv(input_hsva)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8210)

  Source: [nuklear.h:3987](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3987) · [nuklear.h:3987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3987)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e2f1b99486e11ee3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_hsva_iv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3987)

- [`ui\nk_rgb`](../../docs/core_catalog/bindings/ui.lm2#L1726)

  **Upstream usage excerpt:**

  ```c
  static void
  canvas(struct nk_context *ctx)
  {
          struct nk_canvas canvas;
          if (canvas_begin(ctx, &canvas, NK_WINDOW_BORDER|NK_WINDOW_MOVABLE|NK_WINDOW_SCALABLE|
              NK_WINDOW_CLOSABLE|NK_WINDOW_MINIMIZABLE|NK_WINDOW_TITLE, 10, 10, 500, 550, nk_rgb(250,250,250)))
          {
              float x = canvas.painter->clip.x, y = canvas.painter->clip.y;

              nk_fill_rect(canvas.painter, nk_rect(x + 15, y + 15, 210, 210), 5, nk_rgb(247, 230, 154));
              nk_fill_rect(canvas.painter, nk_rect(x + 20, y + 20, 200, 200), 5, nk_rgb(188, 174, 118));
              /* nk_draw_text(canvas.painter, nk_rect(x + 30, y + 30, 150, 20), "Text to draw", 12, &font->handle, nk_rgb(188,174,118), nk_rgb(0,0,0)); */
              nk_fill_rect(canvas.painter, nk_rect(x + 250, y + 20, 100, 100), 0, nk_rgb(0,0,255));
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_rgb`](../../docs/core_catalog/bindings/ui.lm2#L1726):**

  ```lm2
  ui\nuklear\nk_rgb(input_r input_g input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8106)

  Source: [nuklear.h:3957](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3957) · [canvas.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0ce6935ae3b0c3a4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_rgb](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3957)

- [`ui\nk_rgb_bv`](../../docs/core_catalog/bindings/ui.lm2#L8382)

  **Call shape [`nk_rgb_bv`](../../docs/core_catalog/bindings/ui.lm2#L8382):**

  ```lm2
  ui\nuklear\nk_rgb_bv(input_rgb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8121)

  Source: [nuklear.h:3959](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3959) · [nuklear.h:3959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3959)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7b648df8f9ecabe1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_rgb_bv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3959)

- [`ui\nk_rgb_cf`](../../docs/core_catalog/bindings/ui.lm2#L9216)

  **Upstream usage excerpt:**

  ```c
      nk_label(ctx, "A:", NK_TEXT_LEFT);
      combo_color.a = (nk_byte)nk_slide_int(ctx, 0, combo_color.a , 255, 5);
      nk_combo_end(ctx);
  }
  /* complex color combobox */
  if (nk_combo_begin_color(ctx, nk_rgb_cf(combo_color2), nk_vec2(200,400))) {
      enum color_mode {COL_RGB, COL_HSV};
      static int col_mode = COL_RGB;
      #ifndef DEMO_DO_NOT_USE_COLOR_PICKER
      nk_layout_row_dynamic(ctx, 120, 1);
      combo_color2 = nk_color_picker(ctx, combo_color2, NK_RGBA);
      #endif

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_rgb_cf`](../../docs/core_catalog/bindings/ui.lm2#L9216):**

  ```lm2
  ui\nuklear\nk_rgb_cf(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8171)

  Source: [nuklear.h:3962](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3962) · [overview.c:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L447)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3f897587b2b61620).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_rgb_cf](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3962)

- [`ui\nk_rgb_f`](../../docs/core_catalog/bindings/ui.lm2#L1625)

  **Call shape [`nk_rgb_f`](../../docs/core_catalog/bindings/ui.lm2#L1625):**

  ```lm2
  ui\nuklear\nk_rgb_f(input_r input_g input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8156)

  Source: [nuklear.h:3960](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3960) · [nuklear.h:3960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3960)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1ff2c3d88dfdb447).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_rgb_f](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3960)

- [`ui\nk_rgb_factor`](../../docs/core_catalog/bindings/ui.lm2#L8134)

  **Call shape [`nk_rgb_factor`](../../docs/core_catalog/bindings/ui.lm2#L8134):**

  ```lm2
  ui\nuklear\nk_rgb_factor(input_col input_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8024)

  Source: [nuklear.h:3964](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3964) · [nuklear.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b412b890669f4bd9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_rgb_factor](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3964)

- [`ui\nk_rgb_fv`](../../docs/core_catalog/bindings/ui.lm2#L1017)

  **Call shape [`nk_rgb_fv`](../../docs/core_catalog/bindings/ui.lm2#L1017):**

  ```lm2
  ui\nuklear\nk_rgb_fv(input_rgb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8166)

  Source: [nuklear.h:3961](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3961) · [nuklear.h:3961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3961)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b8ef74fae8e936ee).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_rgb_fv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3961)

- [`ui\nk_rgb_hex`](../../docs/core_catalog/bindings/ui.lm2#L934)

  **Call shape [`nk_rgb_hex`](../../docs/core_catalog/bindings/ui.lm2#L934):**

  ```lm2
  ui\nuklear\nk_rgb_hex(input_rgb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8044)

  Source: [nuklear.h:3963](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3963) · [nuklear.h:3963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3963)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7aa82e8f7616063c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_rgb_hex](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3963)

- [`ui\nk_rgb_iv`](../../docs/core_catalog/bindings/ui.lm2#L1072)

  **Call shape [`nk_rgb_iv`](../../docs/core_catalog/bindings/ui.lm2#L1072):**

  ```lm2
  ui\nuklear\nk_rgb_iv(input_rgb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8116)

  Source: [nuklear.h:3958](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3958) · [nuklear.h:3958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3958)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_19279726c1e6d0bc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_rgb_iv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3958)

- [`ui\nk_rgba`](../../docs/core_catalog/bindings/ui.lm2#L1741)

  **Call shape [`nk_rgba`](../../docs/core_catalog/bindings/ui.lm2#L1741):**

  ```lm2
  ui\nuklear\nk_rgba(input_r input_g input_b input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8034)

  Source: [nuklear.h:3966](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3966) · [nuklear.h:3966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3966)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_baa963325988524c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_rgba](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3966)

- [`ui\nk_rgba_bv`](../../docs/core_catalog/bindings/ui.lm2#L8391)

  **Call shape [`nk_rgba_bv`](../../docs/core_catalog/bindings/ui.lm2#L8391):**

  ```lm2
  ui\nuklear\nk_rgba_bv(input_rgba)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8101)

  Source: [nuklear.h:3969](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3969) · [nuklear.h:3969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3969)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b21960eb4c58737f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_rgba_bv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3969)

- [`ui\nk_rgba_cf`](../../docs/core_catalog/bindings/ui.lm2#L9221)

  **Call shape [`nk_rgba_cf`](../../docs/core_catalog/bindings/ui.lm2#L9221):**

  ```lm2
  ui\nuklear\nk_rgba_cf(input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8151)

  Source: [nuklear.h:3972](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3972) · [nuklear.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L458)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_68809e04bcad8e22).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_rgba_cf](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3972)

- [`ui\nk_rgba_f`](../../docs/core_catalog/bindings/ui.lm2#L1640)

  **Call shape [`nk_rgba_f`](../../docs/core_catalog/bindings/ui.lm2#L1640):**

  ```lm2
  ui\nuklear\nk_rgba_f(input_r input_g input_b input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8136)

  Source: [nuklear.h:3970](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3970) · [nuklear.h:3970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3970)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a092f11a4fe221ab).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_rgba_f](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3970)

- [`ui\nk_rgba_fv`](../../docs/core_catalog/bindings/ui.lm2#L1026)

  **Call shape [`nk_rgba_fv`](../../docs/core_catalog/bindings/ui.lm2#L1026):**

  ```lm2
  ui\nuklear\nk_rgba_fv(input_rgba)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8146)

  Source: [nuklear.h:3971](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3971) · [nuklear.h:3971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3971)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b627dfbb9e9e9a34).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_rgba_fv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3971)

- [`ui\nk_rgba_hex`](../../docs/core_catalog/bindings/ui.lm2#L939)

  **Call shape [`nk_rgba_hex`](../../docs/core_catalog/bindings/ui.lm2#L939):**

  ```lm2
  ui\nuklear\nk_rgba_hex(input_rgb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8056)

  Source: [nuklear.h:3973](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3973) · [nuklear.h:3973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3973)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_09ec9cf526995a02).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_rgba_hex](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3973)

- [`ui\nk_rgba_iv`](../../docs/core_catalog/bindings/ui.lm2#L1081)

  **Call shape [`nk_rgba_iv`](../../docs/core_catalog/bindings/ui.lm2#L1081):**

  ```lm2
  ui\nuklear\nk_rgba_iv(input_rgba)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8096)

  Source: [nuklear.h:3968](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3968) · [nuklear.h:3968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3968)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f9a81066a2f28bc2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_rgba_iv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3968)

- [`ui\nk_rgba_u32`](../../docs/core_catalog/bindings/ui.lm2#L8284)

  **Call shape [`nk_rgba_u32`](../../docs/core_catalog/bindings/ui.lm2#L8284):**

  ```lm2
  ui\nuklear\nk_rgba_u32(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8126)

  Source: [nuklear.h:3967](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3967) · [nuklear.h:3967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3967)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8072c0b362e01c7d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_rgba_u32](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3967)

- [`ui\nk_style_get_color_by_name`](../../docs/core_catalog/bindings/ui.lm2#L1509)

  **Call shape [`nk_style_get_color_by_name`](../../docs/core_catalog/bindings/ui.lm2#L1509):**

  ```lm2
  ui\nuklear\nk_style_get_color_by_name(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:18761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18761)

  Source: [nuklear.h:3933](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3933) · [nuklear.h:3933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3933)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_710a340570033087).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_get_color_by_name](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3933)

- [`ui\nk_style_item_color`](../../docs/core_catalog/bindings/ui.lm2#L9196)

  **Upstream usage excerpt:**

  ```c
  canvas->window_background = ctx->style.window.fixed_background;

  /* use the complete window space and set background */
  ctx->style.window.spacing = nk_vec2(0,0);
  ctx->style.window.padding = nk_vec2(0,0);
  ctx->style.window.fixed_background = nk_style_item_color(background_color);

  /* create/update window and set position + size */
  if (!nk_begin(ctx, "Canvas", nk_rect(x, y, width, height), NK_WINDOW_NO_SCROLLBAR|flags))
      return nk_false;

  /* allocate the complete window space for drawing */
  {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_style_item_color`](../../docs/core_catalog/bindings/ui.lm2#L9196):**

  ```lm2
  ui\nuklear\nk_style_item_color(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:18766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18766)

  Source: [nuklear.h:5651](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5651) · [canvas.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fb66355b563faf31).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_item_color](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L5651)

- [`ui\nk_style_pop_color`](../../docs/core_catalog/bindings/ui.lm2#L8738)

  **Call shape [`nk_style_pop_color`](../../docs/core_catalog/bindings/ui.lm2#L8738):**

  ```lm2
  ui\nuklear\nk_style_pop_color(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [nuklear.h:3951](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3951) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2246b4a8ad055fd3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_pop_color](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3951)

- [`ui\nk_style_push_color`](../../docs/core_catalog/bindings/ui.lm2#L6715)

  **Call shape [`nk_style_push_color`](../../docs/core_catalog/bindings/ui.lm2#L6715):**

  ```lm2
  ui\nuklear\nk_style_push_color(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [nuklear.h:3944](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3944) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_47cafc29b29dc96f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_push_color](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3944)

### Style state

Style settings apply to subsequent widgets; temporary changes form push/pop pairs.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`ctx`) | The context whose style or cursor is set. |
| `arg2` (`table`) | The input NK_COLOR_COUNT-color table for style_from_table. |
| `arg2` (`cursors`), `arg2` (`cursor`), `arg3` (`c`), `arg2` (`c`) | Load_all_cursors reads NK_CURSOR_COUNT nk_cursor structures. Load_cursor takes a cursor ID and description c; set_cursor takes an ID in its c. |
| `arg1`, `arg2`, `arg3` | For style_push_*, arg1 is the context, arg2 the target-field address, and arg3 the new value of the matching type. The paired pop takes arg1 and restores the field. |

- [`ui\nk_style_default`](../../docs/core_catalog/bindings/ui.lm2#L8941)

  **Call shape [`nk_style_default`](../../docs/core_catalog/bindings/ui.lm2#L8941):**

  ```lm2
  ui\nuklear\nk_style_default(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:18713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18713)

  Source: [nuklear.h:3929](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3929) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fc3be71f0040cef6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_default](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3929)

- [`ui\nk_style_from_table`](../../docs/core_catalog/bindings/ui.lm2#L6325)

  **Call shape [`nk_style_from_table`](../../docs/core_catalog/bindings/ui.lm2#L6325):**

  ```lm2
  ui\nuklear\nk_style_from_table(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:18798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18798)

  Source: [nuklear.h:3930](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3930) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_bf146f8e47e3f525).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_from_table](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3930)

- [`ui\nk_style_load_all_cursors`](../../docs/core_catalog/bindings/ui.lm2#L6353)

  **Call shape [`nk_style_load_all_cursors`](../../docs/core_catalog/bindings/ui.lm2#L6353):**

  ```lm2
  ui\nuklear\nk_style_load_all_cursors(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:19581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19581)

  Source: [nuklear.h:3932](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3932) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_80f91765b4382b13).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_load_all_cursors](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3932)

- [`ui\nk_style_load_cursor`](../../docs/core_catalog/bindings/ui.lm2#L5326)

  **Call shape [`nk_style_load_cursor`](../../docs/core_catalog/bindings/ui.lm2#L5326):**

  ```lm2
  ui\nuklear\nk_style_load_cursor(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:19571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19571)

  Source: [nuklear.h:3931](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3931) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5cdf09a75f220080).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_load_cursor](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3931)

- [`ui\nk_style_pop_flags`](../../docs/core_catalog/bindings/ui.lm2#L8744)

  **Call shape [`nk_style_pop_flags`](../../docs/core_catalog/bindings/ui.lm2#L8744):**

  ```lm2
  ui\nuklear\nk_style_pop_flags(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [nuklear.h:3950](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3950) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_802058d68ae163e2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_pop_flags](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3950)

- [`ui\nk_style_pop_float`](../../docs/core_catalog/bindings/ui.lm2#L8750)

  **Upstream usage excerpt:**

  ```c
          ctx->style.button.normal = ctx->style.button.active;
          current_tab = nk_button_label(ctx, names[i]) ? i: current_tab;
          ctx->style.button.normal = button_color;
      } else current_tab = nk_button_label(ctx, names[i]) ? i: current_tab;
  }
  nk_style_pop_float(ctx);

  /* Body */
  nk_layout_row_dynamic(ctx, 140, 1);
  if (nk_group_begin(ctx, "Notebook", NK_WINDOW_BORDER))
  {
      nk_style_pop_vec2(ctx);
      switch (current_tab) {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_style_pop_float`](../../docs/core_catalog/bindings/ui.lm2#L8750):**

  ```lm2
  ui\nuklear\nk_style_pop_float(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [nuklear.h:3947](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3947) · [overview.c:1159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1159)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c59d91329b46b7d8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_pop_float](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3947)

- [`ui\nk_style_pop_style_item`](../../docs/core_catalog/bindings/ui.lm2#L8762)

  **Call shape [`nk_style_pop_style_item`](../../docs/core_catalog/bindings/ui.lm2#L8762):**

  ```lm2
  ui\nuklear\nk_style_pop_style_item(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [nuklear.h:3949](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3949) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9dfd2c12ee0dd9c5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_pop_style_item](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3949)

- [`ui\nk_style_pop_vec2`](../../docs/core_catalog/bindings/ui.lm2#L8768)

  **Upstream usage excerpt:**

  ```c

  /* Body */
  nk_layout_row_dynamic(ctx, 140, 1);
  if (nk_group_begin(ctx, "Notebook", NK_WINDOW_BORDER))
  {
      nk_style_pop_vec2(ctx);
      switch (current_tab) {
      default: break;
      case CHART_LINE:
          nk_layout_row_dynamic(ctx, 100, 1);
          if (nk_chart_begin_colored(ctx, NK_CHART_LINES, nk_rgb(255,0,0), nk_rgb(150,0,0), 32, 0.0f, 1.0f)) {
              nk_chart_add_slot_colored(ctx, NK_CHART_LINES, nk_rgb(0,0,255), nk_rgb(0,0,150),32, -1.0f, 1.0f);
              for (i = 0, id = 0; i < 32; ++i) {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_style_pop_vec2`](../../docs/core_catalog/bindings/ui.lm2#L8768):**

  ```lm2
  ui\nuklear\nk_style_pop_vec2(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [nuklear.h:3948](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3948) · [overview.c:1165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1165)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6dac48410905e479).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_pop_vec2](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3948)

- [`ui\nk_style_push_flags`](../../docs/core_catalog/bindings/ui.lm2#L6607)

  **Call shape [`nk_style_push_flags`](../../docs/core_catalog/bindings/ui.lm2#L6607):**

  ```lm2
  ui\nuklear\nk_style_push_flags(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [nuklear.h:3943](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3943) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_dfc7f4e69d18c5b9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_push_flags](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3943)

- [`ui\nk_style_push_float`](../../docs/core_catalog/bindings/ui.lm2#L6592)

  **Upstream usage excerpt:**

  ```c
  float id = 0;
  int i;

  /* Header */
  nk_style_push_vec2(ctx, &ctx->style.window.spacing, nk_vec2(0,0));
  nk_style_push_float(ctx, &ctx->style.button.rounding, 0);
  nk_layout_row_begin(ctx, NK_STATIC, 20, 3);
  for (i = 0; i < 3; ++i) {
      /* make sure button perfectly fits text */
      const struct nk_user_font *f = ctx->style.font;
      float text_width = f->width(f->userdata, f->height, names[i], nk_strlen(names[i]));
      float widget_width = text_width + 3 * ctx->style.button.padding.x;
      nk_layout_row_push(ctx, widget_width);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_style_push_float`](../../docs/core_catalog/bindings/ui.lm2#L6592):**

  ```lm2
  ui\nuklear\nk_style_push_float(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [nuklear.h:3940](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3940) · [overview.c:1143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1143)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fd37e9cdfde7c8e7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_push_float](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3940)

- [`ui\nk_style_push_style_item`](../../docs/core_catalog/bindings/ui.lm2#L6787)

  **Call shape [`nk_style_push_style_item`](../../docs/core_catalog/bindings/ui.lm2#L6787):**

  ```lm2
  ui\nuklear\nk_style_push_style_item(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [nuklear.h:3942](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3942) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_54b023914d1897f9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_push_style_item](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3942)

- [`ui\nk_style_push_vec2`](../../docs/core_catalog/bindings/ui.lm2#L6802)

  **Upstream usage excerpt:**

  ```c
  const char *names[] = {"Lines", "Columns", "Mixed"};
  float id = 0;
  int i;

  /* Header */
  nk_style_push_vec2(ctx, &ctx->style.window.spacing, nk_vec2(0,0));
  nk_style_push_float(ctx, &ctx->style.button.rounding, 0);
  nk_layout_row_begin(ctx, NK_STATIC, 20, 3);
  for (i = 0; i < 3; ++i) {
      /* make sure button perfectly fits text */
      const struct nk_user_font *f = ctx->style.font;
      float text_width = f->width(f->userdata, f->height, names[i], nk_strlen(names[i]));
      float widget_width = text_width + 3 * ctx->style.button.padding.x;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_style_push_vec2`](../../docs/core_catalog/bindings/ui.lm2#L6802):**

  ```lm2
  ui\nuklear\nk_style_push_vec2(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [nuklear.h:3941](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3941) · [overview.c:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1142)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_837e79c0956088ad).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_push_vec2](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3941)

- [`ui\nk_style_set_cursor`](../../docs/core_catalog/bindings/ui.lm2#L5312)

  **Call shape [`nk_style_set_cursor`](../../docs/core_catalog/bindings/ui.lm2#L5312):**

  ```lm2
  ui\nuklear\nk_style_set_cursor(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:19548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19548)

  Source: [nuklear.h:3935](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3935) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_55957c74b9575ee2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_set_cursor](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3935)

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
