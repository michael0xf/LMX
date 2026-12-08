# graphics:microui — method reference

Pinned source version: `0850aba86095`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-138)

Source: [microui.h:221](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L221)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_begin](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L221)


<a id="method-capi_ec41f61be4d8bbee"></a>
## `mu_begin_panel_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `name` | `const_char_ptr` | Name identifying the container, panel or popup. † |
| `opt` | `int` | Bitwise combination of MU_OPT control or layout options. † |

```c
void mu_begin_panel_ex ( mu_Context * ctx , const char * name , int opt )
```

**Native result:** `void`.

**Call shape [`mu_begin_panel_ex`](../ui.lm2#L137):**

```lm2
ui\microui\mu_begin_panel_ex(input_ctx input_name input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1191)

Source: [microui.h:293](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L293) · [microui.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L293)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_begin_panel_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L293)


<a id="method-capi_7f2c7a678beb9097"></a>
## `mu_begin_popup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `name` | `const_char_ptr` | Name identifying the container, panel or popup. † |

**LMX result type:** `int`.

```c
int mu_begin_popup ( mu_Context * ctx , const char * name )
```

**Native result:** `int`.

**Call shape [`mu_begin_popup`](../ui.lm2#L61):**

```lm2
ui\microui\mu_begin_popup(input_ctx input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:1179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1179)

Source: [microui.h:291](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L291) · [microui.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L291)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_begin_popup](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L291)


<a id="method-capi_0a37f6f91a932946"></a>
## `mu_begin_treenode_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `label` | `const_char_ptr` | Text label displayed for the UI element. † |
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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-972)

Source: [microui.h:286](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L286) · [microui.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L286)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_begin_treenode_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L286)


<a id="method-capi_b96ef646545a947b"></a>
## `mu_begin_window_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `title` | `const_char_ptr` | Text displayed as the title of the UI element or window. † |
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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:1083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1083)

Source: [microui.h:288](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L288) · [microui.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L288)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_begin_window_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L288)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-337)

Source: [microui.h:233](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L233) · [microui.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L233)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_bring_to_front](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L233)


<a id="method-capi_bb254a3d1f6ce65d"></a>
## `mu_button_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `label` | `const_char_ptr` | Text label displayed for the UI element. † |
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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-732)

Source: [microui.h:279](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L279) · [microui.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L279)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_button_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L279)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-266)

Source: [microui.h:230](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L230) · [microui.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L230)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_check_clip](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L230)


<a id="method-capi_45100e8e7c3ae024"></a>
## `mu_checkbox`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `label` | `const_char_ptr` | Text label displayed for the UI element. † |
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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-750)

Source: [microui.h:280](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L280) · [microui.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L280)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_checkbox](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L280)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-90)

Source: [microui.h:218](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L218) · [microui.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L218)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_color](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L218)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-477)

Source: [microui.h:251](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L251) · [microui.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L251)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_draw_box](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L251)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-643)

Source: [microui.h:263](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L263) · [microui.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L263)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_draw_control_frame](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L263)


<a id="method-capi_c5d789809e7c95ec"></a>
## `mu_draw_control_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-652)

Source: [microui.h:264](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L264) · [microui.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L264)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_draw_control_text](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L264)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-507)

Source: [microui.h:253](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L253) · [microui.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L253)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_draw_icon](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L253)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-466)

Source: [microui.h:250](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L250) · [microui.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L250)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_draw_rect](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L250)


<a id="method-capi_0f5f7940de6338f7"></a>
## `mu_draw_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `font` | `mu_Font` | Font used to draw the text. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-485)

Source: [microui.h:252](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L252) · [microui.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L252)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_draw_text](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L252)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-156)

Source: [microui.h:222](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L222)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_end](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L222)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:1205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1205)

Source: [microui.h:294](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L294)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_end_panel](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L294)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1186)

Source: [microui.h:292](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L292)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_end_popup](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L292)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-982)

Source: [microui.h:287](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L287)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_end_treenode](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L287)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:1162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1162)

Source: [microui.h:289](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L289)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_end_window](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L289)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-260)

Source: [microui.h:229](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L229)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_get_clip_rect](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L229)


<a id="method-capi_d263b1f54cb7ebdf"></a>
## `mu_get_container`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `name` | `const_char_ptr` | Name identifying the container, panel or popup. † |

**LMX result type:** `@mu_Container`.

```c
mu_Container * mu_get_container ( mu_Context * ctx , const char * name )
```

