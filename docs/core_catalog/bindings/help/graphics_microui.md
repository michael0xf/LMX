# graphics:microui — method reference

Pinned source version: `0850aba86095`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_cd5612ad9db98577"></a>
## `mu_begin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |

```c
void mu_begin ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_begin(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:221](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L221)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ec41f61be4d8bbee"></a>
## `mu_begin_panel_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `opt` | `int` | Parameter of the source C declaration. |

```c
void mu_begin_panel_ex ( mu_Context * ctx , const char * name , int opt )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_begin_panel_ex(ctx := input_ctx; name := input_name; opt := input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:293](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L293)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7f2c7a678beb9097"></a>
## `mu_begin_popup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |

```c
int mu_begin_popup ( mu_Context * ctx , const char * name )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\microui\mu_begin_popup(ctx := input_ctx; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:291](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L291)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0a37f6f91a932946"></a>
## `mu_begin_treenode_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `label` | `const char *` | Parameter of the source C declaration. |
| `opt` | `int` | Parameter of the source C declaration. |

```c
int mu_begin_treenode_ex ( mu_Context * ctx , const char * label , int opt )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\microui\mu_begin_treenode_ex(ctx := input_ctx; label := input_label; opt := input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:286](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L286)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b96ef646545a947b"></a>
## `mu_begin_window_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `title` | `const char *` | Parameter of the source C declaration. |
| `rect` | `mu_Rect` | Parameter of the source C declaration. |
| `opt` | `int` | Parameter of the source C declaration. |

```c
int mu_begin_window_ex ( mu_Context * ctx , const char * title , mu_Rect rect , int opt )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\microui\mu_begin_window_ex(ctx := input_ctx; title := input_title; rect := input_rect; opt := input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:288](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L288)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b37e0f4a1dcce090"></a>
## `mu_bring_to_front`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `cnt` | `mu_Container *` | Parameter of the source C declaration. |

```c
void mu_bring_to_front ( mu_Context * ctx , mu_Container * cnt )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_bring_to_front(ctx := input_ctx; cnt := input_cnt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:233](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L233)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bb254a3d1f6ce65d"></a>
## `mu_button_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `label` | `const char *` | Parameter of the source C declaration. |
| `icon` | `int` | Parameter of the source C declaration. |
| `opt` | `int` | Parameter of the source C declaration. |

```c
int mu_button_ex ( mu_Context * ctx , const char * label , int icon , int opt )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\microui\mu_button_ex(ctx := input_ctx; label := input_label; icon := input_icon; opt := input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:279](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L279)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_05763b940ffc14fe"></a>
## `mu_check_clip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `r` | `mu_Rect` | Parameter of the source C declaration. |

```c
int mu_check_clip ( mu_Context * ctx , mu_Rect r )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\microui\mu_check_clip(ctx := input_ctx; r := input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:230](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L230)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_45100e8e7c3ae024"></a>
## `mu_checkbox`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `label` | `const char *` | Parameter of the source C declaration. |
| `state` | `int *` | Parameter of the source C declaration. |

```c
int mu_checkbox ( mu_Context * ctx , const char * label , int * state )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\microui\mu_checkbox(ctx := input_ctx; label := input_label; state := input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:280](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L280)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b443fcf4cc0970b5"></a>
## `mu_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `int` | Parameter of the source C declaration. |
| `g` | `int` | Parameter of the source C declaration. |
| `b` | `int` | Parameter of the source C declaration. |
| `a` | `int` | Parameter of the source C declaration. |

```c
mu_Color mu_color ( int r , int g , int b , int a )
```

**Native result:** `mu_Color`.

**Call shape:**

