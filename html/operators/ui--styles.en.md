# Styles and colors

Styles and colors — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui`.

A style stores colors, dimensions, padding and widget appearance. Set a persistent theme in interface state; apply temporary changes with a push/pop pair around the affected widgets.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_microui.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L9) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_nuklear.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L925) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |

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

- [`ui\mu_color`](../../docs/core_catalog/bindings/ui.lm2#L20)

  **Call shape [`mu_color`](../../docs/core_catalog/bindings/ui.lm2#L20):**

  ```lm2
  ui\microui\mu_color(input_r input_g input_b input_a)
  ```

  **C implementation:** [microui.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-90)

  Source: [microui.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-218) · [LMX adapter: ui.lm2:12](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12) · [microui.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-218) · [LMX adapter: ui.lm2:12](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_b443fcf4cc0970b5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:218 (microui: mu_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-218) · [LMX adapter: ui.lm2:12](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12)

- [`ui\nk_color_cf`](../../docs/core_catalog/bindings/ui.lm2#L8829)

  **Call shape [`nk_color_cf`](../../docs/core_catalog/bindings/ui.lm2#L8829):**

  ```lm2
  ui\nuklear\nk_color_cf(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:8286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8286) · [LMX adapter: ui.lm2:8824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8824)

  Source: [nuklear.h:3995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3995) · [LMX adapter: ui.lm2:8824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8824) · [nuklear.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-457) · [LMX adapter: ui.lm2:8824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8824)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a15376dbc751539b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3995 (nuklear: nk_color_cf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3995) · [LMX adapter: ui.lm2:8824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8824)