**Native result:** `mu_Container *`.

**Call shape [`mu_get_container`](../ui.lm2#L72):**

```lm2
ui\microui\mu_get_container(input_ctx input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-331)

Source: [microui.h:232](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L232) · [microui.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L232)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_get_container](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L232)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-304)

Source: [microui.h:231](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L231)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_get_current_container](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L231)


<a id="method-capi_e77b5d299ed23b20"></a>
## `mu_get_id`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `data` | `const_void_ptr` | Bytes whose contents contribute to the widget identifier. † |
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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-230)

Source: [microui.h:224](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L224) · [microui.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L224)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_get_id](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L224)


<a id="method-capi_db951bd3d78f0130"></a>
## `mu_header_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `label` | `const_char_ptr` | Text label displayed for the UI element. † |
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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-967)

Source: [microui.h:285](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L285) · [microui.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L285)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_header_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L285)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-130)

Source: [microui.h:220](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L220)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_init](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L220)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-404)

Source: [microui.h:243](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L243) · [microui.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L243)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_input_keydown](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L243)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-410)

Source: [microui.h:244](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L244) · [microui.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L244)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_input_keyup](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L244)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-385)

Source: [microui.h:240](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L240) · [microui.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L240)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_input_mousedown](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L240)


<a id="method-capi_1d0c0b2ac3a89ace"></a>
## `mu_input_mousemove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `x` | `int` | Mouse position on the x axis. † |
| `y` | `int` | Mouse position on the y axis. † |

```c
void mu_input_mousemove ( mu_Context * ctx , int x , int y )
```

============================================================================ * input handlers *============================================================================

**Native result:** `void`.

**Call shape [`mu_input_mousemove`](../ui.lm2#L308):**

```lm2
ui\microui\mu_input_mousemove(input_ctx input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-380)

Source: [microui.c:376](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.c#L376) · [microui.h:239](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L239) · [microui.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L239)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_input_mousemove](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L239)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-392)

Source: [microui.h:241](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L241) · [microui.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L241)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_input_mouseup](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L241)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-398)

Source: [microui.h:242](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L242) · [microui.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L242)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_input_scroll](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L242)


<a id="method-capi_9337684adb90e6e7"></a>
## `mu_input_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `text` | `const_char_ptr` | Character data processed by this text operation. † |

```c
void mu_input_text ( mu_Context * ctx , const char * text )
```

**Native result:** `void`.

**Call shape [`mu_input_text`](../ui.lm2#L92):**

```lm2
ui\microui\mu_input_text(input_ctx input_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-415)

Source: [microui.h:245](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L245)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_input_text](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L245)


<a id="method-capi_7d8e27ce63444cab"></a>
## `mu_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `text` | `const_char_ptr` | Character data processed by this text operation. † |

```c
void mu_label ( mu_Context * ctx , const char * text )
```

**Native result:** `void`.

**Call shape [`mu_label`](../ui.lm2#L98):**

```lm2
ui\microui\mu_label(input_ctx input_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-727)

Source: [microui.h:278](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L278)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_label](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L278)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-530)

Source: [microui.h:258](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L258)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_layout_begin_column](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L258)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-535)

Source: [microui.h:259](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L259)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_layout_end_column](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L259)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-566)

Source: [microui.h:257](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L257) · [microui.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L257)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_layout_height](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L257)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-578)

Source: [microui.h:261](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L261)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_layout_next](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L261)


<a id="method-capi_d0157644497f8dfb"></a>
## `mu_layout_row`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `items` | `int` | Number of items in the layout row. † |
| `widths` | `const_int_ptr` | Per-item widths for the layout row. † |
| `height` | `int` | Height of the layout row. † |

```c
void mu_layout_row ( mu_Context * ctx , int items , const int * widths , int height )
```

**Native result:** `void`.

**Call shape [`mu_layout_row`](../ui.lm2#L278):**

```lm2
ui\microui\mu_layout_row(input_ctx input_items input_widths input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-548)

Source: [microui.h:255](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L255) · [microui.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L255)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_layout_row](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L255)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-571)

Source: [microui.h:260](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L260) · [microui.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L260)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_layout_set_next](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L260)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-561)

Source: [microui.h:256](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L256) · [microui.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L256)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_layout_width](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L256)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-672)

Source: [microui.h:265](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L265) · [microui.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L265)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_mouse_over](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L265)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-437)

