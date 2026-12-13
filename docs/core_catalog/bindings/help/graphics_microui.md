# graphics:microui — method reference

Pinned source version: `0850aba86095`. License: MIT.

<a id="example"></a>
## LMX example · `mu_check_clip`

The clip region starts at (0, 0) and measures 10 × 10. A 2 × 2 rectangle starts at (20, 20). Should it be drawn?

```lm2
SkipRectangle:
    @ui\microui\mu_Context: context
    ui\microui\mu_Rect: rectangle
    return: int
    run:
        int: clipping := ui\microui\mu_check_clip(context rectangle)
        return: clipping = 2
```

Code 2 means the rectangle is fully clipped, so drawing can be skipped.

[`mu_check_clip`](#method-capi_05763b940ffc14fe)

## Practical examples

- [Collect text and key state for an interface](#scenario-more_systems_microui_input)

## Function examples

[`mu_get_clip_rect`](#worked-capi_461d2d4ceb40b242) · [`mu_number_ex`](#worked-capi_583ebf2abbe13ba1) · [`mu_text`](#worked-capi_e5782e156d4eac67)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_cd5612ad9db98577"></a>
## `mu_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |

```c
void mu_begin ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape [`mu_begin`](../ui.lm2#L757):**

```lm2
ui\microui\mu_begin(input_ctx)
```

**C implementation:** [microui.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-138)

Source: [microui.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-221) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:221 (microui: mu_begin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-221) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)


<a id="method-capi_ec41f61be4d8bbee"></a>
## `mu_begin_panel_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `name` | `const: @char` | Name identifying the container, panel or popup. † |
| `opt` | `int` | Bitwise combination of MU_OPT control or layout options. † |

```c
void mu_begin_panel_ex ( mu_Context * ctx , const char * name , int opt )
```

**Native result:** `void`.

**Call shape [`mu_begin_panel_ex`](../ui.lm2#L137):**

```lm2
ui\microui\mu_begin_panel_ex(input_ctx input_name input_opt)
```

**C implementation:** [microui.c:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1191)

Source: [microui.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-293) · [LMX adapter: ui.lm2:129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-129) · [microui.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-293) · [LMX adapter: ui.lm2:129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-129)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:293 (microui: mu_begin_panel_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-293) · [LMX adapter: ui.lm2:129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-129)


<a id="method-capi_7f2c7a678beb9097"></a>
## `mu_begin_popup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `name` | `const: @char` | Name identifying the container, panel or popup. † |

**LMX result type:** `int`.

```c
int mu_begin_popup ( mu_Context * ctx , const char * name )
```

**Native result:** `int`.

**Call shape [`mu_begin_popup`](../ui.lm2#L61):**

```lm2
ui\microui\mu_begin_popup(input_ctx input_name)
```

**C implementation:** [microui.c:1179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1179)

Source: [microui.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-291) · [LMX adapter: ui.lm2:54](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-54) · [microui.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-291) · [LMX adapter: ui.lm2:54](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-54)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:291 (microui: mu_begin_popup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-291) · [LMX adapter: ui.lm2:54](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-54)


<a id="method-capi_0a37f6f91a932946"></a>
## `mu_begin_treenode_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `label` | `const: @char` | Text label displayed for the UI element. † |
| `opt` | `int` | Bitwise combination of MU_OPT control or layout options. † |

**LMX result type:** `int`.

```c
int mu_begin_treenode_ex ( mu_Context * ctx , const char * label , int opt )
```

**Native result:** `int`.

**Call shape [`mu_begin_treenode_ex`](../ui.lm2#L118):**

```lm2
ui\microui\mu_begin_treenode_ex(input_ctx input_label input_opt)
```

**C implementation:** [microui.c:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-972)

Source: [microui.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-286) · [LMX adapter: ui.lm2:109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-109) · [microui.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-286) · [LMX adapter: ui.lm2:109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-109)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:286 (microui: mu_begin_treenode_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-286) · [LMX adapter: ui.lm2:109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-109)


<a id="method-capi_b96ef646545a947b"></a>
## `mu_begin_window_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `title` | `const: @char` | Text displayed as the title of the UI element or window. † |
| `rect` | `mu_Rect` | Rectangle defining the affected widget, drawing area or clip region. † |
| `opt` | `int` | Bitwise combination of MU_OPT control or layout options. † |

**LMX result type:** `int`.

```c
int mu_begin_window_ex ( mu_Context * ctx , const char * title , mu_Rect rect , int opt )
```

**Native result:** `int`.

**Call shape [`mu_begin_window_ex`](../ui.lm2#L169):**

```lm2
ui\microui\mu_begin_window_ex(input_ctx input_title input_rect input_opt)
```

**C implementation:** [microui.c:1083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1083)

Source: [microui.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-288) · [LMX adapter: ui.lm2:158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-158) · [microui.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-288) · [LMX adapter: ui.lm2:158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-158)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:288 (microui: mu_begin_window_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-288) · [LMX adapter: ui.lm2:158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-158)


<a id="method-capi_b37e0f4a1dcce090"></a>
## `mu_bring_to_front`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `cnt` | `@mu_Container` | Container to move to the front of the window order. † |

```c
void mu_bring_to_front ( mu_Context * ctx , mu_Container * cnt )
```

**Native result:** `void`.

**Call shape [`mu_bring_to_front`](../ui.lm2#L534):**

```lm2
ui\microui\mu_bring_to_front(input_ctx input_cnt)
```

**C implementation:** [microui.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-337)

Source: [microui.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-233) · [LMX adapter: ui.lm2:528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-528) · [microui.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-233) · [LMX adapter: ui.lm2:528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-528)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:233 (microui: mu_bring_to_front)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-233) · [LMX adapter: ui.lm2:528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-528)


<a id="method-capi_bb254a3d1f6ce65d"></a>
## `mu_button_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `label` | `const: @char` | Text label displayed for the UI element. † |
| `icon` | `int` | Optional built-in icon identifier for the button. † |
| `opt` | `int` | Bitwise combination of MU_OPT control or layout options. † |

**LMX result type:** `int`.

```c
int mu_button_ex ( mu_Context * ctx , const char * label , int icon , int opt )
```

**Native result:** `int`.

**Call shape [`mu_button_ex`](../ui.lm2#L153):**

```lm2
ui\microui\mu_button_ex(input_ctx input_label input_icon input_opt)
```

**C implementation:** [microui.c:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-732)

Source: [microui.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-279) · [LMX adapter: ui.lm2:142](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-142) · [microui.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-279) · [LMX adapter: ui.lm2:142](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-142)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:279 (microui: mu_button_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-279) · [LMX adapter: ui.lm2:142](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-142)


<a id="method-capi_05763b940ffc14fe"></a>
## `mu_check_clip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `r` | `mu_Rect` | Rectangle tested against the current clip region. † |

**LMX result type:** `int`.

```c
int mu_check_clip ( mu_Context * ctx , mu_Rect r )
```

**Native result:** `int`.

**Call shape [`mu_check_clip`](../ui.lm2#L427):**

```lm2
ui\microui\mu_check_clip(input_ctx input_r)
```

**C implementation:** [microui.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-266)

Source: [microui.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-230) · [LMX adapter: ui.lm2:420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-420) · [microui.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-230) · [LMX adapter: ui.lm2:420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-420)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:230 (microui: mu_check_clip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-230) · [LMX adapter: ui.lm2:420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-420)


<a id="method-capi_45100e8e7c3ae024"></a>
## `mu_checkbox`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `label` | `const: @char` | Text label displayed for the UI element. † |
| `state` | `@int` | Checkbox state read and updated by the widget. † |

**LMX result type:** `int`.

```c
int mu_checkbox ( mu_Context * ctx , const char * label , int * state )
```

**Native result:** `int`.

**Call shape [`mu_checkbox`](../ui.lm2#L200):**

```lm2
ui\microui\mu_checkbox(input_ctx input_label input_state)
```

**C implementation:** [microui.c:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-750)

Source: [microui.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-280) · [LMX adapter: ui.lm2:191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-191) · [microui.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-280) · [LMX adapter: ui.lm2:191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-191)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:280 (microui: mu_checkbox)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-280) · [LMX adapter: ui.lm2:191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-191)


<a id="method-capi_b443fcf4cc0970b5"></a>
## `mu_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `int` | Red color component. † |
| `g` | `int` | Green color component. † |
| `b` | `int` | Blue color component. † |
| `a` | `int` | Alpha color component. † |

**LMX result type:** `mu_Color`.

```c
mu_Color mu_color ( int r , int g , int b , int a )
```

**Native result:** `mu_Color`.

**Call shape [`mu_color`](../ui.lm2#L23):**

```lm2
ui\microui\mu_color(input_r input_g input_b input_a)
```

**C implementation:** [microui.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-90)

Source: [microui.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-218) · [LMX adapter: ui.lm2:12](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12) · [microui.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-218) · [LMX adapter: ui.lm2:12](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:218 (microui: mu_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-218) · [LMX adapter: ui.lm2:12](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-12)


<a id="method-capi_ccba02d05aeb0903"></a>
## `mu_draw_box`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `rect` | `mu_Rect` | Rectangle defining the affected widget, drawing area or clip region. † |
| `color` | `mu_Color` | RGBA drawing color. † |

```c
void mu_draw_box ( mu_Context * ctx , mu_Rect rect , mu_Color color )
```

**Native result:** `void`.

**Call shape [`mu_draw_box`](../ui.lm2#L480):**

```lm2
ui\microui\mu_draw_box(input_ctx input_rect input_color)
```

**C implementation:** [microui.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-477)

Source: [microui.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-251) · [LMX adapter: ui.lm2:472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-472) · [microui.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-251) · [LMX adapter: ui.lm2:472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-472)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:251 (microui: mu_draw_box)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-251) · [LMX adapter: ui.lm2:472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-472)


<a id="method-capi_9c527178352816c4"></a>
## `mu_draw_control_frame`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `id` | `mu_Id` | Widget identifier used for focus and interaction state. † |
| `rect` | `mu_Rect` | Rectangle defining the affected widget, drawing area or clip region. † |
| `colorid` | `int` | Style color index selecting the control color. † |
| `opt` | `int` | Bitwise combination of MU_OPT control or layout options. † |

```c
void mu_draw_control_frame ( mu_Context * ctx , mu_Id id , mu_Rect rect , int colorid , int opt )
```

**Native result:** `void`.

**Call shape [`mu_draw_control_frame`](../ui.lm2#L415):**

```lm2
ui\microui\mu_draw_control_frame(input_ctx input_id input_rect input_colorid input_opt)
```

**C implementation:** [microui.c:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-643)

Source: [microui.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-263) · [LMX adapter: ui.lm2:403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-403) · [microui.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-263) · [LMX adapter: ui.lm2:403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-403)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:263 (microui: mu_draw_control_frame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-263) · [LMX adapter: ui.lm2:403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-403)


<a id="method-capi_c5d789809e7c95ec"></a>
## `mu_draw_control_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `str` | `const: @char` | Character data processed by this text operation. † |
| `rect` | `mu_Rect` | Rectangle defining the affected widget, drawing area or clip region. † |
| `colorid` | `int` | Style color index selecting the control color. † |
| `opt` | `int` | Bitwise combination of MU_OPT control or layout options. † |

```c
void mu_draw_control_text ( mu_Context * ctx , const char * str , mu_Rect rect , int colorid , int opt )
```

**Native result:** `void`.

**Call shape [`mu_draw_control_text`](../ui.lm2#L186):**

```lm2
ui\microui\mu_draw_control_text(input_ctx input_str input_rect input_colorid input_opt)
```

**C implementation:** [microui.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-652)

Source: [microui.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-264) · [LMX adapter: ui.lm2:174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-174) · [microui.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-264) · [LMX adapter: ui.lm2:174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-174)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:264 (microui: mu_draw_control_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-264) · [LMX adapter: ui.lm2:174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-174)


<a id="method-capi_c87d5671af99e7ed"></a>
## `mu_draw_icon`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `id` | `int` | Icon identifier selecting the built-in icon to draw. † |
| `rect` | `mu_Rect` | Rectangle defining the affected widget, drawing area or clip region. † |
| `color` | `mu_Color` | RGBA drawing color. † |

```c
void mu_draw_icon ( mu_Context * ctx , int id , mu_Rect rect , mu_Color color )
```

**Native result:** `void`.

**Call shape [`mu_draw_icon`](../ui.lm2#L353):**

```lm2
ui\microui\mu_draw_icon(input_ctx input_id input_rect input_color)
```

**C implementation:** [microui.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-507)

Source: [microui.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-253) · [LMX adapter: ui.lm2:343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-343) · [microui.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-253) · [LMX adapter: ui.lm2:343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-343)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:253 (microui: mu_draw_icon)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-253) · [LMX adapter: ui.lm2:343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-343)


<a id="method-capi_7f31eaa7dc8c1e50"></a>
## `mu_draw_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `rect` | `mu_Rect` | Rectangle defining the affected widget, drawing area or clip region. † |
| `color` | `mu_Color` | RGBA drawing color. † |

```c
void mu_draw_rect ( mu_Context * ctx , mu_Rect rect , mu_Color color )
```

**Native result:** `void`.

**Call shape [`mu_draw_rect`](../ui.lm2#L487):**

```lm2
ui\microui\mu_draw_rect(input_ctx input_rect input_color)
```

**C implementation:** [microui.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-466)

Source: [microui.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-250) · [LMX adapter: ui.lm2:472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-472) · [microui.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-250) · [LMX adapter: ui.lm2:472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-472)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:250 (microui: mu_draw_rect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-250) · [LMX adapter: ui.lm2:472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-472)


<a id="method-capi_0f5f7940de6338f7"></a>
## `mu_draw_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `font` | `mu_Font` | Font used to draw the text. † |
| `str` | `const: @char` | Character data processed by this text operation. † |
| `len` | `int` | Length of the text to draw, with the API sentinel selecting a NUL-terminated string. † |
| `pos` | `mu_Vec2` | Position at which text drawing begins. † |
| `color` | `mu_Color` | RGBA drawing color. † |

```c
void mu_draw_text ( mu_Context * ctx , mu_Font font , const char * str , int len , mu_Vec2 pos , mu_Color color )
```

**Native result:** `void`.

**Call shape [`mu_draw_text`](../ui.lm2#L372):**

```lm2
ui\microui\mu_draw_text(input_ctx input_font input_str input_len input_pos input_color)
```

**C implementation:** [microui.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-485)

Source: [microui.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-252) · [LMX adapter: ui.lm2:358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-358) · [microui.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-252) · [LMX adapter: ui.lm2:358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-358)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:252 (microui: mu_draw_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-252) · [LMX adapter: ui.lm2:358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-358)


<a id="method-capi_5aec43c5e9520547"></a>
## `mu_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |

```c
void mu_end ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape [`mu_end`](../ui.lm2#L762):**

```lm2
ui\microui\mu_end(input_ctx)
```

**C implementation:** [microui.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-156)

Source: [microui.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-222) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:222 (microui: mu_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-222) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)


<a id="method-capi_534a833699627fa8"></a>
## `mu_end_panel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |

```c
void mu_end_panel ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape [`mu_end_panel`](../ui.lm2#L767):**

```lm2
ui\microui\mu_end_panel(input_ctx)
```

**C implementation:** [microui.c:1205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1205)

Source: [microui.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-294) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:294 (microui: mu_end_panel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-294) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)


<a id="method-capi_78bd37124d0e84ff"></a>
## `mu_end_popup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |

```c
void mu_end_popup ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape [`mu_end_popup`](../ui.lm2#L772):**

```lm2
ui\microui\mu_end_popup(input_ctx)
```

**C implementation:** [microui.c:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1186)

Source: [microui.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-292) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:292 (microui: mu_end_popup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-292) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)


<a id="method-capi_d8c8b7ec74853b0a"></a>
## `mu_end_treenode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |

```c
void mu_end_treenode ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape [`mu_end_treenode`](../ui.lm2#L777):**

```lm2
ui\microui\mu_end_treenode(input_ctx)
```

**C implementation:** [microui.c:982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-982)

Source: [microui.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-287) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:287 (microui: mu_end_treenode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-287) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)


<a id="method-capi_4c3ba45c0ba43af6"></a>
## `mu_end_window`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |

```c
void mu_end_window ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape [`mu_end_window`](../ui.lm2#L782):**

```lm2
ui\microui\mu_end_window(input_ctx)
```

**C implementation:** [microui.c:1162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1162)

Source: [microui.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-289) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:289 (microui: mu_end_window)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-289) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)


<a id="method-capi_461d2d4ceb40b242"></a>
## `mu_get_clip_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |

**LMX result type:** `mu_Rect`.

```c
mu_Rect mu_get_clip_rect ( mu_Context * ctx )
```

**Native result:** `mu_Rect`.

**Call shape [`mu_get_clip_rect`](../ui.lm2#L735):**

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

**C implementation:** [microui.c:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-260)

Source: [microui.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-229) · [LMX adapter: ui.lm2:730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-730)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:229 (microui: mu_get_clip_rect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-229) · [LMX adapter: ui.lm2:730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-730)


<a id="method-capi_d263b1f54cb7ebdf"></a>
## `mu_get_container`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `name` | `const: @char` | Name identifying the container, panel or popup. † |

**LMX result type:** `@mu_Container`.

```c
mu_Container * mu_get_container ( mu_Context * ctx , const char * name )
```

**Native result:** `mu_Container *`.

**Call shape [`mu_get_container`](../ui.lm2#L72):**

```lm2
ui\microui\mu_get_container(input_ctx input_name)
```

**C implementation:** [microui.c:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-331)

Source: [microui.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-232) · [LMX adapter: ui.lm2:65](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-65) · [microui.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-232) · [LMX adapter: ui.lm2:65](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-65)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:232 (microui: mu_get_container)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-232) · [LMX adapter: ui.lm2:65](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-65)


<a id="method-capi_f3759cab1bd9548c"></a>
## `mu_get_current_container`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |

**LMX result type:** `@mu_Container`.

```c
mu_Container * mu_get_current_container ( mu_Context * ctx )
```

**Native result:** `mu_Container *`.

**Call shape [`mu_get_current_container`](../ui.lm2#L749):**

```lm2
ui\microui\mu_get_current_container(input_ctx)
```

**C implementation:** [microui.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-304)

Source: [microui.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-231) · [LMX adapter: ui.lm2:744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-744)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:231 (microui: mu_get_current_container)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-231) · [LMX adapter: ui.lm2:744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-744)


<a id="method-capi_e77b5d299ed23b20"></a>
## `mu_get_id`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `data` | `const: @` | Bytes whose contents contribute to the widget identifier. † |
| `size` | `int` | Number of input bytes contributing to the widget identifier. † |

**LMX result type:** `mu_Id`.

```c
mu_Id mu_get_id ( mu_Context * ctx , const void * data , int size )
```

**Native result:** `mu_Id`.

**Call shape [`mu_get_id`](../ui.lm2#L214):**

```lm2
ui\microui\mu_get_id(input_ctx input_data input_size)
```

**C implementation:** [microui.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-230)

Source: [microui.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-224) · [LMX adapter: ui.lm2:205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-205) · [microui.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-224) · [LMX adapter: ui.lm2:205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-205)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:224 (microui: mu_get_id)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-224) · [LMX adapter: ui.lm2:205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-205)


<a id="method-capi_db951bd3d78f0130"></a>
## `mu_header_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `label` | `const: @char` | Text label displayed for the UI element. † |
| `opt` | `int` | Bitwise combination of MU_OPT control or layout options. † |

**LMX result type:** `int`.

```c
int mu_header_ex ( mu_Context * ctx , const char * label , int opt )
```

**Native result:** `int`.

**Call shape [`mu_header_ex`](../ui.lm2#L125):**

```lm2
ui\microui\mu_header_ex(input_ctx input_label input_opt)
```

**C implementation:** [microui.c:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-967)

Source: [microui.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-285) · [LMX adapter: ui.lm2:109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-109) · [microui.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-285) · [LMX adapter: ui.lm2:109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-109)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:285 (microui: mu_header_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-285) · [LMX adapter: ui.lm2:109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-109)


<a id="method-capi_1369b8d08ade99f6"></a>
## `mu_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |

```c
void mu_init ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape [`mu_init`](../ui.lm2#L787):**

```lm2
ui\microui\mu_init(input_ctx)
```

**C implementation:** [microui.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-130)

Source: [microui.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-220) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:220 (microui: mu_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-220) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

<a id="scenario-more_systems_microui_input"></a>
**Collect text and key state for an interface**

Feed MicroUI two text chunks and presses of Shift and Ctrl. Text input and held keys are stored separately.

```lm3
include: "../bindings/ui.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/graphics_microui.lm2"

MoreSystemsMicrouiInput:
    return: int
    run:
        ui\microui\mu_Context: context
        ui\microui\mu_init(@context)
        ui\microui\mu_input_text(@context "hel")
        ui\microui\mu_input_text(@context "lo")
        ui\microui\mu_input_keydown(@context MicrouiNative\MU_KEY_SHIFT())
        ui\microui\mu_input_keydown(@context MicrouiNative\MU_KEY_CTRL())
        ui\microui\mu_input_keyup(@context MicrouiNative\MU_KEY_SHIFT())
        Standard\assert(Standard\strcmp(context\input_text "hello") = 0)
        Standard\assert(context\key_down = MicrouiNative\MU_KEY_CTRL())
        Standard\assert(context\key_pressed = (MicrouiNative\MU_KEY_SHIFT() | MicrouiNative\MU_KEY_CTRL()))
        Standard\puts("MicroUI: hello; Ctrl held; Shift released")
        return: 0
```

The text becomes “hello”. Releasing Shift leaves Ctrl held, while the pressed-key mask retains both press events.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_microui_input.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_microui_input.lm3&lang=en&ref=main#line-1)


<a id="method-capi_eedd50edf66365f2"></a>
## `mu_input_keydown`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `key` | `int` | Keyboard key bit selected by a MU_KEY constant. † |

```c
void mu_input_keydown ( mu_Context * ctx , int key )
```

**Native result:** `void`.

**Call shape [`mu_input_keydown`](../ui.lm2#L247):**

```lm2
ui\microui\mu_input_keydown(input_ctx input_key)
```

**C implementation:** [microui.c:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-404)

Source: [microui.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-243) · [LMX adapter: ui.lm2:241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-241) · [microui.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-243) · [LMX adapter: ui.lm2:241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-241)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:243 (microui: mu_input_keydown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-243) · [LMX adapter: ui.lm2:241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-241)


<a id="method-capi_042c8cf174be87d0"></a>
## `mu_input_keyup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `key` | `int` | Keyboard key bit selected by a MU_KEY constant. † |

```c
void mu_input_keyup ( mu_Context * ctx , int key )
```

**Native result:** `void`.

**Call shape [`mu_input_keyup`](../ui.lm2#L253):**

```lm2
ui\microui\mu_input_keyup(input_ctx input_key)
```

**C implementation:** [microui.c:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-410)

Source: [microui.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-244) · [LMX adapter: ui.lm2:241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-241) · [microui.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-244) · [LMX adapter: ui.lm2:241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-241)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:244 (microui: mu_input_keyup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-244) · [LMX adapter: ui.lm2:241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-241)


<a id="method-capi_8613e02d94caf006"></a>
## `mu_input_mousedown`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `x` | `int` | Mouse position on the x axis. † |
| `y` | `int` | Mouse position on the y axis. † |
| `btn` | `int` | Mouse button bit selected by a MU_MOUSE constant. † |

```c
void mu_input_mousedown ( mu_Context * ctx , int x , int y , int btn )
```

**Native result:** `void`.

**Call shape [`mu_input_mousedown`](../ui.lm2#L330):**

```lm2
ui\microui\mu_input_mousedown(input_ctx input_x input_y input_btn)
```

**C implementation:** [microui.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-385)

Source: [microui.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-240) · [LMX adapter: ui.lm2:320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-320) · [microui.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-240) · [LMX adapter: ui.lm2:320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-320)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:240 (microui: mu_input_mousedown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-240) · [LMX adapter: ui.lm2:320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-320)


<a id="method-capi_1d0c0b2ac3a89ace"></a>
## `mu_input_mousemove`

============================================================================ * input handlers *============================================================================

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `x` | `int` | Mouse position on the x axis. † |
| `y` | `int` | Mouse position on the y axis. † |

```c
void mu_input_mousemove ( mu_Context * ctx , int x , int y )
```

**Native result:** `void`.

**Call shape [`mu_input_mousemove`](../ui.lm2#L308):**

```lm2
ui\microui\mu_input_mousemove(input_ctx input_x input_y)
```

**C implementation:** [microui.c:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-380)

Source: [microui.c:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-376) · [microui.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-239) · [LMX adapter: ui.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-298) · [microui.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-239) · [LMX adapter: ui.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-298)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:239 (microui: mu_input_mousemove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-239) · [LMX adapter: ui.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-298)


<a id="method-capi_82c3ed0e056e3cf9"></a>
## `mu_input_mouseup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `x` | `int` | Mouse position on the x axis. † |
| `y` | `int` | Mouse position on the y axis. † |
| `btn` | `int` | Mouse button bit selected by a MU_MOUSE constant. † |

```c
void mu_input_mouseup ( mu_Context * ctx , int x , int y , int btn )
```

**Native result:** `void`.

**Call shape [`mu_input_mouseup`](../ui.lm2#L338):**

```lm2
ui\microui\mu_input_mouseup(input_ctx input_x input_y input_btn)
```

**C implementation:** [microui.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-392)

Source: [microui.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-241) · [LMX adapter: ui.lm2:320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-320) · [microui.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-241) · [LMX adapter: ui.lm2:320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-320)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:241 (microui: mu_input_mouseup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-241) · [LMX adapter: ui.lm2:320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-320)


<a id="method-capi_02fc9a66167c1c0b"></a>
## `mu_input_scroll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `x` | `int` | Horizontal scroll displacement. † |
| `y` | `int` | Vertical scroll displacement. † |

```c
void mu_input_scroll ( mu_Context * ctx , int x , int y )
```

**Native result:** `void`.

**Call shape [`mu_input_scroll`](../ui.lm2#L315):**

```lm2
ui\microui\mu_input_scroll(input_ctx input_x input_y)
```

**C implementation:** [microui.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-398)

Source: [microui.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-242) · [LMX adapter: ui.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-298) · [microui.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-242) · [LMX adapter: ui.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-298)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:242 (microui: mu_input_scroll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-242) · [LMX adapter: ui.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-298)


<a id="method-capi_9337684adb90e6e7"></a>
## `mu_input_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `text` | `const: @char` | Character data processed by this text operation. † |

```c
void mu_input_text ( mu_Context * ctx , const char * text )
```

**Native result:** `void`.

**Call shape [`mu_input_text`](../ui.lm2#L92):**

```lm2
ui\microui\mu_input_text(input_ctx input_text)
```

**C implementation:** [microui.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-415)

Source: [microui.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-245) · [LMX adapter: ui.lm2:86](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-86)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:245 (microui: mu_input_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-245) · [LMX adapter: ui.lm2:86](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-86)


<a id="method-capi_7d8e27ce63444cab"></a>
## `mu_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `text` | `const: @char` | Character data processed by this text operation. † |

```c
void mu_label ( mu_Context * ctx , const char * text )
```

**Native result:** `void`.

**Call shape [`mu_label`](../ui.lm2#L98):**

```lm2
ui\microui\mu_label(input_ctx input_text)
```

**C implementation:** [microui.c:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-727)

Source: [microui.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-278) · [LMX adapter: ui.lm2:86](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-86)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:278 (microui: mu_label)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-278) · [LMX adapter: ui.lm2:86](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-86)


<a id="method-capi_d64874a26056620f"></a>
## `mu_layout_begin_column`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |

```c
void mu_layout_begin_column ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape [`mu_layout_begin_column`](../ui.lm2#L792):**

```lm2
ui\microui\mu_layout_begin_column(input_ctx)
```

**C implementation:** [microui.c:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-530)

Source: [microui.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-258) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:258 (microui: mu_layout_begin_column)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-258) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)


<a id="method-capi_69e944b2876d0f5c"></a>
## `mu_layout_end_column`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |

```c
void mu_layout_end_column ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape [`mu_layout_end_column`](../ui.lm2#L797):**

```lm2
ui\microui\mu_layout_end_column(input_ctx)
```

**C implementation:** [microui.c:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-535)

Source: [microui.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-259) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:259 (microui: mu_layout_end_column)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-259) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)


<a id="method-capi_fa663b6afbd37dc8"></a>
## `mu_layout_height`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `height` | `int` | Height to use for subsequent layout items. † |

```c
void mu_layout_height ( mu_Context * ctx , int height )
```

**Native result:** `void`.

**Call shape [`mu_layout_height`](../ui.lm2#L237):**

```lm2
ui\microui\mu_layout_height(input_ctx input_height)
```

**C implementation:** [microui.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-566)

Source: [microui.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-257) · [LMX adapter: ui.lm2:231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-231) · [microui.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-257) · [LMX adapter: ui.lm2:231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-231)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:257 (microui: mu_layout_height)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-257) · [LMX adapter: ui.lm2:231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-231)


<a id="method-capi_9de6aa3e7a91dd8d"></a>
## `mu_layout_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |

**LMX result type:** `mu_Rect`.

```c
mu_Rect mu_layout_next ( mu_Context * ctx )
```

**Native result:** `mu_Rect`.

**Call shape [`mu_layout_next`](../ui.lm2#L740):**

```lm2
ui\microui\mu_layout_next(input_ctx)
```

**C implementation:** [microui.c:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-578)

Source: [microui.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-261) · [LMX adapter: ui.lm2:730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-730)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:261 (microui: mu_layout_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-261) · [LMX adapter: ui.lm2:730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-730)


<a id="method-capi_d0157644497f8dfb"></a>
## `mu_layout_row`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `items` | `int` | Number of items in the layout row. † |
| `widths` | `const: @int` | Per-item widths for the layout row. † |
| `height` | `int` | Height of the layout row. † |

```c
void mu_layout_row ( mu_Context * ctx , int items , const int * widths , int height )
```

**Native result:** `void`.

**Call shape [`mu_layout_row`](../ui.lm2#L278):**

```lm2
ui\microui\mu_layout_row(input_ctx input_items input_widths input_height)
```

**C implementation:** [microui.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-548)

Source: [microui.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-255) · [LMX adapter: ui.lm2:268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-268) · [microui.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-255) · [LMX adapter: ui.lm2:268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-268)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:255 (microui: mu_layout_row)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-255) · [LMX adapter: ui.lm2:268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-268)


<a id="method-capi_dcddca99f811ef86"></a>
## `mu_layout_set_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `r` | `mu_Rect` | Rectangle assigned to the next layout item. † |
| `relative` | `int` | Whether the supplied rectangle is relative to the current layout body. † |

```c
void mu_layout_set_next ( mu_Context * ctx , mu_Rect r , int relative )
```

**Native result:** `void`.

**Call shape [`mu_layout_set_next`](../ui.lm2#L467):**

```lm2
ui\microui\mu_layout_set_next(input_ctx input_r input_relative)
```

**C implementation:** [microui.c:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-571)

Source: [microui.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-260) · [LMX adapter: ui.lm2:459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-459) · [microui.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-260) · [LMX adapter: ui.lm2:459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-459)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:260 (microui: mu_layout_set_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-260) · [LMX adapter: ui.lm2:459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-459)


<a id="method-capi_bbe8a353d1a86430"></a>
## `mu_layout_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `width` | `int` | Width to use for subsequent layout items. † |

```c
void mu_layout_width ( mu_Context * ctx , int width )
```

**Native result:** `void`.

**Call shape [`mu_layout_width`](../ui.lm2#L263):**

```lm2
ui\microui\mu_layout_width(input_ctx input_width)
```

**C implementation:** [microui.c:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-561)

Source: [microui.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-256) · [LMX adapter: ui.lm2:257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-257) · [microui.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-256) · [LMX adapter: ui.lm2:257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-257)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:256 (microui: mu_layout_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-256) · [LMX adapter: ui.lm2:257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-257)


<a id="method-capi_c0803dc311e54d6c"></a>
## `mu_mouse_over`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `rect` | `mu_Rect` | Rectangle defining the affected widget, drawing area or clip region. † |

**LMX result type:** `int`.

```c
int mu_mouse_over ( mu_Context * ctx , mu_Rect rect )
```

**Native result:** `int`.

**Call shape [`mu_mouse_over`](../ui.lm2#L438):**

```lm2
ui\microui\mu_mouse_over(input_ctx input_rect)
```

**C implementation:** [microui.c:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-672)

Source: [microui.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-265) · [LMX adapter: ui.lm2:431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-431) · [microui.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-265) · [LMX adapter: ui.lm2:431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-431)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:265 (microui: mu_mouse_over)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-265) · [LMX adapter: ui.lm2:431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-431)


<a id="method-capi_9f68b93aeeb0db4e"></a>
## `mu_next_command`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `cmd` | `@@mu_Command` | Command cursor advanced to the next drawing command. † |

**LMX result type:** `int`.

```c
int mu_next_command ( mu_Context * ctx , mu_Command * * cmd )
```

**Native result:** `int`.

**Call shape [`mu_next_command`](../ui.lm2#L625):**

```lm2
ui\microui\mu_next_command(input_ctx input_cmd)
```

**C implementation:** [microui.c:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-437)

Source: [microui.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-248) · [LMX adapter: ui.lm2:618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-618) · [microui.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-248) · [LMX adapter: ui.lm2:618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-618)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:248 (microui: mu_next_command)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-248) · [LMX adapter: ui.lm2:618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-618)


<a id="method-capi_583ebf2abbe13ba1"></a>
## `mu_number_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `value` | `@mu_Real` | Numeric value edited by the control. † |
| `step` | `mu_Real` | Numeric increment used by the control. † |
| `fmt` | `const: @char` | Number-format string for displaying the numeric control value. † |
| `opt` | `int` | Bitwise combination of MU_OPT control or layout options. † |

**LMX result type:** `int`.

```c
int mu_number_ex ( mu_Context * ctx , mu_Real * value , mu_Real step , const char * fmt , int opt )
```

**Native result:** `int`.

**Call shape [`mu_number_ex`](../ui.lm2#L591):**

```lm2
ui\microui\mu_number_ex(input_ctx input_value input_step input_fmt input_opt)
```

<a id="worked-capi_583ebf2abbe13ba1"></a>
**LMX example · `mu_number_ex`**

Display a number field with step 0.5. Redraw the related graph only if the value changes.

```lm2
ui\microui\mu_Real: step := 0.5
int: flags := ui\microui\mu_number_ex(ctx amount step format options)
int: redraw := flags = 4
```

Dragging to a new value sets `MU_RES_CHANGE`, which has value 4. This makes `redraw` equal to 1.

**C implementation:** [microui.c:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-894)

Source: [microui.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-284) · [LMX adapter: ui.lm2:578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-578) · [microui.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-284) · [LMX adapter: ui.lm2:578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-578)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:284 (microui: mu_number_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-284) · [LMX adapter: ui.lm2:578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-578)


<a id="method-capi_bacfa7b7bef63452"></a>
## `mu_open_popup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `name` | `const: @char` | Name identifying the container, panel or popup. † |

```c
void mu_open_popup ( mu_Context * ctx , const char * name )
```

**Native result:** `void`.

**Call shape [`mu_open_popup`](../ui.lm2#L82):**

```lm2
ui\microui\mu_open_popup(input_ctx input_name)
```

**C implementation:** [microui.c:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1168)

Source: [microui.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-290) · [LMX adapter: ui.lm2:76](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-76) · [microui.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-290) · [LMX adapter: ui.lm2:76](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-76)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:290 (microui: mu_open_popup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-290) · [LMX adapter: ui.lm2:76](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-76)


<a id="method-capi_8ba51ec2cbb04ab7"></a>
## `mu_pool_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `items` | `@mu_PoolItem` | Retained-state pool entries. † |
| `len` | `int` | Number of entries in the retained-state pool. † |
| `id` | `mu_Id` | Identifier of the retained-state item to locate or initialize. † |

**LMX result type:** `int`.

```c
int mu_pool_get ( mu_Context * ctx , mu_PoolItem * items , int len , mu_Id id )
```

**Native result:** `int`.

**Call shape [`mu_pool_get`](../ui.lm2#L563):**

```lm2
ui\microui\mu_pool_get(input_ctx input_items input_len input_id)
```

**C implementation:** [microui.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-361)

Source: [microui.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-236) · [LMX adapter: ui.lm2:552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-552) · [microui.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-236) · [LMX adapter: ui.lm2:552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-552)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:236 (microui: mu_pool_get)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-236) · [LMX adapter: ui.lm2:552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-552)


<a id="method-capi_6e65f834d74a240c"></a>
## `mu_pool_init`

============================================================================ * pool *============================================================================

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `items` | `@mu_PoolItem` | Retained-state pool entries. † |
| `len` | `int` | Number of entries in the retained-state pool. † |
| `id` | `mu_Id` | Identifier of the retained-state item to locate or initialize. † |

**LMX result type:** `int`.

```c
int mu_pool_init ( mu_Context * ctx , mu_PoolItem * items , int len , mu_Id id )
```

**Native result:** `int`.

**Call shape [`mu_pool_init`](../ui.lm2#L573):**

```lm2
ui\microui\mu_pool_init(input_ctx input_items input_len input_id)
```

**C implementation:** [microui.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-346)

Source: [microui.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-342) · [microui.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-235) · [LMX adapter: ui.lm2:552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-552) · [microui.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-235) · [LMX adapter: ui.lm2:552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-552)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:235 (microui: mu_pool_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-235) · [LMX adapter: ui.lm2:552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-552)


<a id="method-capi_0345c61b95e44f04"></a>
## `mu_pool_update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `items` | `@mu_PoolItem` | Retained-state pool entries. † |
| `idx` | `int` | Pool-entry index whose last-use state is updated. † |

```c
void mu_pool_update ( mu_Context * ctx , mu_PoolItem * items , int idx )
```

**Native result:** `void`.

**Call shape [`mu_pool_update`](../ui.lm2#L547):**

```lm2
ui\microui\mu_pool_update(input_ctx input_items input_idx)
```

**C implementation:** [microui.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-371)

Source: [microui.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-237) · [LMX adapter: ui.lm2:539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-539) · [microui.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-237) · [LMX adapter: ui.lm2:539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-539)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:237 (microui: mu_pool_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-237) · [LMX adapter: ui.lm2:539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-539)


<a id="method-capi_e40bc8f105fa114f"></a>
## `mu_pop_clip_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |

```c
void mu_pop_clip_rect ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape [`mu_pop_clip_rect`](../ui.lm2#L802):**

```lm2
ui\microui\mu_pop_clip_rect(input_ctx)
```

**C implementation:** [microui.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-255)

Source: [microui.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-228) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:228 (microui: mu_pop_clip_rect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-228) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)


<a id="method-capi_2b3284adfe27f1ea"></a>
## `mu_pop_id`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |

```c
void mu_pop_id ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape [`mu_pop_id`](../ui.lm2#L807):**

```lm2
ui\microui\mu_pop_id(input_ctx)
```

**C implementation:** [microui.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-244)

Source: [microui.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-226) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:226 (microui: mu_pop_id)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-226) · [LMX adapter: ui.lm2:753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)


<a id="method-capi_df4e3077e5acb394"></a>
## `mu_push_clip_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `rect` | `mu_Rect` | Rectangle defining the affected widget, drawing area or clip region. † |

```c
void mu_push_clip_rect ( mu_Context * ctx , mu_Rect rect )
```

**Native result:** `void`.

**Call shape [`mu_push_clip_rect`](../ui.lm2#L448):**

```lm2
ui\microui\mu_push_clip_rect(input_ctx input_rect)
```

**C implementation:** [microui.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-249)

Source: [microui.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-227) · [LMX adapter: ui.lm2:442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-442) · [microui.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-227) · [LMX adapter: ui.lm2:442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-442)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:227 (microui: mu_push_clip_rect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-227) · [LMX adapter: ui.lm2:442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-442)


<a id="method-capi_07cc2a8d0a5d8757"></a>
## `mu_push_command`

============================================================================ * commandlist *============================================================================

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `type` | `int` | Drawing-command kind. † |
| `size` | `int` | Storage size of the command record. † |

**LMX result type:** `@mu_Command`.

```c
mu_Command * mu_push_command ( mu_Context * ctx , int type , int size )
```

**Native result:** `mu_Command *`.

**Call shape [`mu_push_command`](../ui.lm2#L294):**

```lm2
ui\microui\mu_push_command(input_ctx input_type input_size)
```

**C implementation:** [microui.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-427)

Source: [microui.c:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-423) · [microui.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-247) · [LMX adapter: ui.lm2:283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-283) · [microui.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-247) · [LMX adapter: ui.lm2:283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-283)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:247 (microui: mu_push_command)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-247) · [LMX adapter: ui.lm2:283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-283)


<a id="method-capi_7665d6b05cc96eb8"></a>
## `mu_push_id`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `data` | `const: @` | Bytes whose contents contribute to the widget identifier. † |
| `size` | `int` | Number of input bytes contributing to the widget identifier. † |

```c
void mu_push_id ( mu_Context * ctx , const void * data , int size )
```

**Native result:** `void`.

**Call shape [`mu_push_id`](../ui.lm2#L226):**

```lm2
ui\microui\mu_push_id(input_ctx input_data input_size)
```

**C implementation:** [microui.c:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-239)

Source: [microui.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-225) · [LMX adapter: ui.lm2:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-218) · [microui.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-225) · [LMX adapter: ui.lm2:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-218)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:225 (microui: mu_push_id)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-225) · [LMX adapter: ui.lm2:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-218)


<a id="method-capi_6601e60ce9e2b712"></a>
## `mu_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `int` | Horizontal coordinate. † |
| `y` | `int` | Vertical coordinate. † |
| `w` | `int` | Rectangle width. † |
| `h` | `int` | Rectangle height. † |

**LMX result type:** `mu_Rect`.

```c
mu_Rect mu_rect ( int x , int y , int w , int h )
```

**Native result:** `mu_Rect`.

**Call shape [`mu_rect`](../ui.lm2#L49):**

```lm2
ui\microui\mu_rect(input_x input_y input_w input_h)
```

**C implementation:** [microui.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-83)

Source: [microui.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-217) · [LMX adapter: ui.lm2:38](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-38) · [microui.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-217) · [LMX adapter: ui.lm2:38](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-38)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:217 (microui: mu_rect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-217) · [LMX adapter: ui.lm2:38](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-38)


<a id="method-capi_237fcdcb8275707e"></a>
## `mu_set_clip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `rect` | `mu_Rect` | Rectangle defining the affected widget, drawing area or clip region. † |

```c
void mu_set_clip ( mu_Context * ctx , mu_Rect rect )
```

**Native result:** `void`.

**Call shape [`mu_set_clip`](../ui.lm2#L454):**

```lm2
ui\microui\mu_set_clip(input_ctx input_rect)
```

**C implementation:** [microui.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-459)

Source: [microui.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-249) · [LMX adapter: ui.lm2:442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-442) · [microui.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-249) · [LMX adapter: ui.lm2:442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-442)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:249 (microui: mu_set_clip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-249) · [LMX adapter: ui.lm2:442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-442)


<a id="method-capi_df77cc2472027e23"></a>
## `mu_set_focus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `id` | `mu_Id` | Widget identifier used for focus and interaction state. † |

```c
void mu_set_focus ( mu_Context * ctx , mu_Id id )
```

**Native result:** `void`.

**Call shape [`mu_set_focus`](../ui.lm2#L383):**

```lm2
ui\microui\mu_set_focus(input_ctx input_id)
```

**C implementation:** [microui.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-213)

Source: [microui.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-223) · [LMX adapter: ui.lm2:377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-377) · [microui.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-223) · [LMX adapter: ui.lm2:377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-377)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:223 (microui: mu_set_focus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-223) · [LMX adapter: ui.lm2:377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-377)


<a id="method-capi_f31ff2ffb4c9cfce"></a>
## `mu_slider_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `value` | `@mu_Real` | Numeric value edited by the control. † |
| `low` | `mu_Real` | Lower bound of the slider value. † |
| `high` | `mu_Real` | Upper bound of the slider value. † |
| `step` | `mu_Real` | Numeric increment used by the control. † |
| `fmt` | `const: @char` | Number-format string for displaying the numeric control value. † |
| `opt` | `int` | Bitwise combination of MU_OPT control or layout options. † |

**LMX result type:** `int`.

```c
int mu_slider_ex ( mu_Context * ctx , mu_Real * value , mu_Real low , mu_Real high , mu_Real step , const char * fmt , int opt )
```

**Native result:** `int`.

**Call shape [`mu_slider_ex`](../ui.lm2#L613):**

```lm2
ui\microui\mu_slider_ex(input_ctx input_value input_low input_high input_step input_fmt input_opt)
```

**C implementation:** [microui.c:852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-852)

Source: [microui.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-283) · [LMX adapter: ui.lm2:596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-596) · [microui.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-283) · [LMX adapter: ui.lm2:596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-596)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:283 (microui: mu_slider_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-283) · [LMX adapter: ui.lm2:596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-596)


<a id="method-capi_e5782e156d4eac67"></a>
## `mu_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `text` | `const: @char` | Character data processed by this text operation. † |

```c
void mu_text ( mu_Context * ctx , const char * text )
```

**Native result:** `void`.

**Call shape [`mu_text`](../ui.lm2#L104):**

```lm2
ui\microui\mu_text(input_ctx input_text)
```

<a id="worked-capi_e5782e156d4eac67"></a>
**LMX example · `mu_text`**

Count calls to `mu_text` while processing the next item.

```lm2
if: hasItem
    ui\microui\mu_text(ctx text)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**C implementation:** [microui.c:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-701)

Source: [microui.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-277) · [LMX adapter: ui.lm2:86](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-86)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:277 (microui: mu_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-277) · [LMX adapter: ui.lm2:86](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-86)


<a id="method-capi_e01993f4208da50f"></a>
## `mu_textbox_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `buf` | `@char` | Editable text buffer for the textbox. † |
| `bufsz` | `int` | Capacity of the textbox buffer. † |
| `opt` | `int` | Bitwise combination of MU_OPT control or layout options. † |

**LMX result type:** `int`.

```c
int mu_textbox_ex ( mu_Context * ctx , char * buf , int bufsz , int opt )
```

**Native result:** `int`.

**Call shape [`mu_textbox_ex`](../ui.lm2#L503):**

```lm2
ui\microui\mu_textbox_ex(input_ctx input_buf input_bufsz input_opt)
```

**C implementation:** [microui.c:845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-845)

Source: [microui.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-282) · [LMX adapter: ui.lm2:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-492) · [microui.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-282) · [LMX adapter: ui.lm2:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-492)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:282 (microui: mu_textbox_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-282) · [LMX adapter: ui.lm2:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-492)


<a id="method-capi_0a03f7d932efd4b6"></a>
## `mu_textbox_raw`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `buf` | `@char` | Editable text buffer for the textbox. † |
| `bufsz` | `int` | Capacity of the textbox buffer. † |
| `id` | `mu_Id` | Widget identifier used for focus and interaction state. † |
| `r` | `mu_Rect` | Rectangle defining the affected widget, drawing area or clip region. † |
| `opt` | `int` | Bitwise combination of MU_OPT control or layout options. † |

**LMX result type:** `int`.

```c
int mu_textbox_raw ( mu_Context * ctx , char * buf , int bufsz , mu_Id id , mu_Rect r , int opt )
```

**Native result:** `int`.

**Call shape [`mu_textbox_raw`](../ui.lm2#L523):**

```lm2
ui\microui\mu_textbox_raw(input_ctx input_buf input_bufsz input_id input_r input_opt)
```

**C implementation:** [microui.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-772)

Source: [microui.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-281) · [LMX adapter: ui.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-508) · [microui.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-281) · [LMX adapter: ui.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-508)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:281 (microui: mu_textbox_raw)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-281) · [LMX adapter: ui.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-508)


<a id="method-capi_d89900f84e1126cc"></a>
## `mu_update_control`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `id` | `mu_Id` | Widget identifier used for focus and interaction state. † |
| `rect` | `mu_Rect` | Rectangle defining the affected widget, drawing area or clip region. † |
| `opt` | `int` | Bitwise combination of MU_OPT control or layout options. † |

```c
void mu_update_control ( mu_Context * ctx , mu_Id id , mu_Rect rect , int opt )
```

**Native result:** `void`.

**Call shape [`mu_update_control`](../ui.lm2#L398):**

```lm2
ui\microui\mu_update_control(input_ctx input_id input_rect input_opt)
```

**C implementation:** [microui.c:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-679)

Source: [microui.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-266) · [LMX adapter: ui.lm2:388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-388) · [microui.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-266) · [LMX adapter: ui.lm2:388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-388)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:266 (microui: mu_update_control)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-266) · [LMX adapter: ui.lm2:388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-388)


<a id="method-capi_1b7eb576f0330764"></a>
## `mu_vec2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `int` | Horizontal coordinate. † |
| `y` | `int` | Vertical coordinate. † |

**LMX result type:** `mu_Vec2`.

```c
mu_Vec2 mu_vec2 ( int x , int y )
```

**Native result:** `mu_Vec2`.

**Call shape [`mu_vec2`](../ui.lm2#L34):**

```lm2
ui\microui\mu_vec2(input_x input_y)
```

**C implementation:** [microui.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-76)

Source: [microui.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-216) · [LMX adapter: ui.lm2:27](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-27) · [microui.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-216) · [LMX adapter: ui.lm2:27](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-27)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:216 (microui: mu_vec2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-216) · [LMX adapter: ui.lm2:27](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-27)