```lm2
ui\microui\mu_color(r := input_r; g := input_g; b := input_b; a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:218](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L218)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ccba02d05aeb0903"></a>
## `mu_draw_box`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `rect` | `mu_Rect` | Parameter of the source C declaration. |
| `color` | `mu_Color` | Parameter of the source C declaration. |

```c
void mu_draw_box ( mu_Context * ctx , mu_Rect rect , mu_Color color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_draw_box(ctx := input_ctx; rect := input_rect; color := input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:251](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L251)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9c527178352816c4"></a>
## `mu_draw_control_frame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `id` | `mu_Id` | Parameter of the source C declaration. |
| `rect` | `mu_Rect` | Parameter of the source C declaration. |
| `colorid` | `int` | Parameter of the source C declaration. |
| `opt` | `int` | Parameter of the source C declaration. |

```c
void mu_draw_control_frame ( mu_Context * ctx , mu_Id id , mu_Rect rect , int colorid , int opt )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_draw_control_frame(ctx := input_ctx; id := input_id; rect := input_rect; colorid := input_colorid; opt := input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:263](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L263)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c5d789809e7c95ec"></a>
## `mu_draw_control_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `str` | `const char *` | Parameter of the source C declaration. |
| `rect` | `mu_Rect` | Parameter of the source C declaration. |
| `colorid` | `int` | Parameter of the source C declaration. |
| `opt` | `int` | Parameter of the source C declaration. |

```c
void mu_draw_control_text ( mu_Context * ctx , const char * str , mu_Rect rect , int colorid , int opt )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_draw_control_text(ctx := input_ctx; str := input_str; rect := input_rect; colorid := input_colorid; opt := input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:264](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L264)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c87d5671af99e7ed"></a>
## `mu_draw_icon`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `id` | `int` | Parameter of the source C declaration. |
| `rect` | `mu_Rect` | Parameter of the source C declaration. |
| `color` | `mu_Color` | Parameter of the source C declaration. |

```c
void mu_draw_icon ( mu_Context * ctx , int id , mu_Rect rect , mu_Color color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_draw_icon(ctx := input_ctx; id := input_id; rect := input_rect; color := input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:253](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L253)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7f31eaa7dc8c1e50"></a>
## `mu_draw_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `rect` | `mu_Rect` | Parameter of the source C declaration. |
| `color` | `mu_Color` | Parameter of the source C declaration. |

```c
void mu_draw_rect ( mu_Context * ctx , mu_Rect rect , mu_Color color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_draw_rect(ctx := input_ctx; rect := input_rect; color := input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:250](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L250)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0f5f7940de6338f7"></a>
## `mu_draw_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `font` | `mu_Font` | Parameter of the source C declaration. |
| `str` | `const char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `pos` | `mu_Vec2` | Parameter of the source C declaration. |
| `color` | `mu_Color` | Parameter of the source C declaration. |

```c
void mu_draw_text ( mu_Context * ctx , mu_Font font , const char * str , int len , mu_Vec2 pos , mu_Color color )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_draw_text(ctx := input_ctx; font := input_font; str := input_str; len := input_len; pos := input_pos; color := input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:252](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L252)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5aec43c5e9520547"></a>
## `mu_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |

```c
void mu_end ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_end(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:222](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L222)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_534a833699627fa8"></a>
## `mu_end_panel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |

```c
void mu_end_panel ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_end_panel(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:294](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L294)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_78bd37124d0e84ff"></a>
## `mu_end_popup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |

```c
void mu_end_popup ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_end_popup(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:292](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L292)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d8c8b7ec74853b0a"></a>
## `mu_end_treenode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |

```c
void mu_end_treenode ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_end_treenode(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:287](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L287)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4c3ba45c0ba43af6"></a>
## `mu_end_window`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |

```c
void mu_end_window ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_end_window(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:289](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L289)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_461d2d4ceb40b242"></a>
## `mu_get_clip_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |

```c
mu_Rect mu_get_clip_rect ( mu_Context * ctx )
```

**Native result:** `mu_Rect`.

**Call shape:**

```lm2
ui\microui\mu_get_clip_rect(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:229](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L229)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d263b1f54cb7ebdf"></a>
## `mu_get_container`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |

```c
mu_Container * mu_get_container ( mu_Context * ctx , const char * name )
```

**Native result:** `mu_Container *`.

**Call shape:**

```lm2
ui\microui\mu_get_container(ctx := input_ctx; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:232](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L232)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f3759cab1bd9548c"></a>
## `mu_get_current_container`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |

```c
mu_Container * mu_get_current_container ( mu_Context * ctx )
```

**Native result:** `mu_Container *`.

**Call shape:**

```lm2
ui\microui\mu_get_current_container(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:231](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L231)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e77b5d299ed23b20"></a>
## `mu_get_id`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `size` | `int` | Parameter of the source C declaration. |

```c
mu_Id mu_get_id ( mu_Context * ctx , const void * data , int size )
```

**Native result:** `mu_Id`.

**Call shape:**

```lm2
ui\microui\mu_get_id(ctx := input_ctx; data := input_data; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:224](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L224)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_db951bd3d78f0130"></a>
## `mu_header_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `label` | `const char *` | Parameter of the source C declaration. |
| `opt` | `int` | Parameter of the source C declaration. |

```c
int mu_header_ex ( mu_Context * ctx , const char * label , int opt )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\microui\mu_header_ex(ctx := input_ctx; label := input_label; opt := input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:285](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L285)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1369b8d08ade99f6"></a>
## `mu_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |

```c
void mu_init ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_init(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:220](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L220)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eedd50edf66365f2"></a>
## `mu_input_keydown`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `key` | `int` | Parameter of the source C declaration. |

```c
void mu_input_keydown ( mu_Context * ctx , int key )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_input_keydown(ctx := input_ctx; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:243](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L243)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_042c8cf174be87d0"></a>
## `mu_input_keyup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `key` | `int` | Parameter of the source C declaration. |

```c
void mu_input_keyup ( mu_Context * ctx , int key )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_input_keyup(ctx := input_ctx; key := input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:244](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L244)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8613e02d94caf006"></a>
## `mu_input_mousedown`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `btn` | `int` | Parameter of the source C declaration. |

```c
void mu_input_mousedown ( mu_Context * ctx , int x , int y , int btn )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_input_mousedown(ctx := input_ctx; x := input_x; y := input_y; btn := input_btn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:240](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L240)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1d0c0b2ac3a89ace"></a>
## `mu_input_mousemove`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |

```c
void mu_input_mousemove ( mu_Context * ctx , int x , int y )
```

============================================================================ * input handlers *============================================================================

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_input_mousemove(ctx := input_ctx; x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.c:376](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.c#L376) · [microui.h:239](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L239)


<a id="method-capi_82c3ed0e056e3cf9"></a>
## `mu_input_mouseup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `btn` | `int` | Parameter of the source C declaration. |

```c
void mu_input_mouseup ( mu_Context * ctx , int x , int y , int btn )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_input_mouseup(ctx := input_ctx; x := input_x; y := input_y; btn := input_btn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:241](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L241)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_02fc9a66167c1c0b"></a>
## `mu_input_scroll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |

```c
void mu_input_scroll ( mu_Context * ctx , int x , int y )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_input_scroll(ctx := input_ctx; x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:242](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L242)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9337684adb90e6e7"></a>
## `mu_input_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `text` | `const char *` | Parameter of the source C declaration. |

```c
void mu_input_text ( mu_Context * ctx , const char * text )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_input_text(ctx := input_ctx; text := input_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:245](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L245)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7d8e27ce63444cab"></a>
## `mu_label`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `text` | `const char *` | Parameter of the source C declaration. |

```c
void mu_label ( mu_Context * ctx , const char * text )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_label(ctx := input_ctx; text := input_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:278](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L278)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d64874a26056620f"></a>
## `mu_layout_begin_column`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |

```c
void mu_layout_begin_column ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_layout_begin_column(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:258](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L258)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_69e944b2876d0f5c"></a>
## `mu_layout_end_column`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |

```c
void mu_layout_end_column ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_layout_end_column(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:259](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L259)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fa663b6afbd37dc8"></a>
## `mu_layout_height`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `height` | `int` | Parameter of the source C declaration. |

```c
void mu_layout_height ( mu_Context * ctx , int height )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_layout_height(ctx := input_ctx; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:257](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L257)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9de6aa3e7a91dd8d"></a>
## `mu_layout_next`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |

```c
mu_Rect mu_layout_next ( mu_Context * ctx )
```

**Native result:** `mu_Rect`.

**Call shape:**

```lm2
ui\microui\mu_layout_next(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:261](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L261)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d0157644497f8dfb"></a>
## `mu_layout_row`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `items` | `int` | Parameter of the source C declaration. |
| `widths` | `const int *` | Parameter of the source C declaration. |
| `height` | `int` | Parameter of the source C declaration. |

```c
void mu_layout_row ( mu_Context * ctx , int items , const int * widths , int height )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_layout_row(ctx := input_ctx; items := input_items; widths := input_widths; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:255](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L255)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dcddca99f811ef86"></a>
## `mu_layout_set_next`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `r` | `mu_Rect` | Parameter of the source C declaration. |
| `relative` | `int` | Parameter of the source C declaration. |

```c
void mu_layout_set_next ( mu_Context * ctx , mu_Rect r , int relative )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_layout_set_next(ctx := input_ctx; r := input_r; relative := input_relative)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:260](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L260)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bbe8a353d1a86430"></a>
## `mu_layout_width`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `width` | `int` | Parameter of the source C declaration. |

```c
void mu_layout_width ( mu_Context * ctx , int width )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_layout_width(ctx := input_ctx; width := input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:256](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L256)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c0803dc311e54d6c"></a>
## `mu_mouse_over`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `rect` | `mu_Rect` | Parameter of the source C declaration. |

```c
int mu_mouse_over ( mu_Context * ctx , mu_Rect rect )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\microui\mu_mouse_over(ctx := input_ctx; rect := input_rect)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:265](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L265)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9f68b93aeeb0db4e"></a>
## `mu_next_command`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `cmd` | `mu_Command * *` | Parameter of the source C declaration. |

```c
int mu_next_command ( mu_Context * ctx , mu_Command * * cmd )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\microui\mu_next_command(ctx := input_ctx; cmd := input_cmd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:248](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L248)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_583ebf2abbe13ba1"></a>
## `mu_number_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `value` | `mu_Real *` | Parameter of the source C declaration. |
| `step` | `mu_Real` | Parameter of the source C declaration. |
| `fmt` | `const char *` | Parameter of the source C declaration. |
| `opt` | `int` | Parameter of the source C declaration. |

```c
int mu_number_ex ( mu_Context * ctx , mu_Real * value , mu_Real step , const char * fmt , int opt )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\microui\mu_number_ex(ctx := input_ctx; value := input_value; step := input_step; fmt := input_fmt; opt := input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:284](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L284)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bacfa7b7bef63452"></a>
## `mu_open_popup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |

```c
void mu_open_popup ( mu_Context * ctx , const char * name )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_open_popup(ctx := input_ctx; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:290](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L290)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8ba51ec2cbb04ab7"></a>
## `mu_pool_get`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `items` | `mu_PoolItem *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `id` | `mu_Id` | Parameter of the source C declaration. |

```c
int mu_pool_get ( mu_Context * ctx , mu_PoolItem * items , int len , mu_Id id )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\microui\mu_pool_get(ctx := input_ctx; items := input_items; len := input_len; id := input_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:236](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L236)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6e65f834d74a240c"></a>
## `mu_pool_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `items` | `mu_PoolItem *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `id` | `mu_Id` | Parameter of the source C declaration. |

```c
int mu_pool_init ( mu_Context * ctx , mu_PoolItem * items , int len , mu_Id id )
```

============================================================================ * pool *============================================================================

**Native result:** `int`.

**Call shape:**

```lm2
ui\microui\mu_pool_init(ctx := input_ctx; items := input_items; len := input_len; id := input_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.c:342](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.c#L342) · [microui.h:235](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L235)


<a id="method-capi_0345c61b95e44f04"></a>
## `mu_pool_update`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `items` | `mu_PoolItem *` | Parameter of the source C declaration. |
| `idx` | `int` | Parameter of the source C declaration. |

```c
void mu_pool_update ( mu_Context * ctx , mu_PoolItem * items , int idx )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_pool_update(ctx := input_ctx; items := input_items; idx := input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:237](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L237)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e40bc8f105fa114f"></a>
## `mu_pop_clip_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |

```c
void mu_pop_clip_rect ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_pop_clip_rect(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:228](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L228)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2b3284adfe27f1ea"></a>
## `mu_pop_id`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |

```c
void mu_pop_id ( mu_Context * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_pop_id(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:226](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L226)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_df4e3077e5acb394"></a>
## `mu_push_clip_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `rect` | `mu_Rect` | Parameter of the source C declaration. |

```c
void mu_push_clip_rect ( mu_Context * ctx , mu_Rect rect )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_push_clip_rect(ctx := input_ctx; rect := input_rect)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:227](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L227)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_07cc2a8d0a5d8757"></a>
## `mu_push_command`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `type` | `int` | Parameter of the source C declaration. |
| `size` | `int` | Parameter of the source C declaration. |

```c
mu_Command * mu_push_command ( mu_Context * ctx , int type , int size )
```

============================================================================ * commandlist *============================================================================

**Native result:** `mu_Command *`.

**Call shape:**

```lm2
ui\microui\mu_push_command(ctx := input_ctx; type := input_type; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.c:423](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.c#L423) · [microui.h:247](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L247)


<a id="method-capi_7665d6b05cc96eb8"></a>
## `mu_push_id`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `size` | `int` | Parameter of the source C declaration. |

```c
void mu_push_id ( mu_Context * ctx , const void * data , int size )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_push_id(ctx := input_ctx; data := input_data; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:225](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L225)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6601e60ce9e2b712"></a>
## `mu_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |

```c
mu_Rect mu_rect ( int x , int y , int w , int h )
```

**Native result:** `mu_Rect`.

**Call shape:**

```lm2
ui\microui\mu_rect(x := input_x; y := input_y; w := input_w; h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:217](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L217)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_237fcdcb8275707e"></a>
## `mu_set_clip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `rect` | `mu_Rect` | Parameter of the source C declaration. |

```c
void mu_set_clip ( mu_Context * ctx , mu_Rect rect )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_set_clip(ctx := input_ctx; rect := input_rect)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:249](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L249)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_df77cc2472027e23"></a>
## `mu_set_focus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `id` | `mu_Id` | Parameter of the source C declaration. |

```c
void mu_set_focus ( mu_Context * ctx , mu_Id id )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_set_focus(ctx := input_ctx; id := input_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:223](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L223)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f31ff2ffb4c9cfce"></a>
## `mu_slider_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `value` | `mu_Real *` | Parameter of the source C declaration. |
| `low` | `mu_Real` | Parameter of the source C declaration. |
| `high` | `mu_Real` | Parameter of the source C declaration. |
| `step` | `mu_Real` | Parameter of the source C declaration. |
| `fmt` | `const char *` | Parameter of the source C declaration. |
| `opt` | `int` | Parameter of the source C declaration. |

```c
int mu_slider_ex ( mu_Context * ctx , mu_Real * value , mu_Real low , mu_Real high , mu_Real step , const char * fmt , int opt )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\microui\mu_slider_ex(ctx := input_ctx; value := input_value; low := input_low; high := input_high; step := input_step; fmt := input_fmt; opt := input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:283](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L283)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e5782e156d4eac67"></a>
## `mu_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `text` | `const char *` | Parameter of the source C declaration. |

```c
void mu_text ( mu_Context * ctx , const char * text )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_text(ctx := input_ctx; text := input_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:277](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L277)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e01993f4208da50f"></a>
## `mu_textbox_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `buf` | `char *` | Parameter of the source C declaration. |
| `bufsz` | `int` | Parameter of the source C declaration. |
| `opt` | `int` | Parameter of the source C declaration. |

```c
int mu_textbox_ex ( mu_Context * ctx , char * buf , int bufsz , int opt )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\microui\mu_textbox_ex(ctx := input_ctx; buf := input_buf; bufsz := input_bufsz; opt := input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:282](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L282)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0a03f7d932efd4b6"></a>
## `mu_textbox_raw`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `buf` | `char *` | Parameter of the source C declaration. |
| `bufsz` | `int` | Parameter of the source C declaration. |
| `id` | `mu_Id` | Parameter of the source C declaration. |
| `r` | `mu_Rect` | Parameter of the source C declaration. |
| `opt` | `int` | Parameter of the source C declaration. |

```c
int mu_textbox_raw ( mu_Context * ctx , char * buf , int bufsz , mu_Id id , mu_Rect r , int opt )
```

**Native result:** `int`.

**Call shape:**

```lm2
ui\microui\mu_textbox_raw(ctx := input_ctx; buf := input_buf; bufsz := input_bufsz; id := input_id; r := input_r; opt := input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:281](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L281)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d89900f84e1126cc"></a>
## `mu_update_control`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mu_Context *` | Parameter of the source C declaration. |
| `id` | `mu_Id` | Parameter of the source C declaration. |
| `rect` | `mu_Rect` | Parameter of the source C declaration. |
| `opt` | `int` | Parameter of the source C declaration. |

```c
void mu_update_control ( mu_Context * ctx , mu_Id id , mu_Rect rect , int opt )
```

**Native result:** `void`.

**Call shape:**

```lm2
ui\microui\mu_update_control(ctx := input_ctx; id := input_id; rect := input_rect; opt := input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:266](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L266)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1b7eb576f0330764"></a>
## `mu_vec2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |

```c
mu_Vec2 mu_vec2 ( int x , int y )
```

**Native result:** `mu_Vec2`.

**Call shape:**

```lm2
ui\microui\mu_vec2(x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [microui.h:216](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L216)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