- [`ui\nk_color_d`](../../docs/core_catalog/bindings/ui.lm2#L2457)

  **Call shape [`nk_color_d`](../../docs/core_catalog/bindings/ui.lm2#L2457):**

  ```lm2
  ui\nuklear\nk_color_d(input_r input_g input_b input_a input_arg5)
  ```

  **Implementation in header:** [nuklear.h:8293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8293) · [LMX adapter: ui.lm2:2448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2448)

  Source: [nuklear.h:3996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3996) · [LMX adapter: ui.lm2:2448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2448) · [nuklear.h:3996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3996) · [LMX adapter: ui.lm2:2448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2448)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_29a48e9e4733a413).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3996 (nuklear: nk_color_d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3996) · [LMX adapter: ui.lm2:2448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2448)

- [`ui\nk_color_dv`](../../docs/core_catalog/bindings/ui.lm2#L2468)

  **Call shape [`nk_color_dv`](../../docs/core_catalog/bindings/ui.lm2#L2468):**

  ```lm2
  ui\nuklear\nk_color_dv(input_rgba_out input_arg2)
  ```

  **Implementation in header:** [nuklear.h:8302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8302) · [LMX adapter: ui.lm2:2462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2462)

  Source: [nuklear.h:3997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3997) · [LMX adapter: ui.lm2:2462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2462) · [nuklear.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-457) · [LMX adapter: ui.lm2:2462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2462)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5506a065a8649e62).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3997 (nuklear: nk_color_dv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3997) · [LMX adapter: ui.lm2:2462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2462)

- [`ui\nk_color_f`](../../docs/core_catalog/bindings/ui.lm2#L2496)

  color (conversion nuklear --> user)

  **Call shape [`nk_color_f`](../../docs/core_catalog/bindings/ui.lm2#L2496):**

  ```lm2
  ui\nuklear\nk_color_f(input_r input_g input_b input_a input_arg5)
  ```

  **Implementation in header:** [nuklear.h:8272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8272) · [LMX adapter: ui.lm2:2486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2486)

  Source: [nuklear.h:3992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3992) · [LMX adapter: ui.lm2:2486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2486) · [nuklear.h:3993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3993) · [LMX adapter: ui.lm2:2486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2486)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1ed666d79dafab75).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3993 (nuklear: nk_color_f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3993) · [LMX adapter: ui.lm2:2486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2486)

- [`ui\nk_color_fv`](../../docs/core_catalog/bindings/ui.lm2#L2554)

  **Call shape [`nk_color_fv`](../../docs/core_catalog/bindings/ui.lm2#L2554):**

  ```lm2
  ui\nuklear\nk_color_fv(input_rgba_out input_arg2)
  ```

  **Implementation in header:** [nuklear.h:8281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8281) · [LMX adapter: ui.lm2:2548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2548)

  Source: [nuklear.h:3994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3994) · [LMX adapter: ui.lm2:2548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2548) · [nuklear.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-457) · [LMX adapter: ui.lm2:2548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2548)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a5b09c1deccac6e7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3994 (nuklear: nk_color_fv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3994) · [LMX adapter: ui.lm2:2548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2548)

- [`ui\nk_color_hex_rgb`](../../docs/core_catalog/bindings/ui.lm2#L1845)

  **Call shape [`nk_color_hex_rgb`](../../docs/core_catalog/bindings/ui.lm2#L1845):**

  ```lm2
  ui\nuklear\nk_color_hex_rgb(input_output input_arg2)
  ```

  **Implementation in header:** [nuklear.h:8083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8083) · [LMX adapter: ui.lm2:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1839)

  Source: [nuklear.h:4001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4001) · [LMX adapter: ui.lm2:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1839) · [nuklear.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-457) · [LMX adapter: ui.lm2:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1839)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_68804166819f5f00).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4001 (nuklear: nk_color_hex_rgb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4001) · [LMX adapter: ui.lm2:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1839)

- [`ui\nk_color_hex_rgba`](../../docs/core_catalog/bindings/ui.lm2#L1851)

  **Call shape [`nk_color_hex_rgba`](../../docs/core_catalog/bindings/ui.lm2#L1851):**

  ```lm2
  ui\nuklear\nk_color_hex_rgba(input_output input_arg2)
  ```

  **Implementation in header:** [nuklear.h:8068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8068) · [LMX adapter: ui.lm2:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1839)

  Source: [nuklear.h:4000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4000) · [LMX adapter: ui.lm2:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1839) · [nuklear.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-457) · [LMX adapter: ui.lm2:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1839)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8ddd3f628badb982).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4000 (nuklear: nk_color_hex_rgba)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4000) · [LMX adapter: ui.lm2:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1839)

- [`ui\nk_color_hsv_b`](../../docs/core_catalog/bindings/ui.lm2#L2640)

  **Call shape [`nk_color_hsv_b`](../../docs/core_catalog/bindings/ui.lm2#L2640):**

  ```lm2
  ui\nuklear\nk_color_hsv_b(input_out_h input_out_s input_out_v input_arg4)
  ```

  **Implementation in header:** [nuklear.h:8400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8400) · [LMX adapter: ui.lm2:2632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2632)

  Source: [nuklear.h:4004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4004) · [LMX adapter: ui.lm2:2632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2632) · [nuklear.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-457) · [LMX adapter: ui.lm2:2632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2632)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_adaeaf0cfc12bc3d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4004 (nuklear: nk_color_hsv_b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4004) · [LMX adapter: ui.lm2:2632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2632)

- [`ui\nk_color_hsv_bv`](../../docs/core_catalog/bindings/ui.lm2#L2651)

  **Call shape [`nk_color_hsv_bv`](../../docs/core_catalog/bindings/ui.lm2#L2651):**

  ```lm2
  ui\nuklear\nk_color_hsv_bv(input_hsv_out input_arg2)
  ```

  **Implementation in header:** [nuklear.h:8414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8414) · [LMX adapter: ui.lm2:2645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2645)

  Source: [nuklear.h:4006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4006) · [LMX adapter: ui.lm2:2645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2645) · [nuklear.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-457) · [LMX adapter: ui.lm2:2645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2645)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_75cf8f1ce1503f98).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4006 (nuklear: nk_color_hsv_bv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4006) · [LMX adapter: ui.lm2:2645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2645)

- [`ui\nk_color_hsv_f`](../../docs/core_catalog/bindings/ui.lm2#L2523)

  **Call shape [`nk_color_hsv_f`](../../docs/core_catalog/bindings/ui.lm2#L2523):**

  ```lm2
  ui\nuklear\nk_color_hsv_f(input_out_h input_out_s input_out_v input_arg4)
  ```

  **Implementation in header:** [nuklear.h:8307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8307) · [LMX adapter: ui.lm2:2515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2515)

  Source: [nuklear.h:4007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4007) · [LMX adapter: ui.lm2:2515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2515) · [nuklear.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-457) · [LMX adapter: ui.lm2:2515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2515)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_20f124cf16cca9c1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4007 (nuklear: nk_color_hsv_f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4007) · [LMX adapter: ui.lm2:2515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2515)

- [`ui\nk_color_hsv_fv`](../../docs/core_catalog/bindings/ui.lm2#L2534)

  **Call shape [`nk_color_hsv_fv`](../../docs/core_catalog/bindings/ui.lm2#L2534):**

  ```lm2
  ui\nuklear\nk_color_hsv_fv(input_hsv_out input_arg2)
  ```

  **Implementation in header:** [nuklear.h:8313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8313) · [LMX adapter: ui.lm2:2528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2528)

  Source: [nuklear.h:4008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4008) · [LMX adapter: ui.lm2:2528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2528) · [nuklear.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-457) · [LMX adapter: ui.lm2:2528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2528)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_aa2f2ed705af0edf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4008 (nuklear: nk_color_hsv_fv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4008) · [LMX adapter: ui.lm2:2528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2528)

- [`ui\nk_color_hsv_i`](../../docs/core_catalog/bindings/ui.lm2#L2592)

  **Call shape [`nk_color_hsv_i`](../../docs/core_catalog/bindings/ui.lm2#L2592):**

  ```lm2
  ui\nuklear\nk_color_hsv_i(input_out_h input_out_s input_out_v input_arg4)
  ```

  **Implementation in header:** [nuklear.h:8394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8394) · [LMX adapter: ui.lm2:2584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2584)

  Source: [nuklear.h:4003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4003) · [LMX adapter: ui.lm2:2584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2584) · [nuklear.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-457) · [LMX adapter: ui.lm2:2584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2584)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_95b970ba83a95117).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4003 (nuklear: nk_color_hsv_i)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4003) · [LMX adapter: ui.lm2:2584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2584)

- [`ui\nk_color_hsv_iv`](../../docs/core_catalog/bindings/ui.lm2#L2603)

  **Call shape [`nk_color_hsv_iv`](../../docs/core_catalog/bindings/ui.lm2#L2603):**

  ```lm2
  ui\nuklear\nk_color_hsv_iv(input_hsv_out input_arg2)
  ```

  **Implementation in header:** [nuklear.h:8409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8409) · [LMX adapter: ui.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2597)

  Source: [nuklear.h:4005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4005) · [LMX adapter: ui.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2597) · [nuklear.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-457) · [LMX adapter: ui.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2597)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_43face6545da4a10).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4005 (nuklear: nk_color_hsv_iv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4005) · [LMX adapter: ui.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2597)

- [`ui\nk_color_hsva_b`](../../docs/core_catalog/bindings/ui.lm2#L2627)

  **Call shape [`nk_color_hsva_b`](../../docs/core_catalog/bindings/ui.lm2#L2627):**

  ```lm2
  ui\nuklear\nk_color_hsva_b(input_h input_s input_v input_a input_arg5)
  ```

  **Implementation in header:** [nuklear.h:8384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8384) · [LMX adapter: ui.lm2:2618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2618)

  Source: [nuklear.h:4011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4011) · [LMX adapter: ui.lm2:2618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2618) · [nuklear.h:4011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4011) · [LMX adapter: ui.lm2:2618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2618)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_44ab7ede144a38ff).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4011 (nuklear: nk_color_hsva_b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4011) · [LMX adapter: ui.lm2:2618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2618)

- [`ui\nk_color_hsva_bv`](../../docs/core_catalog/bindings/ui.lm2#L2661)

  **Call shape [`nk_color_hsva_bv`](../../docs/core_catalog/bindings/ui.lm2#L2661):**

  ```lm2
  ui\nuklear\nk_color_hsva_bv(input_hsva_out input_arg2)
  ```

  **Implementation in header:** [nuklear.h:8374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8374) · [LMX adapter: ui.lm2:2655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2655)

  Source: [nuklear.h:4013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4013) · [LMX adapter: ui.lm2:2655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2655) · [nuklear.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-457) · [LMX adapter: ui.lm2:2655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2655)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ff83acbf36f0ce72).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4013 (nuklear: nk_color_hsva_bv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4013) · [LMX adapter: ui.lm2:2655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2655)

- [`ui\nk_color_hsva_f`](../../docs/core_catalog/bindings/ui.lm2#L2482)

  **Call shape [`nk_color_hsva_f`](../../docs/core_catalog/bindings/ui.lm2#L2482):**

  ```lm2
  ui\nuklear\nk_color_hsva_f(input_out_h input_out_s input_out_v input_out_a input_arg5)
  ```

  **Implementation in header:** [nuklear.h:8345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8345) · [LMX adapter: ui.lm2:2473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2473)

  Source: [nuklear.h:4014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4014) · [LMX adapter: ui.lm2:2473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2473) · [nuklear.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-457) · [LMX adapter: ui.lm2:2473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2473)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6a09c9d78f3b5379).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4014 (nuklear: nk_color_hsva_f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4014) · [LMX adapter: ui.lm2:2473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2473)

- [`ui\nk_color_hsva_fv`](../../docs/core_catalog/bindings/ui.lm2#L2544)

  **Call shape [`nk_color_hsva_fv`](../../docs/core_catalog/bindings/ui.lm2#L2544):**

  ```lm2
  ui\nuklear\nk_color_hsva_fv(input_hsva_out input_arg2)
  ```

  **Implementation in header:** [nuklear.h:8353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8353) · [LMX adapter: ui.lm2:2538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2538)

  Source: [nuklear.h:4015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4015) · [LMX adapter: ui.lm2:2538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2538) · [nuklear.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-457) · [LMX adapter: ui.lm2:2538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2538)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4c28c160b5b19679).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4015 (nuklear: nk_color_hsva_fv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4015) · [LMX adapter: ui.lm2:2538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2538)

- [`ui\nk_color_hsva_i`](../../docs/core_catalog/bindings/ui.lm2#L2579)

  **Call shape [`nk_color_hsva_i`](../../docs/core_catalog/bindings/ui.lm2#L2579):**

  ```lm2
  ui\nuklear\nk_color_hsva_i(input_h input_s input_v input_a input_arg5)
  ```

  **Implementation in header:** [nuklear.h:8358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8358) · [LMX adapter: ui.lm2:2570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2570)

  Source: [nuklear.h:4010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4010) · [LMX adapter: ui.lm2:2570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2570) · [nuklear.h:4010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4010) · [LMX adapter: ui.lm2:2570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2570)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_85e5dda63eeb4017).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4010 (nuklear: nk_color_hsva_i)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4010) · [LMX adapter: ui.lm2:2570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2570)

- [`ui\nk_color_hsva_iv`](../../docs/core_catalog/bindings/ui.lm2#L2613)

  **Call shape [`nk_color_hsva_iv`](../../docs/core_catalog/bindings/ui.lm2#L2613):**

  ```lm2
  ui\nuklear\nk_color_hsva_iv(input_hsva_out input_arg2)
  ```

  **Implementation in header:** [nuklear.h:8369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8369) · [LMX adapter: ui.lm2:2607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2607)

  Source: [nuklear.h:4012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4012) · [LMX adapter: ui.lm2:2607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2607) · [nuklear.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-457) · [LMX adapter: ui.lm2:2607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2607)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_df16eaee5cdc8e47).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4012 (nuklear: nk_color_hsva_iv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4012) · [LMX adapter: ui.lm2:2607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2607)

- [`ui\nk_color_u32`](../../docs/core_catalog/bindings/ui.lm2#L8820)

  **Call shape [`nk_color_u32`](../../docs/core_catalog/bindings/ui.lm2#L8820):**

  ```lm2
  ui\nuklear\nk_color_u32(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:8263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8263) · [LMX adapter: ui.lm2:8815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8815)

  Source: [nuklear.h:3999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3999) · [LMX adapter: ui.lm2:8815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8815) · [nuklear.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-457) · [LMX adapter: ui.lm2:8815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8815)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6f3677648d63bcac).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3999 (nuklear: nk_color_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3999) · [LMX adapter: ui.lm2:8815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8815)

- [`ui\nk_colorf_hsva_f`](../../docs/core_catalog/bindings/ui.lm2#L2510)

  **Call shape [`nk_colorf_hsva_f`](../../docs/core_catalog/bindings/ui.lm2#L2510):**

  ```lm2
  ui\nuklear\nk_colorf_hsva_f(input_out_h input_out_s input_out_v input_out_a input_in)
  ```

  **Implementation in header:** [nuklear.h:8319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8319) · [LMX adapter: ui.lm2:2501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2501)

  Source: [nuklear.h:3977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3977) · [LMX adapter: ui.lm2:2501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2501) · [nuklear.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-458) · [LMX adapter: ui.lm2:2501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2501)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ceb7a6bedf9925b5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3977 (nuklear: nk_colorf_hsva_f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3977) · [LMX adapter: ui.lm2:2501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2501)

- [`ui\nk_colorf_hsva_fv`](../../docs/core_catalog/bindings/ui.lm2#L2565)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_colorf_hsva_fv`](../../docs/core_catalog/bindings/ui.lm2#L2565):**

  ```lm2
  ui\nuklear\nk_colorf_hsva_fv(input_hsva input_in)
  ```

  **Implementation in header:** [nuklear.h:8340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8340) · [LMX adapter: ui.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2559)

  Source: [nuklear.h:3978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3978) · [LMX adapter: ui.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2559) · [overview.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-467)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f00c8bb4770355ba).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3978 (nuklear: nk_colorf_hsva_fv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3978) · [LMX adapter: ui.lm2:2559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2559)

- [`ui\nk_hsv`](../../docs/core_catalog/bindings/ui.lm2#L1480)

  **Call shape [`nk_hsv`](../../docs/core_catalog/bindings/ui.lm2#L1480):**

  ```lm2
  ui\nuklear\nk_hsv(input_h input_s input_v)
  ```

  **Implementation in header:** [nuklear.h:8176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8176) · [LMX adapter: ui.lm2:1473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1473)

  Source: [nuklear.h:3980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3980) · [LMX adapter: ui.lm2:1473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1473) · [nuklear.h:3980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3980) · [LMX adapter: ui.lm2:1473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1473)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ac591a093b82b70f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3980 (nuklear: nk_hsv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3980) · [LMX adapter: ui.lm2:1473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1473)

- [`ui\nk_hsv_bv`](../../docs/core_catalog/bindings/ui.lm2#L7990)

  **Call shape [`nk_hsv_bv`](../../docs/core_catalog/bindings/ui.lm2#L7990):**

  ```lm2
  ui\nuklear\nk_hsv_bv(input_hsv)
  ```

  **Implementation in header:** [nuklear.h:8186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8186) · [LMX adapter: ui.lm2:7985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7985)

  Source: [nuklear.h:3982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3982) · [LMX adapter: ui.lm2:7985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7985) · [nuklear.h:3982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3982) · [LMX adapter: ui.lm2:7985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7985)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e85dd5e94a74ec6b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3982 (nuklear: nk_hsv_bv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3982) · [LMX adapter: ui.lm2:7985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7985)

- [`ui\nk_hsv_f`](../../docs/core_catalog/bindings/ui.lm2#L1372)

  **Call shape [`nk_hsv_f`](../../docs/core_catalog/bindings/ui.lm2#L1372):**

  ```lm2
  ui\nuklear\nk_hsv_f(input_h input_s input_v)
  ```

  **Implementation in header:** [nuklear.h:8191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8191) · [LMX adapter: ui.lm2:1365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1365)

  Source: [nuklear.h:3983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3983) · [LMX adapter: ui.lm2:1365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1365) · [nuklear.h:3983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3983) · [LMX adapter: ui.lm2:1365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1365)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9b10eee5dbe1b1b6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3983 (nuklear: nk_hsv_f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3983) · [LMX adapter: ui.lm2:1365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1365)

- [`ui\nk_hsv_fv`](../../docs/core_catalog/bindings/ui.lm2#L998)

  **Call shape [`nk_hsv_fv`](../../docs/core_catalog/bindings/ui.lm2#L998):**

  ```lm2
  ui\nuklear\nk_hsv_fv(input_hsv)
  ```

  **Implementation in header:** [nuklear.h:8196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8196) · [LMX adapter: ui.lm2:993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-993)

  Source: [nuklear.h:3984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3984) · [LMX adapter: ui.lm2:993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-993) · [nuklear.h:3984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3984) · [LMX adapter: ui.lm2:993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-993)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_dfa0d71a8a80a6cb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3984 (nuklear: nk_hsv_fv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3984) · [LMX adapter: ui.lm2:993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-993)

- [`ui\nk_hsv_iv`](../../docs/core_catalog/bindings/ui.lm2#L1053)

  **Call shape [`nk_hsv_iv`](../../docs/core_catalog/bindings/ui.lm2#L1053):**

  ```lm2
  ui\nuklear\nk_hsv_iv(input_hsv)
  ```

  **Implementation in header:** [nuklear.h:8181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8181) · [LMX adapter: ui.lm2:1048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1048)

  Source: [nuklear.h:3981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3981) · [LMX adapter: ui.lm2:1048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1048) · [nuklear.h:3981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3981) · [LMX adapter: ui.lm2:1048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1048)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2b2276d440ccf77c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3981 (nuklear: nk_hsv_iv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3981) · [LMX adapter: ui.lm2:1048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1048)

- [`ui\nk_hsva`](../../docs/core_catalog/bindings/ui.lm2#L1492)

  **Call shape [`nk_hsva`](../../docs/core_catalog/bindings/ui.lm2#L1492):**

  ```lm2
  ui\nuklear\nk_hsva(input_h input_s input_v input_a)
  ```

  **Implementation in header:** [nuklear.h:8201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8201) · [LMX adapter: ui.lm2:1484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1484)

  Source: [nuklear.h:3986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3986) · [LMX adapter: ui.lm2:1484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1484) · [nuklear.h:3986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3986) · [LMX adapter: ui.lm2:1484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1484)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_aa6e6d83a5557c22).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3986 (nuklear: nk_hsva)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3986) · [LMX adapter: ui.lm2:1484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1484)

- [`ui\nk_hsva_bv`](../../docs/core_catalog/bindings/ui.lm2#L7999)

  **Call shape [`nk_hsva_bv`](../../docs/core_catalog/bindings/ui.lm2#L7999):**

  ```lm2
  ui\nuklear\nk_hsva_bv(input_hsva)
  ```

  **Implementation in header:** [nuklear.h:8215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8215) · [LMX adapter: ui.lm2:7994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7994)

  Source: [nuklear.h:3988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3988) · [LMX adapter: ui.lm2:7994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7994) · [nuklear.h:3988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3988) · [LMX adapter: ui.lm2:7994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7994)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_31f38fcb2ee37a18).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3988 (nuklear: nk_hsva_bv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3988) · [LMX adapter: ui.lm2:7994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7994)

- [`ui\nk_hsva_colorf`](../../docs/core_catalog/bindings/ui.lm2#L1396)

  **Call shape [`nk_hsva_colorf`](../../docs/core_catalog/bindings/ui.lm2#L1396):**

  ```lm2
  ui\nuklear\nk_hsva_colorf(input_h input_s input_v input_a)
  ```

  **Implementation in header:** [nuklear.h:8220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8220) · [LMX adapter: ui.lm2:1388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1388)

  Source: [nuklear.h:3975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3975) · [LMX adapter: ui.lm2:1388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1388) · [nuklear.h:3975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3975) · [LMX adapter: ui.lm2:1388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1388)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d864a24d1cf154dc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3975 (nuklear: nk_hsva_colorf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3975) · [LMX adapter: ui.lm2:1388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1388)

- [`ui\nk_hsva_colorfv`](../../docs/core_catalog/bindings/ui.lm2#L989)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_hsva_colorfv`](../../docs/core_catalog/bindings/ui.lm2#L989):**

  ```lm2
  ui\nuklear\nk_hsva_colorfv(input_c)
  ```

  **Implementation in header:** [nuklear.h:8247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8247) · [LMX adapter: ui.lm2:984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-984)

  Source: [nuklear.h:3976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3976) · [LMX adapter: ui.lm2:984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-984) · [overview.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-472)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3c9a377283576eae).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3976 (nuklear: nk_hsva_colorfv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3976) · [LMX adapter: ui.lm2:984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-984)

- [`ui\nk_hsva_f`](../../docs/core_catalog/bindings/ui.lm2#L1384)

  **Call shape [`nk_hsva_f`](../../docs/core_catalog/bindings/ui.lm2#L1384):**

  ```lm2
  ui\nuklear\nk_hsva_f(input_h input_s input_v input_a)
  ```

  **Implementation in header:** [nuklear.h:8252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8252) · [LMX adapter: ui.lm2:1376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1376)

  Source: [nuklear.h:3989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3989) · [LMX adapter: ui.lm2:1376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1376) · [nuklear.h:3989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3989) · [LMX adapter: ui.lm2:1376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1376)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_71aa825ef40148bd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3989 (nuklear: nk_hsva_f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3989) · [LMX adapter: ui.lm2:1376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1376)

- [`ui\nk_hsva_fv`](../../docs/core_catalog/bindings/ui.lm2#L1007)

  **Call shape [`nk_hsva_fv`](../../docs/core_catalog/bindings/ui.lm2#L1007):**

  ```lm2
  ui\nuklear\nk_hsva_fv(input_hsva)
  ```

  **Implementation in header:** [nuklear.h:8258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8258) · [LMX adapter: ui.lm2:1002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1002)

  Source: [nuklear.h:3990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3990) · [LMX adapter: ui.lm2:1002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1002) · [nuklear.h:3990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3990) · [LMX adapter: ui.lm2:1002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1002)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_62e15260e9cee9f3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3990 (nuklear: nk_hsva_fv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3990) · [LMX adapter: ui.lm2:1002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1002)

- [`ui\nk_hsva_iv`](../../docs/core_catalog/bindings/ui.lm2#L1062)

  **Call shape [`nk_hsva_iv`](../../docs/core_catalog/bindings/ui.lm2#L1062):**

  ```lm2
  ui\nuklear\nk_hsva_iv(input_hsva)
  ```

  **Implementation in header:** [nuklear.h:8210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8210) · [LMX adapter: ui.lm2:1057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1057)

  Source: [nuklear.h:3987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3987) · [LMX adapter: ui.lm2:1057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1057) · [nuklear.h:3987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3987) · [LMX adapter: ui.lm2:1057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1057)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e2f1b99486e11ee3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3987 (nuklear: nk_hsva_iv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3987) · [LMX adapter: ui.lm2:1057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1057)

- [`ui\nk_rgb`](../../docs/core_catalog/bindings/ui.lm2#L1503)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_rgb`](../../docs/core_catalog/bindings/ui.lm2#L1503):**

  ```lm2
  ui\nuklear\nk_rgb(input_r input_g input_b)
  ```

  **Implementation in header:** [nuklear.h:8106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8106) · [LMX adapter: ui.lm2:1496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1496)

  Source: [nuklear.h:3957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3957) · [LMX adapter: ui.lm2:1496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1496) · [canvas.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-53)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0ce6935ae3b0c3a4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3957 (nuklear: nk_rgb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3957) · [LMX adapter: ui.lm2:1496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1496)

- [`ui\nk_rgb_bv`](../../docs/core_catalog/bindings/ui.lm2#L8008)

  **Call shape [`nk_rgb_bv`](../../docs/core_catalog/bindings/ui.lm2#L8008):**

  ```lm2
  ui\nuklear\nk_rgb_bv(input_rgb)
  ```

  **Implementation in header:** [nuklear.h:8121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8121) · [LMX adapter: ui.lm2:8003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8003)

  Source: [nuklear.h:3959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3959) · [LMX adapter: ui.lm2:8003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8003) · [nuklear.h:3959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3959) · [LMX adapter: ui.lm2:8003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8003)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7b648df8f9ecabe1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3959 (nuklear: nk_rgb_bv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3959) · [LMX adapter: ui.lm2:8003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8003)

- [`ui\nk_rgb_cf`](../../docs/core_catalog/bindings/ui.lm2#L8860)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_rgb_cf`](../../docs/core_catalog/bindings/ui.lm2#L8860):**

  ```lm2
  ui\nuklear\nk_rgb_cf(input_c)
  ```

  **Implementation in header:** [nuklear.h:8171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8171) · [LMX adapter: ui.lm2:8855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8855)

  Source: [nuklear.h:3962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3962) · [LMX adapter: ui.lm2:8855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8855) · [overview.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-447)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3f897587b2b61620).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3962 (nuklear: nk_rgb_cf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3962) · [LMX adapter: ui.lm2:8855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8855)

- [`ui\nk_rgb_f`](../../docs/core_catalog/bindings/ui.lm2#L1416)

  **Call shape [`nk_rgb_f`](../../docs/core_catalog/bindings/ui.lm2#L1416):**

  ```lm2
  ui\nuklear\nk_rgb_f(input_r input_g input_b)
  ```

  **Implementation in header:** [nuklear.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8156) · [LMX adapter: ui.lm2:1409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1409)

  Source: [nuklear.h:3960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3960) · [LMX adapter: ui.lm2:1409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1409) · [nuklear.h:3960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3960) · [LMX adapter: ui.lm2:1409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1409)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1ff2c3d88dfdb447).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3960 (nuklear: nk_rgb_f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3960) · [LMX adapter: ui.lm2:1409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1409)

- [`ui\nk_rgb_factor`](../../docs/core_catalog/bindings/ui.lm2#L7720)

  **Call shape [`nk_rgb_factor`](../../docs/core_catalog/bindings/ui.lm2#L7720):**

  ```lm2
  ui\nuklear\nk_rgb_factor(input_col input_factor)
  ```

  **Implementation in header:** [nuklear.h:8024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8024) · [LMX adapter: ui.lm2:7713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7713)

  Source: [nuklear.h:3964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3964) · [LMX adapter: ui.lm2:7713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7713) · [nuklear.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-457) · [LMX adapter: ui.lm2:7713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7713)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b412b890669f4bd9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3964 (nuklear: nk_rgb_factor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3964) · [LMX adapter: ui.lm2:7713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7713)

- [`ui\nk_rgb_fv`](../../docs/core_catalog/bindings/ui.lm2#L1016)

  **Call shape [`nk_rgb_fv`](../../docs/core_catalog/bindings/ui.lm2#L1016):**

  ```lm2
  ui\nuklear\nk_rgb_fv(input_rgb)
  ```

  **Implementation in header:** [nuklear.h:8166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8166) · [LMX adapter: ui.lm2:1011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1011)

  Source: [nuklear.h:3961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3961) · [LMX adapter: ui.lm2:1011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1011) · [nuklear.h:3961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3961) · [LMX adapter: ui.lm2:1011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1011)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b8ef74fae8e936ee).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3961 (nuklear: nk_rgb_fv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3961) · [LMX adapter: ui.lm2:1011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1011)

- [`ui\nk_rgb_hex`](../../docs/core_catalog/bindings/ui.lm2#L945)

  **Call shape [`nk_rgb_hex`](../../docs/core_catalog/bindings/ui.lm2#L945):**

  ```lm2
  ui\nuklear\nk_rgb_hex(input_rgb)
  ```

  **Implementation in header:** [nuklear.h:8044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8044) · [LMX adapter: ui.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-940)

  Source: [nuklear.h:3963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3963) · [LMX adapter: ui.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-940) · [nuklear.h:3963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3963) · [LMX adapter: ui.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-940)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7aa82e8f7616063c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3963 (nuklear: nk_rgb_hex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3963) · [LMX adapter: ui.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-940)

- [`ui\nk_rgb_iv`](../../docs/core_catalog/bindings/ui.lm2#L1071)

  **Call shape [`nk_rgb_iv`](../../docs/core_catalog/bindings/ui.lm2#L1071):**

  ```lm2
  ui\nuklear\nk_rgb_iv(input_rgb)
  ```

  **Implementation in header:** [nuklear.h:8116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8116) · [LMX adapter: ui.lm2:1066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1066)

  Source: [nuklear.h:3958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3958) · [LMX adapter: ui.lm2:1066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1066) · [nuklear.h:3958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3958) · [LMX adapter: ui.lm2:1066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1066)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_19279726c1e6d0bc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3958 (nuklear: nk_rgb_iv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3958) · [LMX adapter: ui.lm2:1066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1066)

- [`ui\nk_rgba`](../../docs/core_catalog/bindings/ui.lm2#L1515)

  **Call shape [`nk_rgba`](../../docs/core_catalog/bindings/ui.lm2#L1515):**

  ```lm2
  ui\nuklear\nk_rgba(input_r input_g input_b input_a)
  ```

  **Implementation in header:** [nuklear.h:8034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8034) · [LMX adapter: ui.lm2:1507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1507)

  Source: [nuklear.h:3966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3966) · [LMX adapter: ui.lm2:1507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1507) · [nuklear.h:3966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3966) · [LMX adapter: ui.lm2:1507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1507)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_baa963325988524c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3966 (nuklear: nk_rgba)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3966) · [LMX adapter: ui.lm2:1507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1507)

- [`ui\nk_rgba_bv`](../../docs/core_catalog/bindings/ui.lm2#L8017)

  **Call shape [`nk_rgba_bv`](../../docs/core_catalog/bindings/ui.lm2#L8017):**

  ```lm2
  ui\nuklear\nk_rgba_bv(input_rgba)
  ```

  **Implementation in header:** [nuklear.h:8101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8101) · [LMX adapter: ui.lm2:8012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8012)

  Source: [nuklear.h:3969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3969) · [LMX adapter: ui.lm2:8012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8012) · [nuklear.h:3969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3969) · [LMX adapter: ui.lm2:8012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8012)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b21960eb4c58737f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3969 (nuklear: nk_rgba_bv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3969) · [LMX adapter: ui.lm2:8012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8012)

- [`ui\nk_rgba_cf`](../../docs/core_catalog/bindings/ui.lm2#L8865)

  **Call shape [`nk_rgba_cf`](../../docs/core_catalog/bindings/ui.lm2#L8865):**

  ```lm2
  ui\nuklear\nk_rgba_cf(input_c)
  ```

  **Implementation in header:** [nuklear.h:8151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8151) · [LMX adapter: ui.lm2:8855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8855)

  Source: [nuklear.h:3972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3972) · [LMX adapter: ui.lm2:8855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8855) · [nuklear.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-458) · [LMX adapter: ui.lm2:8855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8855)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_68809e04bcad8e22).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3972 (nuklear: nk_rgba_cf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3972) · [LMX adapter: ui.lm2:8855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8855)

- [`ui\nk_rgba_f`](../../docs/core_catalog/bindings/ui.lm2#L1428)

  **Call shape [`nk_rgba_f`](../../docs/core_catalog/bindings/ui.lm2#L1428):**

  ```lm2
  ui\nuklear\nk_rgba_f(input_r input_g input_b input_a)
  ```

  **Implementation in header:** [nuklear.h:8136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8136) · [LMX adapter: ui.lm2:1420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1420)

  Source: [nuklear.h:3970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3970) · [LMX adapter: ui.lm2:1420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1420) · [nuklear.h:3970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3970) · [LMX adapter: ui.lm2:1420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1420)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a092f11a4fe221ab).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3970 (nuklear: nk_rgba_f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3970) · [LMX adapter: ui.lm2:1420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1420)

- [`ui\nk_rgba_fv`](../../docs/core_catalog/bindings/ui.lm2#L1025)

  **Call shape [`nk_rgba_fv`](../../docs/core_catalog/bindings/ui.lm2#L1025):**

  ```lm2
  ui\nuklear\nk_rgba_fv(input_rgba)
  ```

  **Implementation in header:** [nuklear.h:8146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8146) · [LMX adapter: ui.lm2:1020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1020)

  Source: [nuklear.h:3971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3971) · [LMX adapter: ui.lm2:1020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1020) · [nuklear.h:3971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3971) · [LMX adapter: ui.lm2:1020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1020)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b627dfbb9e9e9a34).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3971 (nuklear: nk_rgba_fv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3971) · [LMX adapter: ui.lm2:1020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1020)

- [`ui\nk_rgba_hex`](../../docs/core_catalog/bindings/ui.lm2#L950)

  **Call shape [`nk_rgba_hex`](../../docs/core_catalog/bindings/ui.lm2#L950):**

  ```lm2
  ui\nuklear\nk_rgba_hex(input_rgb)
  ```

  **Implementation in header:** [nuklear.h:8056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8056) · [LMX adapter: ui.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-940)

  Source: [nuklear.h:3973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3973) · [LMX adapter: ui.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-940) · [nuklear.h:3973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3973) · [LMX adapter: ui.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-940)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_09ec9cf526995a02).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3973 (nuklear: nk_rgba_hex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3973) · [LMX adapter: ui.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-940)

- [`ui\nk_rgba_iv`](../../docs/core_catalog/bindings/ui.lm2#L1080)

  **Call shape [`nk_rgba_iv`](../../docs/core_catalog/bindings/ui.lm2#L1080):**

  ```lm2
  ui\nuklear\nk_rgba_iv(input_rgba)
  ```

  **Implementation in header:** [nuklear.h:8096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8096) · [LMX adapter: ui.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1075)

  Source: [nuklear.h:3968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3968) · [LMX adapter: ui.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1075) · [nuklear.h:3968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3968) · [LMX adapter: ui.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1075)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f9a81066a2f28bc2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3968 (nuklear: nk_rgba_iv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3968) · [LMX adapter: ui.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1075)

- [`ui\nk_rgba_u32`](../../docs/core_catalog/bindings/ui.lm2#L7908)

  **Call shape [`nk_rgba_u32`](../../docs/core_catalog/bindings/ui.lm2#L7908):**

  ```lm2
  ui\nuklear\nk_rgba_u32(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:8126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8126) · [LMX adapter: ui.lm2:7903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7903)

  Source: [nuklear.h:3967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3967) · [LMX adapter: ui.lm2:7903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7903) · [nuklear.h:3967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3967) · [LMX adapter: ui.lm2:7903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7903)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8072c0b362e01c7d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3967 (nuklear: nk_rgba_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3967) · [LMX adapter: ui.lm2:7903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7903)

- [`ui\nk_style_get_color_by_name`](../../docs/core_catalog/bindings/ui.lm2#L1300)

  **Call shape [`nk_style_get_color_by_name`](../../docs/core_catalog/bindings/ui.lm2#L1300):**

  ```lm2
  ui\nuklear\nk_style_get_color_by_name(input_arg1)
  ```

  <a id="worked-capi_710a340570033087"></a>
  **LMX example · `nk_style_get_color_by_name`**

  Save the address returned by `nk_style_get_color_by_name` and check it before accessing the data.

  ```lm2
  const: @char: address := ui\nuklear\nk_style_get_color_by_name(inputEnumNkStyleColors1)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [nuklear.h:18761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18761) · [LMX adapter: ui.lm2:1295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1295)

  Source: [nuklear.h:3933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3933) · [LMX adapter: ui.lm2:1295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1295) · [nuklear.h:3933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3933) · [LMX adapter: ui.lm2:1295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1295)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_710a340570033087).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3933 (nuklear: nk_style_get_color_by_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3933) · [LMX adapter: ui.lm2:1295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1295)

- [`ui\nk_style_item_color`](../../docs/core_catalog/bindings/ui.lm2#L8838)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_style_item_color`](../../docs/core_catalog/bindings/ui.lm2#L8838):**

  ```lm2
  ui\nuklear\nk_style_item_color(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:18766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18766) · [LMX adapter: ui.lm2:8833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8833)

  Source: [nuklear.h:5651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5651) · [LMX adapter: ui.lm2:8833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8833) · [canvas.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-21)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fb66355b563faf31).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:5651 (nuklear: nk_style_item_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-5651) · [LMX adapter: ui.lm2:8833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8833)

- [`ui\nk_style_pop_color`](../../docs/core_catalog/bindings/ui.lm2#L8364)

  **Call shape [`nk_style_pop_color`](../../docs/core_catalog/bindings/ui.lm2#L8364):**

  ```lm2
  ui\nuklear\nk_style_pop_color(input_arg1)
  ```

  Source: [nuklear.h:3951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3951) · [LMX adapter: ui.lm2:8352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8352) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:8352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8352)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2246b4a8ad055fd3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3951 (nuklear: nk_style_pop_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3951) · [LMX adapter: ui.lm2:8352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8352)

- [`ui\nk_style_push_color`](../../docs/core_catalog/bindings/ui.lm2#L6325)

  **Call shape [`nk_style_push_color`](../../docs/core_catalog/bindings/ui.lm2#L6325):**

  ```lm2
  ui\nuklear\nk_style_push_color(input_arg1 input_arg2 input_arg3)
  ```

  Source: [nuklear.h:3944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3944) · [LMX adapter: ui.lm2:6315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6315) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6315)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_47cafc29b29dc96f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3944 (nuklear: nk_style_push_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3944) · [LMX adapter: ui.lm2:6315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6315)

### Style state

Style settings apply to subsequent widgets; temporary changes form push/pop pairs.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`ctx`) | The context whose style or cursor is set. |
| `arg2` (`table`) | The input NK_COLOR_COUNT-color table for style_from_table. |
| `arg2` (`cursors`), `arg2` (`cursor`), `arg3` (`c`), `arg2` (`c`) | Load_all_cursors reads NK_CURSOR_COUNT nk_cursor structures. Load_cursor takes a cursor ID and description c; set_cursor takes an ID in its c. |
| `arg1`, `arg2`, `arg3` | For style_push_*, arg1 is the context, arg2 the target-field address, and arg3 the new value of the matching type. The paired pop takes arg1 and restores the field. |

- [`ui\nk_style_default`](../../docs/core_catalog/bindings/ui.lm2#L8567)

  **Call shape [`nk_style_default`](../../docs/core_catalog/bindings/ui.lm2#L8567):**

  ```lm2
  ui\nuklear\nk_style_default(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:18713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18713) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410)

  Source: [nuklear.h:3929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3929) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fc3be71f0040cef6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3929 (nuklear: nk_style_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3929) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410)

- [`ui\nk_style_from_table`](../../docs/core_catalog/bindings/ui.lm2#L5939)

  **Call shape [`nk_style_from_table`](../../docs/core_catalog/bindings/ui.lm2#L5939):**

  ```lm2
  ui\nuklear\nk_style_from_table(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:18798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18798) · [LMX adapter: ui.lm2:5931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5931)

  Source: [nuklear.h:3930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3930) · [LMX adapter: ui.lm2:5931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5931) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5931)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_bf146f8e47e3f525).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3930 (nuklear: nk_style_from_table)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3930) · [LMX adapter: ui.lm2:5931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5931)

- [`ui\nk_style_load_all_cursors`](../../docs/core_catalog/bindings/ui.lm2#L5967)

  **Call shape [`nk_style_load_all_cursors`](../../docs/core_catalog/bindings/ui.lm2#L5967):**

  ```lm2
  ui\nuklear\nk_style_load_all_cursors(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:19581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19581) · [LMX adapter: ui.lm2:5960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5960)

  Source: [nuklear.h:3932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3932) · [LMX adapter: ui.lm2:5960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5960) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5960)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_80f91765b4382b13).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3932 (nuklear: nk_style_load_all_cursors)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3932) · [LMX adapter: ui.lm2:5960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5960)

- [`ui\nk_style_load_cursor`](../../docs/core_catalog/bindings/ui.lm2#L4962)

  **Call shape [`nk_style_load_cursor`](../../docs/core_catalog/bindings/ui.lm2#L4962):**

  ```lm2
  ui\nuklear\nk_style_load_cursor(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:19571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19571) · [LMX adapter: ui.lm2:4953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4953)

  Source: [nuklear.h:3931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3931) · [LMX adapter: ui.lm2:4953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4953) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4953)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5cdf09a75f220080).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3931 (nuklear: nk_style_load_cursor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3931) · [LMX adapter: ui.lm2:4953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4953)

- [`ui\nk_style_pop_flags`](../../docs/core_catalog/bindings/ui.lm2#L8370)

  **Call shape [`nk_style_pop_flags`](../../docs/core_catalog/bindings/ui.lm2#L8370):**

  ```lm2
  ui\nuklear\nk_style_pop_flags(input_arg1)
  ```

  Source: [nuklear.h:3950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3950) · [LMX adapter: ui.lm2:8352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8352) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:8352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8352)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_802058d68ae163e2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3950 (nuklear: nk_style_pop_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3950) · [LMX adapter: ui.lm2:8352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8352)

- [`ui\nk_style_pop_float`](../../docs/core_catalog/bindings/ui.lm2#L8376)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_style_pop_float`](../../docs/core_catalog/bindings/ui.lm2#L8376):**

  ```lm2
  ui\nuklear\nk_style_pop_float(input_arg1)
  ```

  Source: [nuklear.h:3947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3947) · [LMX adapter: ui.lm2:8352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8352) · [overview.c:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-1159)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c59d91329b46b7d8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3947 (nuklear: nk_style_pop_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3947) · [LMX adapter: ui.lm2:8352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8352)

- [`ui\nk_style_pop_style_item`](../../docs/core_catalog/bindings/ui.lm2#L8388)

  **Call shape [`nk_style_pop_style_item`](../../docs/core_catalog/bindings/ui.lm2#L8388):**

  ```lm2
  ui\nuklear\nk_style_pop_style_item(input_arg1)
  ```

  Source: [nuklear.h:3949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3949) · [LMX adapter: ui.lm2:8352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8352) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:8352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8352)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9dfd2c12ee0dd9c5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3949 (nuklear: nk_style_pop_style_item)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3949) · [LMX adapter: ui.lm2:8352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8352)

- [`ui\nk_style_pop_vec2`](../../docs/core_catalog/bindings/ui.lm2#L8394)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_style_pop_vec2`](../../docs/core_catalog/bindings/ui.lm2#L8394):**

  ```lm2
  ui\nuklear\nk_style_pop_vec2(input_arg1)
  ```

  <a id="worked-capi_6dac48410905e479"></a>
  **LMX example · `nk_style_pop_vec2`**

  Record the answer from `nk_style_pop_vec2` and count true results.

  ```lm2
  int: matches := 0
  ui\nuklear\nk_bool: flag := ui\nuklear\nk_style_pop_vec2(inputStructNkContext1)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  Source: [nuklear.h:3948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3948) · [LMX adapter: ui.lm2:8352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8352) · [overview.c:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-1165)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6dac48410905e479).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3948 (nuklear: nk_style_pop_vec2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3948) · [LMX adapter: ui.lm2:8352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8352)

- [`ui\nk_style_push_flags`](../../docs/core_catalog/bindings/ui.lm2#L6221)

  **Call shape [`nk_style_push_flags`](../../docs/core_catalog/bindings/ui.lm2#L6221):**

  ```lm2
  ui\nuklear\nk_style_push_flags(input_arg1 input_arg2 input_arg3)
  ```

  Source: [nuklear.h:3943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3943) · [LMX adapter: ui.lm2:6211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6211) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6211)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_dfc7f4e69d18c5b9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3943 (nuklear: nk_style_push_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3943) · [LMX adapter: ui.lm2:6211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6211)

- [`ui\nk_style_push_float`](../../docs/core_catalog/bindings/ui.lm2#L6206)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_style_push_float`](../../docs/core_catalog/bindings/ui.lm2#L6206):**

  ```lm2
  ui\nuklear\nk_style_push_float(input_arg1 input_arg2 input_arg3)
  ```

  Source: [nuklear.h:3940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3940) · [LMX adapter: ui.lm2:6196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6196) · [overview.c:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-1143)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fd37e9cdfde7c8e7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3940 (nuklear: nk_style_push_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3940) · [LMX adapter: ui.lm2:6196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6196)

- [`ui\nk_style_push_style_item`](../../docs/core_catalog/bindings/ui.lm2#L6396)

  **Call shape [`nk_style_push_style_item`](../../docs/core_catalog/bindings/ui.lm2#L6396):**

  ```lm2
  ui\nuklear\nk_style_push_style_item(input_arg1 input_arg2 input_arg3)
  ```

  Source: [nuklear.h:3942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3942) · [LMX adapter: ui.lm2:6386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6386) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6386)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_54b023914d1897f9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3942 (nuklear: nk_style_push_style_item)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3942) · [LMX adapter: ui.lm2:6386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6386)

- [`ui\nk_style_push_vec2`](../../docs/core_catalog/bindings/ui.lm2#L6411)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_style_push_vec2`](../../docs/core_catalog/bindings/ui.lm2#L6411):**

  ```lm2
  ui\nuklear\nk_style_push_vec2(input_arg1 input_arg2 input_arg3)
  ```

  Source: [nuklear.h:3941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3941) · [LMX adapter: ui.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6401) · [overview.c:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-1142)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_837e79c0956088ad).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3941 (nuklear: nk_style_push_vec2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3941) · [LMX adapter: ui.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6401)

- [`ui\nk_style_set_cursor`](../../docs/core_catalog/bindings/ui.lm2#L4948)

  **Call shape [`nk_style_set_cursor`](../../docs/core_catalog/bindings/ui.lm2#L4948):**

  ```lm2
  ui\nuklear\nk_style_set_cursor(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:19548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19548) · [LMX adapter: ui.lm2:4940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4940)

  Source: [nuklear.h:3935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3935) · [LMX adapter: ui.lm2:4940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4940) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4940)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_55957c74b9575ee2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3935 (nuklear: nk_style_set_cursor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3935) · [LMX adapter: ui.lm2:4940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4940)

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