Source: [microui.h:248](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L248) · [microui.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L248)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_next_command](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L248)


<a id="method-capi_583ebf2abbe13ba1"></a>
## `mu_number_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `value` | `@mu_Real` | Numeric value edited by the control. † |
| `step` | `mu_Real` | Numeric increment used by the control. † |
| `fmt` | `const_char_ptr` | Number-format string for displaying the numeric control value. † |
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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-894)

Source: [microui.h:284](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L284) · [microui.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L284)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_number_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L284)


<a id="method-capi_bacfa7b7bef63452"></a>
## `mu_open_popup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `name` | `const_char_ptr` | Name identifying the container, panel or popup. † |

```c
void mu_open_popup ( mu_Context * ctx , const char * name )
```

**Native result:** `void`.

**Call shape [`mu_open_popup`](../ui.lm2#L82):**

```lm2
ui\microui\mu_open_popup(input_ctx input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1168)

Source: [microui.h:290](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L290) · [microui.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L290)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_open_popup](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L290)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-361)

Source: [microui.h:236](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L236) · [microui.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L236)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_pool_get](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L236)


<a id="method-capi_6e65f834d74a240c"></a>
## `mu_pool_init`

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

============================================================================ * pool *============================================================================

**Native result:** `int`.

**Call shape [`mu_pool_init`](../ui.lm2#L573):**

```lm2
ui\microui\mu_pool_init(input_ctx input_items input_len input_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-346)

Source: [microui.c:342](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.c#L342) · [microui.h:235](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L235) · [microui.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L235)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_pool_init](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L235)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-371)

Source: [microui.h:237](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L237) · [microui.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L237)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_pool_update](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L237)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-255)

Source: [microui.h:228](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L228)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_pop_clip_rect](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L228)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-244)

Source: [microui.h:226](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L226)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_pop_id](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L226)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-249)

Source: [microui.h:227](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L227) · [microui.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L227)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_push_clip_rect](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L227)


<a id="method-capi_07cc2a8d0a5d8757"></a>
## `mu_push_command`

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

============================================================================ * commandlist *============================================================================

**Native result:** `mu_Command *`.

**Call shape [`mu_push_command`](../ui.lm2#L294):**

```lm2
ui\microui\mu_push_command(input_ctx input_type input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-427)

Source: [microui.c:423](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.c#L423) · [microui.h:247](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L247) · [microui.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L247)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_push_command](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L247)


<a id="method-capi_7665d6b05cc96eb8"></a>
## `mu_push_id`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `data` | `const_void_ptr` | Bytes whose contents contribute to the widget identifier. † |
| `size` | `int` | Number of input bytes contributing to the widget identifier. † |

```c
void mu_push_id ( mu_Context * ctx , const void * data , int size )
```

**Native result:** `void`.

**Call shape [`mu_push_id`](../ui.lm2#L226):**

```lm2
ui\microui\mu_push_id(input_ctx input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-239)

Source: [microui.h:225](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L225) · [microui.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L225)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_push_id](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L225)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-83)

Source: [microui.h:217](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L217) · [microui.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L217)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_rect](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L217)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-459)

Source: [microui.h:249](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L249) · [microui.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L249)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_set_clip](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L249)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-213)

Source: [microui.h:223](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L223) · [microui.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L223)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_set_focus](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L223)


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
| `fmt` | `const_char_ptr` | Number-format string for displaying the numeric control value. † |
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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-852)

Source: [microui.h:283](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L283) · [microui.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L283)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_slider_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L283)


<a id="method-capi_e5782e156d4eac67"></a>
## `mu_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mu_Context` | Immediate-mode user-interface context holding input, layout and drawing state. † |
| `text` | `const_char_ptr` | Character data processed by this text operation. † |

```c
void mu_text ( mu_Context * ctx , const char * text )
```

**Native result:** `void`.

**Call shape [`mu_text`](../ui.lm2#L104):**

```lm2
ui\microui\mu_text(input_ctx input_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-701)

Source: [microui.h:277](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L277)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_text](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L277)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-845)

Source: [microui.h:282](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L282) · [microui.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L282)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_textbox_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L282)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-772)

Source: [microui.h:281](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L281) · [microui.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L281)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_textbox_raw](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L281)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-679)

Source: [microui.h:266](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L266) · [microui.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L266)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_update_control](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L266)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [microui.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-76)

Source: [microui.h:216](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L216) · [microui.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L216)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_vec2](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L216)
