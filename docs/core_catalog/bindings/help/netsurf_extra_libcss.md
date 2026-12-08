# netsurf_extra:libcss — method reference

Pinned source version: `0.9.2`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_315cb96c839b6e83"></a>
## `css_add_fixed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const_css_fixed` | Left fixed-point operand of the addition. † |
| `y` | `const_css_fixed` | Right fixed-point operand of the addition. † |

**LMX result type:** `css_fixed`.

```c
static inline css_fixed css_add_fixed ( const css_fixed x , const css_fixed y )
```

**Native result:** `css_fixed`.

**Call shape [`css_add_fixed`](../document.lm2#L24371):**

```lm2
document\css\libcss\css_add_fixed(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fpmath.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-29)

Source: [fpmath.h:29](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L29)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_c9b9ba8bac8023fa"></a>
## `css_computed_align_content`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_align_content ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_align_content`](../document.lm2#L25719):**

```lm2
document\css\libcss\css_computed_align_content(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1200)

Source: [computed.h:496](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L496)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_align_content](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L496)


<a id="method-capi_a8fde3542ff7b2c5"></a>
## `css_computed_align_items`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_align_items ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_align_items`](../document.lm2#L25724):**

```lm2
document\css\libcss\css_computed_align_items(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1205)

Source: [computed.h:499](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L499)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_align_items](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L499)


<a id="method-capi_c6be7d348fd6cbec"></a>
## `css_computed_align_self`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_align_self ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_align_self`](../document.lm2#L25729):**

```lm2
document\css\libcss\css_computed_align_self(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1210)

Source: [computed.h:502](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L502)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_align_self](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L502)


<a id="method-capi_ff8701bf1d5f9499"></a>
## `css_computed_background_attachment`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_background_attachment ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_background_attachment`](../document.lm2#L25734):**

```lm2
document\css\libcss\css_computed_background_attachment(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-724)

Source: [computed.h:262](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L262)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_background_attachment](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L262)


<a id="method-capi_5f8197c9547d4fe0"></a>
## `css_computed_background_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `color` | `@css_color` | Receives the computed CSS background-color colour value. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_background_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_background_color`](../document.lm2#L24802):**

```lm2
document\css\libcss\css_computed_background_color(input_style input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-688)

Source: [computed.h:238](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L238)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_background_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L238)


<a id="method-capi_1d46a1f8f2615577"></a>
## `css_computed_background_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `url` | `@@lwc_string` | Receives the image URL stored in the computed CSS property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_background_image ( const css_computed_style * style , lwc_string * * url )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_background_image`](../document.lm2#L25279):**

```lm2
document\css\libcss\css_computed_background_image(input_style input_url)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-448)

Source: [computed.h:179](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L179)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_background_image](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L179)


<a id="method-capi_0c042d9d479727f9"></a>
## `css_computed_background_position`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `hlength` | `@css_fixed` | Receives the horizontal numeric component of computed CSS background-position; its unit is returned separately. † |
| `hunit` | `@css_unit` | Receives the CSS unit associated with the returned background-position dimension. † |
| `vlength` | `@css_fixed` | Receives the vertical numeric component of computed CSS background-position; its unit is returned separately. † |
| `vunit` | `@css_unit` | Receives the CSS unit associated with the returned background-position dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_background_position ( const css_computed_style * style , css_fixed * hlength , css_unit * hunit , css_fixed * vlength , css_unit * vunit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_background_position`](../document.lm2#L25172):**

```lm2
document\css\libcss\css_computed_background_position(input_style input_hlength input_hunit input_vlength input_vunit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-965)

Source: [computed.h:380](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L380)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_background_position](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L380)


<a id="method-capi_6f14260b77dd80e3"></a>
## `css_computed_background_repeat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_background_repeat ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_background_repeat`](../document.lm2#L25739):**

```lm2
document\css\libcss\css_computed_background_repeat(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-882)

Source: [computed.h:327](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L327)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_background_repeat](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L327)


<a id="method-capi_b268fa4c85a36298"></a>
## `css_computed_border_bottom_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `color` | `@css_color` | Receives the computed CSS border-bottom-color colour value. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_bottom_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_bottom_color`](../document.lm2#L24808):**

```lm2
document\css\libcss\css_computed_border_bottom_color(input_style input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-659)

Source: [computed.h:219](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L219)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_bottom_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L219)


<a id="method-capi_ff7c95481ed2e994"></a>
## `css_computed_border_bottom_style`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_bottom_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_bottom_style`](../document.lm2#L25744):**

```lm2
document\css\libcss\css_computed_border_bottom_style(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1123)

Source: [computed.h:449](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L449)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_bottom_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L449)


<a id="method-capi_3d86e28379dbba51"></a>
## `css_computed_border_bottom_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS border-bottom-width; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned border-bottom-width dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_bottom_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_bottom_width`](../document.lm2#L24921):**

```lm2
document\css\libcss\css_computed_border_bottom_width(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-436)

Source: [computed.h:171](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L171)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_bottom_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L171)


<a id="method-capi_f1ab169b2c491612"></a>
## `css_computed_border_collapse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_collapse ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_collapse`](../document.lm2#L25749):**

```lm2
document\css\libcss\css_computed_border_collapse(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-729)

Source: [computed.h:265](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L265)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_collapse](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L265)


<a id="method-capi_bd9814eeea6c655a"></a>
## `css_computed_border_left_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `color` | `@css_color` | Receives the computed CSS border-left-color colour value. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_left_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_left_color`](../document.lm2#L24814):**

```lm2
document\css\libcss\css_computed_border_left_color(input_style input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-665)

Source: [computed.h:223](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L223)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_left_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L223)


<a id="method-capi_7c4b48a30bf906b8"></a>
## `css_computed_border_left_style`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_left_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_left_style`](../document.lm2#L25754):**

```lm2
document\css\libcss\css_computed_border_left_style(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1128)

Source: [computed.h:452](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L452)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_left_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L452)


<a id="method-capi_7686248e1008f84b"></a>
## `css_computed_border_left_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS border-left-width; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned border-left-width dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_left_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_left_width`](../document.lm2#L24928):**

```lm2
document\css\libcss\css_computed_border_left_width(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-442)

Source: [computed.h:175](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L175)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_left_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L175)


<a id="method-capi_3de720b500d46295"></a>
## `css_computed_border_right_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `color` | `@css_color` | Receives the computed CSS border-right-color colour value. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_right_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_right_color`](../document.lm2#L24820):**

```lm2
document\css\libcss\css_computed_border_right_color(input_style input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-653)

Source: [computed.h:215](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L215)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_right_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L215)


<a id="method-capi_e5a624529e0d35da"></a>
## `css_computed_border_right_style`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_right_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_right_style`](../document.lm2#L25759):**

```lm2
document\css\libcss\css_computed_border_right_style(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1118)

Source: [computed.h:446](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L446)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_right_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L446)


<a id="method-capi_87179eb7351cd6b1"></a>
## `css_computed_border_right_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS border-right-width; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned border-right-width dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_right_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_right_width`](../document.lm2#L24935):**

```lm2
document\css\libcss\css_computed_border_right_width(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-430)

Source: [computed.h:167](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L167)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_right_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L167)


<a id="method-capi_8614575738748f5b"></a>
## `css_computed_border_spacing`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `hlength` | `@css_fixed` | Receives the horizontal numeric component of computed CSS border-spacing; its unit is returned separately. † |
| `hunit` | `@css_unit` | Receives the CSS unit associated with the returned border-spacing dimension. † |
| `vlength` | `@css_fixed` | Receives the vertical numeric component of computed CSS border-spacing; its unit is returned separately. † |
| `vunit` | `@css_unit` | Receives the CSS unit associated with the returned border-spacing dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_spacing ( const css_computed_style * style , css_fixed * hlength , css_unit * hunit , css_fixed * vlength , css_unit * vunit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_spacing`](../document.lm2#L25181):**

```lm2
document\css\libcss\css_computed_border_spacing(input_style input_hlength input_hunit input_vlength input_vunit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-364)

Source: [computed.h:126](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L126)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_spacing](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L126)


<a id="method-capi_907c27bafcd5e22a"></a>
## `css_computed_border_top_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `color` | `@css_color` | Receives the computed CSS border-top-color colour value. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_top_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_top_color`](../document.lm2#L24826):**

```lm2
document\css\libcss\css_computed_border_top_color(input_style input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-647)

Source: [computed.h:211](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L211)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_top_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L211)


<a id="method-capi_fb978c63ada390a3"></a>
## `css_computed_border_top_style`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_top_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_top_style`](../document.lm2#L25764):**

```lm2
document\css\libcss\css_computed_border_top_style(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1113)

Source: [computed.h:443](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L443)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_top_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L443)


<a id="method-capi_d9c0a2fd9a8f56e2"></a>
## `css_computed_border_top_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS border-top-width; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned border-top-width dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_top_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_top_width`](../document.lm2#L24942):**

```lm2
document\css\libcss\css_computed_border_top_width(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-424)

Source: [computed.h:163](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L163)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_border_top_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L163)


<a id="method-capi_4b8122c60dbd7531"></a>
## `css_computed_bottom`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS bottom; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned bottom dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_bottom ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_bottom`](../document.lm2#L24949):**

```lm2
document\css\libcss\css_computed_bottom(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-560)

Source: [computed.h:203](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L203)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_bottom](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L203)


<a id="method-capi_3ba6ba5a12f344b9"></a>
## `css_computed_box_sizing`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_box_sizing ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_box_sizing`](../document.lm2#L25769):**

```lm2
document\css\libcss\css_computed_box_sizing(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-671)

Source: [computed.h:227](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L227)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_box_sizing](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L227)


<a id="method-capi_939a37f458ac393b"></a>
## `css_computed_break_after`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_break_after ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_break_after`](../document.lm2#L25774):**

```lm2
document\css\libcss\css_computed_break_after(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-972)

Source: [computed.h:385](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L385)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_break_after](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L385)


<a id="method-capi_e3a8cdddc8394cea"></a>
## `css_computed_break_before`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_break_before ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_break_before`](../document.lm2#L25779):**

```lm2
document\css\libcss\css_computed_break_before(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-977)

Source: [computed.h:388](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L388)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_break_before](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L388)


<a id="method-capi_b7198fe807ac25b6"></a>
## `css_computed_break_inside`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_break_inside ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_break_inside`](../document.lm2#L25784):**

```lm2
document\css\libcss\css_computed_break_inside(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-982)

Source: [computed.h:391](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L391)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_break_inside](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L391)


<a id="method-capi_2626f68cec4561a0"></a>
## `css_computed_caption_side`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_caption_side ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_caption_side`](../document.lm2#L25789):**

```lm2
document\css\libcss\css_computed_caption_side(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-734)

Source: [computed.h:268](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L268)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_caption_side](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L268)


<a id="method-capi_bcdcad5b71b006f5"></a>
## `css_computed_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_clear ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_clear`](../document.lm2#L25794):**

```lm2
document\css\libcss\css_computed_clear(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-887)

Source: [computed.h:330](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L330)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_clear](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L330)


<a id="method-capi_45910c35c48ad55a"></a>
## `css_computed_clip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `rect` | `@css_computed_clip_rect` | Receives the clipping rectangle sides, units and automatic-side flags. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_clip ( const css_computed_style * style , css_computed_clip_rect * rect )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_clip`](../document.lm2#L24856):**

```lm2
document\css\libcss\css_computed_clip(input_style input_rect)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-400)

Source: [computed.h:147](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L147)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_clip](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L147)


<a id="method-capi_077db7f2875e6d82"></a>
## `css_computed_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `color` | `@css_color` | Receives the computed CSS color colour value. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_color`](../document.lm2#L24832):**

```lm2
document\css\libcss\css_computed_color(input_style input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-454)

Source: [computed.h:183](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L183)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L183)


<a id="method-capi_555951df40efa7cf"></a>
## `css_computed_column_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `column_count` | `@int32_t` | Receives the numeric value of the computed CSS column-count property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_column_count ( const css_computed_style * style , int32_t * column_count )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_column_count`](../document.lm2#L25193):**

```lm2
document\css\libcss\css_computed_column_count(input_style input_column_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-987)

Source: [computed.h:394](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L394)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_column_count](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L394)


<a id="method-capi_7925b92ceb40ab97"></a>
## `css_computed_column_fill`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_column_fill ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_column_fill`](../document.lm2#L25799):**

```lm2
document\css\libcss\css_computed_column_fill(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-993)

Source: [computed.h:398](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L398)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_column_fill](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L398)


<a id="method-capi_39044cf8c064c97d"></a>
## `css_computed_column_gap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS column-gap; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned column-gap dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_column_gap ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_column_gap`](../document.lm2#L24956):**

```lm2
document\css\libcss\css_computed_column_gap(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-998)

Source: [computed.h:401](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L401)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_column_gap](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L401)


<a id="method-capi_37b6a1339cb0672d"></a>
## `css_computed_column_rule_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `color` | `@css_color` | Receives the computed CSS column-rule-color colour value. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_column_rule_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_column_rule_color`](../document.lm2#L24838):**

```lm2
document\css\libcss\css_computed_column_rule_color(input_style input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1010)

Source: [computed.h:405](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L405)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_column_rule_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L405)


<a id="method-capi_cf069582bf9726bf"></a>
## `css_computed_column_rule_style`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_column_rule_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_column_rule_style`](../document.lm2#L25804):**

```lm2
document\css\libcss\css_computed_column_rule_style(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1022)

Source: [computed.h:409](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L409)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_column_rule_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L409)


<a id="method-capi_51bbe120cad17832"></a>
## `css_computed_column_rule_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS column-rule-width; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned column-rule-width dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_column_rule_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_column_rule_width`](../document.lm2#L24963):**

```lm2
document\css\libcss\css_computed_column_rule_width(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1027)

Source: [computed.h:412](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L412)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_column_rule_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L412)


<a id="method-capi_929e9fa2233bf63e"></a>
## `css_computed_column_span`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_column_span ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_column_span`](../document.lm2#L25809):**

```lm2
document\css\libcss\css_computed_column_span(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1041)

Source: [computed.h:416](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L416)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_column_span](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L416)


<a id="method-capi_bd4f832aa4197d4c"></a>
## `css_computed_column_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS column-width; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned column-width dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_column_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_column_width`](../document.lm2#L24970):**

```lm2
document\css\libcss\css_computed_column_width(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1046)

Source: [computed.h:419](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L419)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_column_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L419)


<a id="method-capi_a11fe91bde69df2b"></a>
## `css_computed_content`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `content` | `@@const_css_computed_content_item` | Receives the computed generated-content item list, such as strings, images and counters. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_content ( const css_computed_style * style , const css_computed_content_item * * content )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_content`](../document.lm2#L25249):**

```lm2
document\css\libcss\css_computed_content(input_style input_content)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-406)

Source: [computed.h:151](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L151)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_content](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L151)


<a id="method-capi_3949bd2169abdc6a"></a>
## `css_computed_counter_increment`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `counters` | `@@const_css_computed_counter` | Receives the counter names and numeric adjustments/resets of the computed CSS counter property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_counter_increment ( const css_computed_style * style , const css_computed_counter * * counters )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_counter_increment`](../document.lm2#L25261):**

```lm2
document\css\libcss\css_computed_counter_increment(input_style input_counters)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-382)

Source: [computed.h:135](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L135)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_counter_increment](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L135)


<a id="method-capi_e473c445e6b32615"></a>
## `css_computed_counter_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `counters` | `@@const_css_computed_counter` | Receives the counter names and numeric adjustments/resets of the computed CSS counter property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_counter_reset ( const css_computed_style * style , const css_computed_counter * * counters )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_counter_reset`](../document.lm2#L25267):**

```lm2
document\css\libcss\css_computed_counter_reset(input_style input_counters)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-388)

Source: [computed.h:139](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L139)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_counter_reset](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L139)


<a id="method-capi_1555b9cfa5e0d0bc"></a>
## `css_computed_cursor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `urls` | `@@@lwc_string` | Receives the cursor-image URL list from the computed CSS cursor property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_cursor ( const css_computed_style * style , lwc_string * * * urls )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_cursor`](../document.lm2#L25319):**

```lm2
document\css\libcss\css_computed_cursor(input_style input_urls)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-394)

Source: [computed.h:143](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L143)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_cursor](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L143)


<a id="method-capi_f0c2dc39f3745dc3"></a>
## `css_computed_direction`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_direction ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_direction`](../document.lm2#L25814):**

```lm2
document\css\libcss\css_computed_direction(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-739)

Source: [computed.h:271](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L271)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_direction](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L271)


<a id="method-capi_f2e12e301a92e3fd"></a>
## `css_computed_display`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `root` | `native_bool` | Whether the queried element is the document root, affecting computed display fix-up. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_display ( const css_computed_style * style , bool root )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_display`](../document.lm2#L24734):**

```lm2
document\css\libcss\css_computed_display(input_style input_root)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1052)

Source: [computed.h:427](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L427)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_display](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L427)


<a id="method-capi_2d28df76be62e36d"></a>
## `css_computed_display_static`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_display_static ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_display_static`](../document.lm2#L25819):**

```lm2
document\css\libcss\css_computed_display_static(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1092)

Source: [computed.h:430](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L430)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_display_static](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L430)


<a id="method-capi_b4efa8165fab9328"></a>
## `css_computed_empty_cells`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_empty_cells ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_empty_cells`](../document.lm2#L25824):**

```lm2
document\css\libcss\css_computed_empty_cells(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-821)

Source: [computed.h:307](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L307)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_empty_cells](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L307)


<a id="method-capi_706627dc2811a6e4"></a>
## `css_computed_fill_opacity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `fill_opacity` | `@css_fixed` | Receives the numeric value of the computed CSS fill-opacity property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_fill_opacity ( const css_computed_style * style , css_fixed * fill_opacity )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_fill_opacity`](../document.lm2#L24868):**

```lm2
document\css\libcss\css_computed_fill_opacity(input_style input_fill_opacity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-937)

Source: [computed.h:362](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L362)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_fill_opacity](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L362)


<a id="method-capi_0a51c432d9732be4"></a>
## `css_computed_flex_basis`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS flex-basis; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned flex-basis dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_flex_basis ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_flex_basis`](../document.lm2#L24977):**

```lm2
document\css\libcss\css_computed_flex_basis(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1215)

Source: [computed.h:505](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L505)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_flex_basis](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L505)


<a id="method-capi_ec9c11a060b2f9f7"></a>
## `css_computed_flex_direction`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_flex_direction ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_flex_direction`](../document.lm2#L25829):**

```lm2
document\css\libcss\css_computed_flex_direction(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1221)

Source: [computed.h:510](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L510)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_flex_direction](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L510)


<a id="method-capi_6b451636e7a028d7"></a>
## `css_computed_flex_grow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `number` | `@css_fixed` | Receives the numeric value of the computed CSS flex-grow property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_flex_grow ( const css_computed_style * style , css_fixed * number )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_flex_grow`](../document.lm2#L24879):**

```lm2
document\css\libcss\css_computed_flex_grow(input_style input_number)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1226)

Source: [computed.h:513](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L513)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_flex_grow](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L513)


<a id="method-capi_d88d157253acfde2"></a>
## `css_computed_flex_shrink`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `number` | `@css_fixed` | Receives the numeric value of the computed CSS flex-shrink property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_flex_shrink ( const css_computed_style * style , css_fixed * number )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_flex_shrink`](../document.lm2#L24885):**

```lm2
document\css\libcss\css_computed_flex_shrink(input_style input_number)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1232)

Source: [computed.h:517](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L517)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_flex_shrink](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L517)


<a id="method-capi_180e044cf9db5661"></a>
## `css_computed_flex_wrap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_flex_wrap ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_flex_wrap`](../document.lm2#L25834):**

```lm2
document\css\libcss\css_computed_flex_wrap(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1238)

Source: [computed.h:521](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L521)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_flex_wrap](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L521)


<a id="method-capi_2f2045241c1ad7c0"></a>
## `css_computed_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_float ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_float`](../document.lm2#L25839):**

```lm2
document\css\libcss\css_computed_float(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-826)

Source: [computed.h:310](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L310)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_float](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L310)


<a id="method-capi_8fbe70a866e2a503"></a>
## `css_computed_font_family`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `names` | `@@@lwc_string` | Receives the ordered font-family names from the computed CSS font-family property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_font_family ( const css_computed_style * style , lwc_string * * * names )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_font_family`](../document.lm2#L25297):**

```lm2
document\css\libcss\css_computed_font_family(input_style input_names)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1107)

Source: [computed.h:439](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L439)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_font_family](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L439)


<a id="method-capi_e0ecc82770deb999"></a>
## `css_computed_font_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS font-size; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned font-size dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_font_size ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_font_size`](../document.lm2#L24984):**

```lm2
document\css\libcss\css_computed_font_size(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-418)

Source: [computed.h:159](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L159)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_font_size](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L159)


<a id="method-capi_d5f03bac5f2ed943"></a>
## `css_computed_font_style`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_font_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_font_style`](../document.lm2#L25844):**

```lm2
document\css\libcss\css_computed_font_style(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-839)

Source: [computed.h:316](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L316)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_font_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L316)


<a id="method-capi_ed42d0741c6d2334"></a>
## `css_computed_font_variant`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_font_variant ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_font_variant`](../document.lm2#L25849):**

```lm2
document\css\libcss\css_computed_font_variant(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1097)

Source: [computed.h:433](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L433)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_font_variant](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L433)


<a id="method-capi_cfd99f8008d17782"></a>
## `css_computed_font_weight`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_font_weight ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_font_weight`](../document.lm2#L25854):**

```lm2
document\css\libcss\css_computed_font_weight(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1133)

Source: [computed.h:455](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L455)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_font_weight](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L455)


<a id="method-capi_e25444f6455746ef"></a>
## `css_computed_format_list_style`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | [in] The computed style to use for formatting |
| `value` | `int` | [in] The value to format |
| `buffer` | `@char` | [out] The buffer to recive the formatted result |
| `buffer_length` | `size_t` | [in] The length of the buffer |
| `format_length` | `@size_t` | [out] The complete length of the formatted result which may exceed buffer_length in which case the buffer data will not be complete. |

**LMX result type:** `css_error`.

```c
css_error css_computed_format_list_style ( const css_computed_style * style , int value , char * buffer , size_t buffer_length , size_t * format_length )
```

Format a value into a text string controled by a list style

exported interface defined in select.h

**Result:** CSS_OK on success and the buffer and format_length updated

**Call shape [`css_computed_format_list_style`](../document.lm2#L24722):**

```lm2
document\css\libcss\css_computed_format_list_style(input_style input_value input_buffer input_buffer_length input_format_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [format_list_style.c:1192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fformat_list_style.c&lang=en#line-1192)

Source: [format_list_style.c:1191](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/format_list_style.c#L1191) · [computed.h:92](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L92) · [computed.h:104](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L104)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_format_list_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L104)


<a id="method-capi_2d601333ca5cdb21"></a>
## `css_computed_height`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS height; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned height dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_height`](../document.lm2#L24991):**

```lm2
document\css\libcss\css_computed_height(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-676)

Source: [computed.h:230](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L230)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_height](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L230)


<a id="method-capi_b34dc0eb3875bba6"></a>
## `css_computed_justify_content`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_justify_content ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_justify_content`](../document.lm2#L25859):**

```lm2
document\css\libcss\css_computed_justify_content(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1243)

Source: [computed.h:524](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L524)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_justify_content](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L524)


<a id="method-capi_0e15381201183947"></a>
## `css_computed_left`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS left; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned left dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_left ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_left`](../document.lm2#L24998):**

```lm2
document\css\libcss\css_computed_left(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-598)

Source: [computed.h:207](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L207)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_left](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L207)


<a id="method-capi_978188605ba42988"></a>
## `css_computed_letter_spacing`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS letter-spacing; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned letter-spacing dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_letter_spacing ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

*************************************************************************** Property accessors * ****************************************************************************

**Native result:** `uint8_t`.

**Call shape [`css_computed_letter_spacing`](../document.lm2#L25007):**

```lm2
document\css\libcss\css_computed_letter_spacing(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-339)

Source: [computed.c:334](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/computed.c#L334) · [computed.h:111](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L111) · [computed.h:115](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L115) · [computed.c:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcss/src/select/computed.c#L334) · [computed.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcss/include/libcss/computed.h#L111)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_letter_spacing](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L115)


<a id="method-capi_d4c1d50bbda43084"></a>
## `css_computed_line_height`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS line-height; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned line-height dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_line_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_line_height`](../document.lm2#L25014):**

```lm2
document\css\libcss\css_computed_line_height(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-682)

Source: [computed.h:234](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L234)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_line_height](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L234)


<a id="method-capi_7b19aecef074f4ec"></a>
## `css_computed_list_style_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `url` | `@@lwc_string` | Receives the image URL stored in the computed CSS property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_list_style_image ( const css_computed_style * style , lwc_string * * url )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_list_style_image`](../document.lm2#L25285):**

```lm2
document\css\libcss\css_computed_list_style_image(input_style input_url)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-460)

Source: [computed.h:187](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L187)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_list_style_image](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L187)


<a id="method-capi_3feeb693ea11d685"></a>
## `css_computed_list_style_position`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_list_style_position ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_list_style_position`](../document.lm2#L25864):**

```lm2
document\css\libcss\css_computed_list_style_position(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1163)

Source: [computed.h:473](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L473)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_list_style_position](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L473)


<a id="method-capi_5acda1e1e09c6338"></a>
## `css_computed_list_style_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_list_style_type ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_list_style_type`](../document.lm2#L25869):**

```lm2
document\css\libcss\css_computed_list_style_type(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1138)

Source: [computed.h:458](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L458)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_list_style_type](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L458)


<a id="method-capi_d850f76876251c6f"></a>
## `css_computed_margin_bottom`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS margin-bottom; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned margin-bottom dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_margin_bottom ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_margin_bottom`](../document.lm2#L25021):**

```lm2
document\css\libcss\css_computed_margin_bottom(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-712)

Source: [computed.h:254](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L254)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_margin_bottom](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L254)


<a id="method-capi_11bf1fa480f71350"></a>
## `css_computed_margin_left`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS margin-left; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned margin-left dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_margin_left ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_margin_left`](../document.lm2#L25028):**

```lm2
document\css\libcss\css_computed_margin_left(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-718)

Source: [computed.h:258](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L258)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_margin_left](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L258)


<a id="method-capi_427ee470c36d7a2b"></a>
## `css_computed_margin_right`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS margin-right; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned margin-right dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_margin_right ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_margin_right`](../document.lm2#L25035):**

```lm2
document\css\libcss\css_computed_margin_right(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-706)

Source: [computed.h:250](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L250)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_margin_right](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L250)


<a id="method-capi_d80a55932e4195f6"></a>
## `css_computed_margin_top`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS margin-top; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned margin-top dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_margin_top ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_margin_top`](../document.lm2#L25042):**

```lm2
document\css\libcss\css_computed_margin_top(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-700)

Source: [computed.h:246](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L246)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_margin_top](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L246)


<a id="method-capi_251e5b2d31c3aa2d"></a>
## `css_computed_max_height`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS max-height; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned max-height dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_max_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_max_height`](../document.lm2#L25049):**

```lm2
document\css\libcss\css_computed_max_height(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-744)

Source: [computed.h:274](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L274)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_max_height](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L274)


<a id="method-capi_21467ef9da445572"></a>
## `css_computed_max_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS max-width; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned max-width dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_max_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_max_width`](../document.lm2#L25056):**

```lm2
document\css\libcss\css_computed_max_width(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-750)

Source: [computed.h:278](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L278)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_max_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L278)


<a id="method-capi_86b67ba2c7176de2"></a>
## `css_computed_min_height`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS min-height; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned min-height dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_min_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_min_height`](../document.lm2#L25063):**

```lm2
document\css\libcss\css_computed_min_height(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-844)

Source: [computed.h:319](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L319)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_min_height](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L319)


<a id="method-capi_56d680a3572bfb45"></a>
## `css_computed_min_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS min-width; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned min-width dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_min_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_min_width`](../document.lm2#L25070):**

```lm2
document\css\libcss\css_computed_min_width(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-863)

Source: [computed.h:323](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L323)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_min_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L323)


<a id="method-capi_73b45efb3af53c48"></a>
## `css_computed_opacity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `opacity` | `@css_fixed` | Receives the numeric value of the computed CSS opacity property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_opacity ( const css_computed_style * style , css_fixed * opacity )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_opacity`](../document.lm2#L24896):**

```lm2
document\css\libcss\css_computed_opacity(input_style input_opacity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-931)

Source: [computed.h:358](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L358)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_opacity](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L358)


<a id="method-capi_2149a281cbf7803f"></a>
## `css_computed_order`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `order` | `@int32_t` | Receives the numeric value of the computed CSS order property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_order ( const css_computed_style * style , int32_t * order )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_order`](../document.lm2#L25204):**

```lm2
document\css\libcss\css_computed_order(input_style input_order)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1248)

Source: [computed.h:527](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L527)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_order](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L527)


<a id="method-capi_d524ffb05f9a8af6"></a>
## `css_computed_orphans`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `orphans` | `@int32_t` | Receives the numeric value of the computed CSS orphans property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_orphans ( const css_computed_style * style , int32_t * orphans )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_orphans`](../document.lm2#L25215):**

```lm2
document\css\libcss\css_computed_orphans(input_style input_orphans)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1188)

Source: [computed.h:488](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L488)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_orphans](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L488)


<a id="method-capi_03bd466568cbad08"></a>
## `css_computed_outline_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `color` | `@css_color` | Receives the computed CSS outline-color colour value. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_outline_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_outline_color`](../document.lm2#L24844):**

```lm2
document\css\libcss\css_computed_outline_color(input_style input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-345)

Source: [computed.h:119](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L119)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_outline_color](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L119)


<a id="method-capi_f4337afff33c482a"></a>
## `css_computed_outline_style`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_outline_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_outline_style`](../document.lm2#L25874):**

```lm2
document\css\libcss\css_computed_outline_style(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1143)

Source: [computed.h:461](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L461)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_outline_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L461)


<a id="method-capi_51fa364151477df3"></a>
## `css_computed_outline_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS outline-width; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned outline-width dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_outline_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_outline_width`](../document.lm2#L25077):**

```lm2
document\css\libcss\css_computed_outline_width(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-351)

Source: [computed.h:122](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L122)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_outline_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L122)


<a id="method-capi_14a1395eb7095fc1"></a>
## `css_computed_overflow_x`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_overflow_x ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_overflow_x`](../document.lm2#L25879):**

```lm2
document\css\libcss\css_computed_overflow_x(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-916)

Source: [computed.h:349](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L349)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_overflow_x](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L349)


<a id="method-capi_4d00ac3da1001fdf"></a>
## `css_computed_overflow_y`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_overflow_y ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_overflow_y`](../document.lm2#L25884):**

```lm2
document\css\libcss\css_computed_overflow_y(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-921)

Source: [computed.h:352](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L352)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_overflow_y](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L352)


<a id="method-capi_ea28883186608fb6"></a>
## `css_computed_padding_bottom`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS padding-bottom; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned padding-bottom dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_padding_bottom ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_padding_bottom`](../document.lm2#L25084):**

```lm2
document\css\libcss\css_computed_padding_bottom(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-904)

Source: [computed.h:341](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L341)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_padding_bottom](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L341)


<a id="method-capi_157eff0bf3c8a666"></a>
## `css_computed_padding_left`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS padding-left; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned padding-left dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_padding_left ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_padding_left`](../document.lm2#L25091):**

```lm2
document\css\libcss\css_computed_padding_left(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-910)

Source: [computed.h:345](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L345)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_padding_left](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L345)


<a id="method-capi_a47d359787ba5b78"></a>
## `css_computed_padding_right`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS padding-right; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned padding-right dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_padding_right ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_padding_right`](../document.lm2#L25098):**

```lm2
document\css\libcss\css_computed_padding_right(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-898)

Source: [computed.h:337](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L337)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_padding_right](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L337)


<a id="method-capi_5b0c98a5cfe15718"></a>
## `css_computed_padding_top`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS padding-top; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned padding-top dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_padding_top ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_padding_top`](../document.lm2#L25105):**

```lm2
document\css\libcss\css_computed_padding_top(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-892)

Source: [computed.h:333](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L333)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_padding_top](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L333)


<a id="method-capi_e373f21ebf9cd16c"></a>
## `css_computed_page_break_after`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_page_break_after ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_page_break_after`](../document.lm2#L25889):**

```lm2
document\css\libcss\css_computed_page_break_after(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1173)

Source: [computed.h:479](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L479)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_page_break_after](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L479)


<a id="method-capi_daecb92acb9cc04b"></a>
## `css_computed_page_break_before`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_page_break_before ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_page_break_before`](../document.lm2#L25894):**

```lm2
document\css\libcss\css_computed_page_break_before(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1178)

Source: [computed.h:482](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L482)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_page_break_before](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L482)


<a id="method-capi_85d1ac9ba3169d73"></a>
## `css_computed_page_break_inside`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_page_break_inside ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_page_break_inside`](../document.lm2#L25899):**

```lm2
document\css\libcss\css_computed_page_break_inside(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1183)

Source: [computed.h:485](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L485)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_page_break_inside](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L485)


<a id="method-capi_3608aea2c7af298e"></a>
## `css_computed_position`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_position ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_position`](../document.lm2#L25904):**

```lm2
document\css\libcss\css_computed_position(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-926)

Source: [computed.h:355](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L355)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_position](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L355)


<a id="method-capi_168e069844c55cc9"></a>
## `css_computed_quotes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `quotes` | `@@@lwc_string` | Receives the opening/closing quote-string pairs from the computed CSS quotes property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_quotes ( const css_computed_style * style , lwc_string * * * quotes )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_quotes`](../document.lm2#L25308):**

```lm2
document\css\libcss\css_computed_quotes(input_style input_quotes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-466)

Source: [computed.h:191](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L191)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_quotes](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L191)


<a id="method-capi_0d0092a1c6adbca3"></a>
## `css_computed_right`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS right; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned right dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_right ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_right`](../document.lm2#L25112):**

```lm2
document\css\libcss\css_computed_right(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-511)

Source: [computed.h:199](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L199)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_right](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L199)


<a id="method-capi_77daa26727cc4206"></a>
## `css_computed_row_gap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS row-gap; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned row-gap dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_row_gap ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_row_gap`](../document.lm2#L25119):**

```lm2
document\css\libcss\css_computed_row_gap(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1004)

Source: [computed.h:423](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L423)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_row_gap](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L423)


<a id="method-capi_132ec53bd8cd6762"></a>
## `css_computed_stroke_opacity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `stroke_opacity` | `@css_fixed` | Receives the numeric value of the computed CSS stroke-opacity property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_stroke_opacity ( const css_computed_style * style , css_fixed * stroke_opacity )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_stroke_opacity`](../document.lm2#L24907):**

```lm2
document\css\libcss\css_computed_stroke_opacity(input_style input_stroke_opacity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-943)

Source: [computed.h:366](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L366)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_stroke_opacity](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L366)


<a id="method-capi_3ea89517dc21e917"></a>
## `css_computed_style_compose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parent` | `const_css_computed_style_ptr_restrict` | Parent style |
| `child` | `const_css_computed_style_ptr_restrict` | Child style |
| `unit_ctx` | `@const_css_unit_ctx` | Environment used to resolve CSS units, including viewport dimensions and font-size context. † |
| `result` | `css_computed_style_ptr_ptr_restrict` | Updated to point to new composed style Ownership passed to client. |

**LMX result type:** `css_error`.

```c
css_error css_computed_style_compose ( const css_computed_style * restrict parent , const css_computed_style * restrict child , const css_unit_ctx * unit_ctx , css_computed_style * * restrict result )
```

Compose two computed styles

**Result:** CSS_OK on success, appropriate error otherwise.

pre: `parent` is a fully composed style (thus has no inherited properties)

**Call shape [`css_computed_style_compose`](../document.lm2#L24701):**

```lm2
document\css\libcss\css_computed_style_compose(input_parent input_child input_unit_ctx input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-296)

Source: [computed.c:283](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/computed.c#L283) · [computed.h:82](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L82) · [computed.c:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcss/src/select/computed.c#L283)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_style_compose](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L82)


<a id="method-capi_e1188fc0ff751cdc"></a>
## `css_computed_style_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@css_computed_style` | Style to destroy |

**LMX result type:** `css_error`.

```c
css_error css_computed_style_destroy ( css_computed_style * style )
```

Destroy a computed style

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_computed_style_destroy`](../document.lm2#L25998):**

```lm2
document\css\libcss\css_computed_style_destroy(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-107)

Source: [computed.c:101](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/computed.c#L101) · [computed.h:80](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L80)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_style_destroy](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L80)


<a id="method-capi_441e9ecffe40cfe9"></a>
## `css_computed_table_layout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_table_layout ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_table_layout`](../document.lm2#L25909):**

```lm2
document\css\libcss\css_computed_table_layout(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1148)

Source: [computed.h:464](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L464)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_table_layout](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L464)


<a id="method-capi_89fa87ae5ebce5b1"></a>
## `css_computed_text_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_text_align ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_text_align`](../document.lm2#L25914):**

```lm2
document\css\libcss\css_computed_text_align(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1168)

Source: [computed.h:476](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L476)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_text_align](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L476)


<a id="method-capi_8b6397b6cfb44710"></a>
## `css_computed_text_decoration`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_text_decoration ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_text_decoration`](../document.lm2#L25919):**

```lm2
document\css\libcss\css_computed_text_decoration(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1102)

Source: [computed.h:436](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L436)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_text_decoration](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L436)


<a id="method-capi_16ed1c995a3faf6f"></a>
## `css_computed_text_indent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS text-indent; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned text-indent dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_text_indent ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_text_indent`](../document.lm2#L25126):**

```lm2
document\css\libcss\css_computed_text_indent(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-954)

Source: [computed.h:373](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L373)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_text_indent](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L373)


<a id="method-capi_5b10913bf6b5f5a0"></a>
## `css_computed_text_transform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_text_transform ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_text_transform`](../document.lm2#L25924):**

```lm2
document\css\libcss\css_computed_text_transform(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-949)

Source: [computed.h:370](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L370)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_text_transform](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L370)


<a id="method-capi_853c7b6b9ea19a1f"></a>
## `css_computed_top`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS top; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned top dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_top ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_top`](../document.lm2#L25133):**

```lm2
document\css\libcss\css_computed_top(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-472)

Source: [computed.h:195](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L195)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_top](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L195)


<a id="method-capi_cccaefa3af2bbf9c"></a>
## `css_computed_unicode_bidi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_unicode_bidi ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_unicode_bidi`](../document.lm2#L25929):**

```lm2
document\css\libcss\css_computed_unicode_bidi(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1153)

Source: [computed.h:467](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L467)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_unicode_bidi](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L467)


<a id="method-capi_cc009cefda557394"></a>
## `css_computed_vertical_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS vertical-align; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned vertical-align dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_vertical_align ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_vertical_align`](../document.lm2#L25140):**

```lm2
document\css\libcss\css_computed_vertical_align(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-412)

Source: [computed.h:155](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L155)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_vertical_align](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L155)


<a id="method-capi_98aec801991de0e3"></a>
## `css_computed_visibility`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_visibility ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_visibility`](../document.lm2#L25934):**

```lm2
document\css\libcss\css_computed_visibility(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1158)

Source: [computed.h:470](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L470)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_visibility](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L470)


<a id="method-capi_bc15e74a25dbe04c"></a>
## `css_computed_white_space`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_white_space ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_white_space`](../document.lm2#L25939):**

```lm2
document\css\libcss\css_computed_white_space(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-960)

Source: [computed.h:377](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L377)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_white_space](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L377)


<a id="method-capi_637bcd8095608069"></a>
## `css_computed_widows`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `widows` | `@int32_t` | Receives the numeric value of the computed CSS widows property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_widows ( const css_computed_style * style , int32_t * widows )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_widows`](../document.lm2#L25226):**

```lm2
document\css\libcss\css_computed_widows(input_style input_widows)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:1194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1194)

Source: [computed.h:492](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L492)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_widows](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L492)


<a id="method-capi_596a5dc5062839e0"></a>
## `css_computed_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS width; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned width dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_width`](../document.lm2#L25147):**

```lm2
document\css\libcss\css_computed_width(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-807)

Source: [computed.h:304](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L304)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_width](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L304)


<a id="method-capi_e0caeb8b00940f70"></a>
## `css_computed_width_px`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | [in] A computed style. |
| `unit_ctx` | `@const_css_unit_ctx` | [in] Unit conversion context. |
| `available_px` | `int` | [in] The available width in pixels. |
| `px_out` | `@int` | [out] Returns width in pixels if and only if the call returns CSS_WIDTH_SET. |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_width_px ( const css_computed_style * style , const css_unit_ctx * unit_ctx , int available_px , int * px_out )
```

Get the width property value in device pixels.

**Result:** CSS_WIDTH_SET or CSS_WIDTH_AUTO.

note: If available_px is set to a negative number (invalid) then,
if the computation would have required a valid available
width, it will return CSS_WIDTH_AUTO.

This will resolve `calc()` expressions to used values.

**Call shape [`css_computed_width_px`](../document.lm2#L24790):**

```lm2
document\css\libcss\css_computed_width_px(input_style input_unit_ctx input_available_px input_px_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-756)

Source: [computed.h:282](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L282) · [computed.h:298](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L298)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_width_px](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L298)


<a id="method-capi_45aac5a3de0e3522"></a>
## `css_computed_word_spacing`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS word-spacing; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned word-spacing dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_word_spacing ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_word_spacing`](../document.lm2#L25154):**

```lm2
document\css\libcss\css_computed_word_spacing(input_style input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-371)

Source: [computed.h:131](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L131)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_word_spacing](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L131)


<a id="method-capi_2075d58ced58983f"></a>
## `css_computed_writing_mode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_writing_mode ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_writing_mode`](../document.lm2#L25944):**

```lm2
document\css\libcss\css_computed_writing_mode(input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-377)

Source: [computed.h:313](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L313)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_writing_mode](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L313)


<a id="method-capi_baf343d3301bd45c"></a>
## `css_computed_z_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | Computed CSS style containing resolved property values. † |
| `z_index` | `@int32_t` | Receives the numeric value of the computed CSS z-index property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_z_index ( const css_computed_style * style , int32_t * z_index )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_z_index`](../document.lm2#L25237):**

```lm2
document\css\libcss\css_computed_z_index(input_style input_z_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [computed.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-694)

Source: [computed.h:242](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L242)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_computed_z_index](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/computed.h#L242)


<a id="method-capi_baa366239306685c"></a>
## `css_divide_fixed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const_css_fixed` | Left fixed-point operand of the division. † |
| `y` | `const_css_fixed` | Right fixed-point operand of the division. † |

**LMX result type:** `css_fixed`.

```c
static inline css_fixed css_divide_fixed ( const css_fixed x , const css_fixed y )
```

**Native result:** `css_fixed`.

**Call shape [`css_divide_fixed`](../document.lm2#L24377):**

```lm2
document\css\libcss\css_divide_fixed(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fpmath.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-55)

Source: [fpmath.h:55](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L55)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_2565fef9f27072d1"></a>
## `css_error_to_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `css_error` | The error code to convert |

**LMX result type:** `const_char_ptr`.

```c
const char * css_error_to_string ( css_error error )
```

Convert a libcss error value to a string

Convert a LibCSS error code to a string

**Result:** Pointer to string representation of error, or NULL if unknown.

**Call shape [`css_error_to_string`](../document.lm2#L24541):**

```lm2
document\css\libcss\css_error_to_string(input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [errors.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Futils%2Ferrors.c&lang=en#line-18)

Source: [errors.c:12](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/utils/errors.c#L12) · [errors.h:32](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/errors.h#L32) · [errors.h:33](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/errors.h#L33)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_eb8f485296e358af"></a>
## `css_float_to_fixed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const_float` | Numeric value to convert into the CSS fixed-point representation. † |

**LMX result type:** `css_fixed`.

```c
static inline css_fixed css_float_to_fixed ( const float a )
```

**Native result:** `css_fixed`.

**Call shape [`css_float_to_fixed`](../document.lm2#L24469):**

```lm2
document\css\libcss\css_float_to_fixed(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fpmath.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-94)

Source: [fpmath.h:94](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L94)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_fd7a9b136d1567cb"></a>
## `css_font_face_count_srcs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font_face` | `@const_css_font_face` | The font-face |
| `count` | `@uint32_t` | Pointer to location to receive result |

**LMX result type:** `css_error`.

```c
css_error css_font_face_count_srcs ( const css_font_face * font_face , uint32_t * count )
```

Get the number of potential src locations for a font-face

**Result:** CSS_OK on success,
CSS_BADPARM on bad parameters.

**Call shape [`css_font_face_count_srcs`](../document.lm2#L25347):**

```lm2
document\css\libcss\css_font_face_count_srcs(input_font_face input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [font_face.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-152)

Source: [font_face.c:144](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L144) · [font_face.h:60](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L60)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_724490157bf9407c"></a>
## `css_font_face_font_style`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font_face` | `@const_css_font_face` | Parsed @font-face descriptor carrying family, style, weight and font source information. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_font_face_font_style ( const css_font_face * font_face )
```

Get the style of font for a font-face.

**Result:** The style, as a css_font_style_e

**Call shape [`css_font_face_font_style`](../document.lm2#L25956):**

```lm2
document\css\libcss\css_font_face_font_style(input_font_face)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [font_face.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-128)

Source: [font_face.c:122](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L122) · [font_face.h:72](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L72) · [font_face.c:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcss/src/select/font_face.c#L122)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_da5eb3a56742f09f"></a>
## `css_font_face_font_weight`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font_face` | `@const_css_font_face` | Parsed @font-face descriptor carrying family, style, weight and font source information. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_font_face_font_weight ( const css_font_face * font_face )
```

Get the weight of font for a font-face.

**Result:** The style, as a css_font_weight_e

**Call shape [`css_font_face_font_weight`](../document.lm2#L25963):**

```lm2
document\css\libcss\css_font_face_font_weight(input_font_face)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [font_face.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-139)

Source: [font_face.c:133](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L133) · [font_face.h:73](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L73) · [font_face.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcss/src/select/font_face.c#L133)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_1371fe5a009f8cf8"></a>
## `css_font_face_get_font_family`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font_face` | `@const_css_font_face` | The font-face |
| `font_family` | `@@lwc_string` | Receives the declared @font-face family name. † |

**LMX result type:** `css_error`.

```c
css_error css_font_face_get_font_family ( const css_font_face * font_face , lwc_string * * font_family )
```

Get a font-face's font-family name

**Result:** CSS_OK on success,
CSS_BADPARM on bad parameters.

**Call shape [`css_font_face_get_font_family`](../document.lm2#L25333):**

```lm2
document\css\libcss\css_font_face_get_font_family(input_font_face input_font_family)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [font_face.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-111)

Source: [font_face.c:103](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L103) · [font_face.h:56](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L56) · [font_face.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcss/src/select/font_face.c#L103)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_fc871ceb124df683"></a>
## `css_font_face_get_src`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font_face` | `@const_css_font_face` | The font-face |
| `index` | `uint32_t` | The index for the wanted src. |
| `src` | `@@const_css_font_face_src` | Font-face source entry selected by the index. † |

**LMX result type:** `css_error`.

```c
css_error css_font_face_get_src ( const css_font_face * font_face , uint32_t index , const css_font_face_src * * src )
```

Get a specific src location from a font-face

**Result:** CSS_OK on success,
CSS_BADPARM on bad parameters.

**Call shape [`css_font_face_get_src`](../document.lm2#L25377):**

```lm2
document\css\libcss\css_font_face_get_src(input_font_face input_index input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [font_face.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-171)

Source: [font_face.c:162](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L162) · [font_face.h:62](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L62) · [font_face.c:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcss/src/select/font_face.c#L177)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_3972ad1227ba508b"></a>
## `css_font_face_src_format`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_css_font_face_src` | The font-face src |

**LMX result type:** `css_font_face_format`.

```c
css_font_face_format css_font_face_src_format ( const css_font_face_src * src )
```

Get the format of font for a font-face src.

**Result:** The format, if specified

**Call shape [`css_font_face_src_format`](../document.lm2#L25975):**

```lm2
document\css\libcss\css_font_face_src_format(input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [font_face.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-223)

Source: [font_face.c:217](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L217) · [font_face.h:70](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L70)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_a9810ee4e1dd79d5"></a>
## `css_font_face_src_get_location`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_css_font_face_src` | One @font-face source entry, containing a local font name or URL and its format information. † |
| `location` | `@@lwc_string` | Receives the font source location, interpreted as a URL or local font name according to its source type. † |

**LMX result type:** `css_error`.

```c
css_error css_font_face_src_get_location ( const css_font_face_src * src , lwc_string * * location )
```

Get the location for a font-face src.

**Result:** CSS_OK on success,
CSS_BADPARM on bad parameters.

note: The type of location (local or URL) can be gathered from
css_font_face_src_location_type, and the format of font (if specified)
from css_font_face_src_format.

**Call shape [`css_font_face_src_get_location`](../document.lm2#L25361):**

```lm2
document\css\libcss\css_font_face_src_get_location(input_src input_location)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [font_face.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-194)

Source: [font_face.c:182](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L182) · [font_face.h:65](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L65) · [font_face.c:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcss/src/select/font_face.c#L182)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_b31beab700c08902"></a>
## `css_font_face_src_location_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_css_font_face_src` | The font-face src |

**LMX result type:** `css_font_face_location_type`.

```c
css_font_face_location_type css_font_face_src_location_type ( const css_font_face_src * src )
```

Get the location type for a font-face src.

**Result:** The location type

**Call shape [`css_font_face_src_location_type`](../document.lm2#L25986):**

```lm2
document\css\libcss\css_font_face_src_location_type(input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [font_face.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-211)

Source: [font_face.c:205](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/font_face.c#L205) · [font_face.h:68](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/font_face.h#L68)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_d727ee68b3b0352c"></a>
## `css_int_to_fixed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const_int` | Numeric value to convert into the CSS fixed-point representation. † |

**LMX result type:** `css_fixed`.

```c
static inline css_fixed css_int_to_fixed ( const int a )
```

**Native result:** `css_fixed`.

**Call shape [`css_int_to_fixed`](../document.lm2#L24479):**

```lm2
document\css\libcss\css_int_to_fixed(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fpmath.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-81)

Source: [fpmath.h:81](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L81)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_1a90a59527bc0641"></a>
## `css_libcss_node_data_handler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handler` | `@css_select_handler` | Selection handler vtable |
| `action` | `css_node_data_action` | Type of node action. |
| `pw` | `@` | Client data |
| `node` | `@` | DOM node to get data from |
| `clone_node` | `@` | Clone node, or NULL |
| `libcss_node_data` | `@` | Node data (non-NULL) |

**LMX result type:** `css_error`.

```c
css_error css_libcss_node_data_handler ( css_select_handler * handler , css_node_data_action action , void * pw , void * node , void * clone_node , void * libcss_node_data )
```

Handle libcss_node_data on DOM changes/deletion.

When a DOM node is deleted, if it has libcss_node_data, call with
action CSS_NODE_DELETED, to ensure the libcss_node_data is not leaked.
Does not call handler->set_libcss_node_data.

When a DOM node is modified, if the node has libcss_node_data,
call with CSS_NODE_MODIFIED.  This will result in a call to
handler->set_libcss_node_data for the node.

When a DOM node's ancestors are modified, if the node has libcss_node_data,
call with CSS_NODE_ANCESTORS_MODIFIED.  This will result in a call to
handler->set_libcss_node_data for the node.

When a DOM node with libcss_node_data is cloned, and its ancestors are
also clones, call with CSS_NODE_CLONED.  This will result in a call to
handler->set_libcss_node_data for the clone node.

Exported function documented in public select.h header.

**Result:** CSS_OK on success, or appropriate error otherwise

**Call shape [`css_libcss_node_data_handler`](../document.lm2#L25563):**

```lm2
document\css\libcss\css_libcss_node_data_handler(input_handler input_action input_pw input_node input_clone_node input_libcss_node_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [select.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-184)

Source: [select.c:183](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L183) · [select.h:171](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L171) · [select.h:198](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L198)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_libcss_node_data_handler](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L198)


<a id="method-capi_e27868817aafe0c4"></a>
## `css_multiply_fixed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const_css_fixed` | Left fixed-point operand of the multiplication. † |
| `y` | `const_css_fixed` | Right fixed-point operand of the multiplication. † |

**LMX result type:** `css_fixed`.

```c
static inline css_fixed css_multiply_fixed ( const css_fixed x , const css_fixed y )
```

**Native result:** `css_fixed`.

**Call shape [`css_multiply_fixed`](../document.lm2#L24383):**

```lm2
document\css\libcss\css_multiply_fixed(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fpmath.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-68)

Source: [fpmath.h:68](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L68)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_a6202453d30e45bb"></a>
## `css_round_fixed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `css_fixed` | [in] Value to be rounded. |

**LMX result type:** `css_fixed`.

```c
static inline css_fixed css_round_fixed ( css_fixed value )
```

Round a css_fixed value to the nearest whole number.

Values within 0.5 of F_MAX are rounded down to avoid overflow.

**Result:** The value rounded to a whole number.

**Call shape [`css_round_fixed`](../document.lm2#L24563):**

```lm2
document\css\libcss\css_round_fixed(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fpmath.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-165)

Source: [fpmath.h:157](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L157) · [fpmath.h:165](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L165)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_dc9481c01608de7d"></a>
## `css_select_ctx_append_sheet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@css_select_ctx` | The context to append to |
| `sheet` | `@const_css_stylesheet` | The sheet to append |
| `origin` | `css_origin` | Origin of the sheet |
| `media` | `const_char_ptr` | Media string for the stylesheet |

**LMX result type:** `css_error`.

```c
css_error css_select_ctx_append_sheet ( css_select_ctx * ctx , const css_stylesheet * sheet , css_origin origin , const char * media )
```

Append a stylesheet to a selection context

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_select_ctx_append_sheet`](../document.lm2#L25473):**

```lm2
document\css\libcss\css_select_ctx_append_sheet(input_ctx input_sheet input_origin input_media)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [select.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-309)

Source: [select.c:300](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L300) · [select.h:205](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L205)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_ctx_append_sheet](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L205)


<a id="method-capi_e44b4587256a2cb8"></a>
## `css_select_ctx_count_sheets`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@css_select_ctx` | Context to consider |
| `count` | `@uint32_t` | Pointer to location to receive count of sheets |

**LMX result type:** `css_error`.

```c
css_error css_select_ctx_count_sheets ( css_select_ctx * ctx , uint32_t * count )
```

Count the number of top-level sheets in a selection context

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_select_ctx_count_sheets`](../document.lm2#L25525):**

```lm2
document\css\libcss\css_select_ctx_count_sheets(input_ctx input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [select.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-428)

Source: [select.c:421](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L421) · [select.h:214](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L214)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_ctx_count_sheets](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L214)


<a id="method-capi_515eca50da17d0ac"></a>
## `css_select_ctx_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@@css_select_ctx` | Pointer to location to receive created context |

**LMX result type:** `css_error`.

```c
css_error css_select_ctx_create ( css_select_ctx * * result )
```

Create a selection context

**Result:** CSS_OK on success, appropriate error otherwise.

**Call shape [`css_select_ctx_create`](../document.lm2#L26079):**

```lm2
document\css\libcss\css_select_ctx_create(input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [select.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-240)

Source: [select.c:234](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L234) · [select.h:202](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L202)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_ctx_create](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L202)


<a id="method-capi_162b0915aa5af4bf"></a>
## `css_select_ctx_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@css_select_ctx` | The context to destroy |

**LMX result type:** `css_error`.

```c
css_error css_select_ctx_destroy ( css_select_ctx * ctx )
```

Destroy a selection context

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_select_ctx_destroy`](../document.lm2#L26010):**

```lm2
document\css\libcss\css_select_ctx_destroy(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [select.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-276)

Source: [select.c:270](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L270) · [select.h:203](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L203)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_ctx_destroy](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L203)


<a id="method-capi_68e8cb54a596970c"></a>
## `css_select_ctx_get_sheet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@css_select_ctx` | Context to look in |
| `index` | `uint32_t` | Index in context to look |
| `sheet` | `@@const_css_stylesheet` | Pointer to location to receive sheet |

**LMX result type:** `css_error`.

```c
css_error css_select_ctx_get_sheet ( css_select_ctx * ctx , uint32_t index , const css_stylesheet * * sheet )
```

Retrieve a sheet from a selection context

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_select_ctx_get_sheet`](../document.lm2#L25541):**

```lm2
document\css\libcss\css_select_ctx_get_sheet(input_ctx input_index input_sheet)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [select.c:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-446)

Source: [select.c:438](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L438) · [select.h:215](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L215)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_ctx_get_sheet](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L215)


<a id="method-capi_af5f0b8f85d20410"></a>
## `css_select_ctx_insert_sheet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@css_select_ctx` | The context to insert into |
| `sheet` | `@const_css_stylesheet` | Sheet to insert |
| `index` | `uint32_t` | Index in context to insert sheet |
| `origin` | `css_origin` | Origin of the sheet |
| `media` | `const_char_ptr` | Media string for the stylesheet |

**LMX result type:** `css_error`.

```c
css_error css_select_ctx_insert_sheet ( css_select_ctx * ctx , const css_stylesheet * sheet , uint32_t index , css_origin origin , const char * media )
```

Insert a stylesheet into a selection context

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_select_ctx_insert_sheet`](../document.lm2#L25493):**

```lm2
document\css\libcss\css_select_ctx_insert_sheet(input_ctx input_sheet input_index input_origin input_media)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [select.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-330)

Source: [select.c:320](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L320) · [select.h:208](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L208)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_ctx_insert_sheet](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L208)


<a id="method-capi_273e3251e86975fa"></a>
## `css_select_ctx_remove_sheet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@css_select_ctx` | The context to remove from |
| `sheet` | `@const_css_stylesheet` | Sheet to remove |

**LMX result type:** `css_error`.

```c
css_error css_select_ctx_remove_sheet ( css_select_ctx * ctx , const css_stylesheet * sheet )
```

Remove a sheet from a selection context

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_select_ctx_remove_sheet`](../document.lm2#L25455):**

```lm2
document\css\libcss\css_select_ctx_remove_sheet(input_ctx input_sheet)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [select.c:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-394)

Source: [select.c:387](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L387) · [select.h:211](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L211)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_ctx_remove_sheet](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L211)


<a id="method-capi_df18c02f84a02de1"></a>
## `css_select_default_style`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@css_select_ctx` | Selection context (used to avoid recreating default) |
| `handler` | `@css_select_handler` | Dispatch table of handler functions |
| `pw` | `@` | Client-specific private data for handler functions |
| `style` | `@@css_computed_style` | Pointer to location to receive default style |

**LMX result type:** `css_error`.

```c
css_error css_select_default_style ( css_select_ctx * ctx , css_select_handler * handler , void * pw , css_computed_style * * style )
```

Get a default style, e.g. for an implied element's anonymous box

**Result:** CSS_OK on success, appropriate error otherwise.

**Call shape [`css_select_default_style`](../document.lm2#L25511):**

```lm2
document\css\libcss\css_select_default_style(input_ctx input_handler input_pw input_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [select.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-507)

Source: [select.c:498](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L498) · [select.h:218](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L218)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_default_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L218)


<a id="method-capi_4d55caf1b0213847"></a>
## `css_select_font_faces`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@css_select_ctx` | Selection context |
| `media` | `@const_css_media` | Currently active media spec |
| `unit_ctx` | `@const_css_unit_ctx` | Current unit conversion context. |
| `font_family` | `@lwc_string` | Font family to search for |
| `result` | `@@css_select_font_faces_results` | Pointer to location to receive result |

**LMX result type:** `css_error`.

```c
css_error css_select_font_faces ( css_select_ctx * ctx , const css_media * media , const css_unit_ctx * unit_ctx , lwc_string * font_family , css_select_font_faces_results * * result )
```

Search a selection context for defined font faces

**Result:** CSS_OK on success, appropriate error otherwise.

**Call shape [`css_select_font_faces`](../document.lm2#L25441):**

```lm2
document\css\libcss\css_select_font_faces(input_ctx input_media input_unit_ctx input_font_family input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [select.c:1567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1567)

Source: [select.c:1557](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1557) · [select.h:228](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L228)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_font_faces](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L228)


<a id="method-capi_a40eaf1db7860b35"></a>
## `css_select_font_faces_results_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `results` | `@css_select_font_faces_results` | Result set to destroy |

**LMX result type:** `css_error`.

```c
css_error css_select_font_faces_results_destroy ( css_select_font_faces_results * results )
```

Destroy a font-face result set

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_select_font_faces_results_destroy`](../document.lm2#L26022):**

```lm2
document\css\libcss\css_select_font_faces_results_destroy(input_results)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [select.c:1676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1676)

Source: [select.c:1670](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1670) · [select.h:233](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L233)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_font_faces_results_destroy](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L233)


<a id="method-capi_8d24c22db59b6570"></a>
## `css_select_results_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `results` | `@css_select_results` | Result set to destroy |

**LMX result type:** `css_error`.

```c
css_error css_select_results_destroy ( css_select_results * results )
```

Destroy a selection result set

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_select_results_destroy`](../document.lm2#L26034):**

```lm2
document\css\libcss\css_select_results_destroy(input_results)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [select.c:1540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1540)

Source: [select.c:1534](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1534) · [select.h:226](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L226)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_results_destroy](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L226)


<a id="method-capi_0675c075dbb701ff"></a>
## `css_select_style`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@css_select_ctx` | Selection context to use |
| `node` | `@` | Node to select style for |
| `unit_ctx` | `@const_css_unit_ctx` | Context for length unit conversions. |
| `media` | `@const_css_media` | Currently active media specification |
| `inline_style` | `@const_css_stylesheet` | Corresponding inline style for node, or NULL |
| `handler` | `@css_select_handler` | Dispatch table of handler functions |
| `pw` | `@` | Client-specific private data for handler functions |
| `result` | `@@css_select_results` | Pointer to location to receive result set |

**LMX result type:** `css_error`.

```c
css_error css_select_style ( css_select_ctx * ctx , void * node , const css_unit_ctx * unit_ctx , const css_media * media , const css_stylesheet * inline_style , css_select_handler * handler , void * pw , css_select_results * * result )
```

Select a style for the given node

**Result:** CSS_OK on success, appropriate error otherwise.

In computing the style, no reference is made to the parent node's
style. Therefore, the resultant computed style is not ready for
immediate use, as some properties may be marked as inherited.
Use css_computed_style_compose() to obtain a fully computed style.

This two-step approach to style computation is designed to allow
the client to store the partially computed style and efficiently
update the fully computed style for a node when layout changes.

**Call shape [`css_select_style`](../document.lm2#L25421):**

```lm2
document\css\libcss\css_select_style(input_ctx input_node input_unit_ctx input_media input_inline_style input_handler input_pw input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [select.c:1255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1255)

Source: [select.c:1233](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/select.c#L1233) · [select.h:221](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L221)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_select_style](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/select.h#L221)


<a id="method-capi_c524fac499dafeeb"></a>
## `css_stylesheet_append_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | The stylesheet to append data to |
| `data` | `const_uint8_t_ptr` | Pointer to data to append |
| `len` | `size_t` | Length, in bytes, of data to append |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_append_data ( css_stylesheet * sheet , const uint8_t * data , size_t len )
```

Append source data to a stylesheet

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_stylesheet_append_data`](../document.lm2#L25606):**

```lm2
document\css\libcss\css_stylesheet_append_data(input_sheet input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stylesheet.c:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-314)

Source: [stylesheet.c:306](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L306) · [stylesheet.h:142](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L142)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_append_data](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L142)


<a id="method-capi_8d68065ab8641ff8"></a>
## `css_stylesheet_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `params` | `@const_css_stylesheet_params` | Stylesheet parameters |
| `stylesheet` | `@@css_stylesheet` | Pointer to location to receive stylesheet |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_create ( const css_stylesheet_params * params , css_stylesheet * * stylesheet )
```

Create a stylesheet

**Result:** CSS_OK on success,
CSS_BADPARM on bad parameters,
CSS_NOMEM on memory exhaustion

**Call shape [`css_stylesheet_create`](../document.lm2#L25391):**

```lm2
document\css\libcss\css_stylesheet_create(input_params input_stylesheet)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stylesheet.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-128)

Source: [stylesheet.c:119](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L119) · [stylesheet.h:138](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L138)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_create](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L138)


<a id="method-capi_2b5b28013e80c753"></a>
## `css_stylesheet_data_done`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | The stylesheet in question |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_data_done ( css_stylesheet * sheet )
```

Flag that the last of a stylesheet's data has been seen

**Result:** CSS_OK on success,
CSS_IMPORTS_PENDING if there are imports pending,
appropriate error otherwise

**Call shape [`css_stylesheet_data_done`](../document.lm2#L26060):**

```lm2
document\css\libcss\css_stylesheet_data_done(input_sheet)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stylesheet.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-334)

Source: [stylesheet.c:326](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L326) · [stylesheet.h:144](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L144)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_data_done](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L144)


<a id="method-capi_ea5c46202801267a"></a>
## `css_stylesheet_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | The stylesheet to destroy |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_destroy ( css_stylesheet * sheet )
```

Destroy a stylesheet

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_stylesheet_destroy`](../document.lm2#L26067):**

```lm2
document\css\libcss\css_stylesheet_destroy(input_sheet)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stylesheet.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-255)

Source: [stylesheet.c:249](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L249) · [stylesheet.h:140](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L140)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_destroy](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L140)


<a id="method-capi_5dd3193ae10b4656"></a>
## `css_stylesheet_get_disabled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | The stylesheet to consider |
| `disabled` | `@native_bool` | Pointer to location to receive disabled state |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_get_disabled ( css_stylesheet * sheet , bool * disabled )
```

Get disabled status of a stylesheet

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_stylesheet_get_disabled`](../document.lm2#L25661):**

```lm2
document\css\libcss\css_stylesheet_get_disabled(input_sheet input_disabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stylesheet.c:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-557)

Source: [stylesheet.c:550](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L550) · [stylesheet.h:158](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L158)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_get_disabled](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L158)


<a id="method-capi_9715894bede9ee21"></a>
## `css_stylesheet_get_language_level`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | The stylesheet to retrieve the language level of |
| `level` | `@css_language_level` | Pointer to location to receive language level |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_get_language_level ( css_stylesheet * sheet , css_language_level * level )
```

Retrieve the language level of a stylesheet

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_stylesheet_get_language_level`](../document.lm2#L25634):**

```lm2
document\css\libcss\css_stylesheet_get_language_level(input_sheet input_level)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stylesheet.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-470)

Source: [stylesheet.c:463](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L463) · [stylesheet.h:151](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L151)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_get_language_level](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L151)


<a id="method-capi_48c7077751189a02"></a>
## `css_stylesheet_get_title`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | The stylesheet to retrieve the title from |
| `title` | `const_char_ptr_ptr` | Pointer to location to receive pointer to title |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_get_title ( css_stylesheet * sheet , const char * * title )
```

Retrieve the title associated with a stylesheet

**Result:** CSS_Ok on success, appropriate error otherwise

**Call shape [`css_stylesheet_get_title`](../document.lm2#L25577):**

```lm2
document\css\libcss\css_stylesheet_get_title(input_sheet input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stylesheet.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-505)

Source: [stylesheet.c:498](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L498) · [stylesheet.h:154](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L154)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_get_title](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L154)


<a id="method-capi_dcd5aaa34bbe30e6"></a>
## `css_stylesheet_get_url`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | The stylesheet to retrieve the URL from |
| `url` | `const_char_ptr_ptr` | Pointer to location to receive pointer to URL |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_get_url ( css_stylesheet * sheet , const char * * url )
```

Retrieve the URL associated with a stylesheet

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_stylesheet_get_url`](../document.lm2#L25590):**

```lm2
document\css\libcss\css_stylesheet_get_url(input_sheet input_url)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stylesheet.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-488)

Source: [stylesheet.c:481](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L481) · [stylesheet.h:153](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L153)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_get_url](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L153)


<a id="method-capi_bfa6e43f326a21d8"></a>
## `css_stylesheet_next_pending_import`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parent` | `@css_stylesheet` | Parent stylesheet |
| `url` | `@@lwc_string` | Pointer to object to be populated with details of URL of imported stylesheet (potentially relative) |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_next_pending_import ( css_stylesheet * parent , lwc_string * * url )
```

Retrieve the next pending import for the parent stylesheet

**Result:** CSS_OK on success,
CSS_INVALID if there are no pending imports remaining

The client must resolve the absolute URL of the imported stylesheet,
using the parent's URL as the base. It must then fetch the imported
stylesheet, and parse it to completion, including fetching any stylesheets
it may import. The resultant sheet must then be registered with the
parent using css_stylesheet_register_import().

The client must then call this function again, to determine if there
are any further imports for the parent stylesheet, and, if so,
process them as described above.

If the client is unable to fetch an imported stylesheet, it must
register an empty stylesheet with the parent in its place.

**Call shape [`css_stylesheet_next_pending_import`](../document.lm2#L25695):**

```lm2
document\css\libcss\css_stylesheet_next_pending_import(input_parent input_url)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stylesheet.c:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-400)

Source: [stylesheet.c:378](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L378) · [stylesheet.h:146](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L146)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_next_pending_import](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L146)


<a id="method-capi_e9f2366b60474298"></a>
## `css_stylesheet_quirks_allowed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | The stylesheet to consider |
| `allowed` | `@native_bool` | Receives whether quirks-mode parsing is allowed for this stylesheet. † |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_quirks_allowed ( css_stylesheet * sheet , bool * allowed )
```

Determine whether quirky parsing was permitted on a stylesheet

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_stylesheet_quirks_allowed`](../document.lm2#L25648):**

```lm2
document\css\libcss\css_stylesheet_quirks_allowed(input_sheet input_allowed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stylesheet.c:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-522)

Source: [stylesheet.c:515](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L515) · [stylesheet.h:155](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L155) · [stylesheet.c:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcss/src/stylesheet.c#L515)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_quirks_allowed](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L155)


<a id="method-capi_2b5c74fa3e4286fb"></a>
## `css_stylesheet_register_import`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parent` | `@css_stylesheet` | Parent stylesheet |
| `child` | `@css_stylesheet` | Imported sheet |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_register_import ( css_stylesheet * parent , css_stylesheet * child )
```

Register an imported stylesheet with its parent

**Result:** CSS_OK on success,
CSS_INVALID if there are no outstanding imports,
appropriate error otherwise.

Ownership of the imported stylesheet is retained by the client.

**Call shape [`css_stylesheet_register_import`](../document.lm2#L26049):**

```lm2
document\css\libcss\css_stylesheet_register_import(input_parent input_child)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stylesheet.c:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-437)

Source: [stylesheet.c:426](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L426) · [stylesheet.h:148](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L148)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_register_import](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L148)


<a id="method-capi_9c46cefc8d04c715"></a>
## `css_stylesheet_set_disabled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | The stylesheet to modify |
| `disabled` | `native_bool` | The new disabled state |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_set_disabled ( css_stylesheet * sheet , bool disabled )
```

Set a stylesheet's disabled state

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_stylesheet_set_disabled`](../document.lm2#L25620):**

```lm2
document\css\libcss\css_stylesheet_set_disabled(input_sheet input_disabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stylesheet.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-574)

Source: [stylesheet.c:567](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L567) · [stylesheet.h:159](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L159)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_set_disabled](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L159)


<a id="method-capi_722bc72dad943bde"></a>
## `css_stylesheet_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | Sheet to consider |
| `size` | `@size_t` | Pointer to location to receive byte count |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_size ( css_stylesheet * sheet , size_t * size )
```

Determine the memory-resident size of a stylesheet

**Result:** CSS_OK on success.

note: The returned size will not include the size of interned strings
or imported stylesheets.

**Call shape [`css_stylesheet_size`](../document.lm2#L25709):**

```lm2
document\css\libcss\css_stylesheet_size(input_sheet input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stylesheet.c:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-596)

Source: [stylesheet.c:586](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L586) · [stylesheet.h:161](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L161)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_size](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L161)


<a id="method-capi_8643f22bc690e4db"></a>
## `css_stylesheet_used_quirks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | The stylesheet to consider |
| `quirks` | `@native_bool` | Pointer to location to receive quirkyness |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_used_quirks ( css_stylesheet * sheet , bool * quirks )
```

Determine whether quirky parsing was used on a stylesheet

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_stylesheet_used_quirks`](../document.lm2#L25674):**

```lm2
document\css\libcss\css_stylesheet_used_quirks(input_sheet input_quirks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stylesheet.c:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-540)

Source: [stylesheet.c:533](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/stylesheet.c#L533) · [stylesheet.h:156](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L156)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss: css_stylesheet_used_quirks](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/stylesheet.h#L156)


<a id="method-capi_85192469cad7a517"></a>
## `css_subtract_fixed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const_css_fixed` | Left fixed-point operand of the subtraction. † |
| `y` | `const_css_fixed` | Right fixed-point operand of the subtraction. † |

**LMX result type:** `css_fixed`.

```c
static inline css_fixed css_subtract_fixed ( const css_fixed x , const css_fixed y )
```

**Native result:** `css_fixed`.

**Call shape [`css_subtract_fixed`](../document.lm2#L24389):**

```lm2
document\css\libcss\css_subtract_fixed(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fpmath.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-42)

Source: [fpmath.h:42](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/fpmath.h#L42)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_d0b443b616874540"></a>
## `css_unit_css2device_px`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `css_pixels` | `const_css_fixed` | [in] Length in css pixels. |
| `device_dpi` | `const_css_fixed` | [in] Device dots per inch. |

**LMX result type:** `css_fixed`.

```c
static inline css_fixed css_unit_css2device_px ( const css_fixed css_pixels , const css_fixed device_dpi )
```

Convert css pixels to physical pixels.

**Result:** Length in device pixels.

**Call shape [`css_unit_css2device_px`](../document.lm2#L24347):**

```lm2
document\css\libcss\css_unit_css2device_px(input_css_pixels input_device_dpi)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [unit.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-85)

Source: [unit.h:78](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L78) · [unit.h:85](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L85)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_c3a1d57d79f9b47b"></a>
## `css_unit_device2css_px`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `device_pixels` | `const_css_fixed` | [in] Length in physical pixels. |
| `device_dpi` | `const_css_fixed` | [in] Device dots per inch. |

**LMX result type:** `css_fixed`.

```c
static inline css_fixed css_unit_device2css_px ( const css_fixed device_pixels , const css_fixed device_dpi )
```

Convert device pixels to css pixels.

**Result:** Length in css pixels.

**Call shape [`css_unit_device2css_px`](../document.lm2#L24360):**

```lm2
document\css\libcss\css_unit_device2css_px(input_device_pixels input_device_dpi)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [unit.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-99)

Source: [unit.h:92](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L92) · [unit.h:99](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L99)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_f95ceeafdd355ee3"></a>
## `css_unit_font_size_len2pt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | [in] Style to perform conversion for or NULL. |
| `ctx` | `@const_css_unit_ctx` | [in] Length unit conversion context. |
| `length` | `const_css_fixed` | [in] Length to convert. |
| `unit` | `const_css_unit` | [in] Current unit of length. |

**LMX result type:** `css_fixed`.

```c
css_fixed css_unit_font_size_len2pt ( const css_computed_style * style , const css_unit_ctx * ctx , const css_fixed length , const css_unit unit )
```

Convert a length to points (pt).

Exported function, documented in libcss/unit.h.

**Result:** A length in points.

**Call shape [`css_unit_font_size_len2pt`](../document.lm2#L24752):**

```lm2
document\css\libcss\css_unit_font_size_len2pt(input_style input_ctx input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unit.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=en#line-119)

Source: [unit.c:118](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/unit.c#L118) · [unit.h:106](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L106) · [unit.h:115](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L115)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_e74ac8ef874528e5"></a>
## `css_unit_len2css_px`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | [in] Style to perform conversion for or NULL. |
| `ctx` | `@const_css_unit_ctx` | [in] Length unit conversion context. |
| `length` | `const_css_fixed` | [in] Length to convert. |
| `unit` | `const_css_unit` | [in] Current unit of length. |

**LMX result type:** `css_fixed`.

```c
css_fixed css_unit_len2css_px ( const css_computed_style * style , const css_unit_ctx * ctx , const css_fixed length , const css_unit unit )
```

Convert a length to CSS pixels.

Exported function, documented in libcss/unit.h.

**Result:** A length in CSS pixels.

**Call shape [`css_unit_len2css_px`](../document.lm2#L24762):**

```lm2
document\css\libcss\css_unit_len2css_px(input_style input_ctx input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unit.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=en#line-338)

Source: [unit.c:337](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/unit.c#L337) · [unit.h:121](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L121) · [unit.h:130](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L130)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_56f39ee9b76e6ffc"></a>
## `css_unit_len2device_px`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@const_css_computed_style` | [in] Style to perform conversion for or NULL. |
| `ctx` | `@const_css_unit_ctx` | [in] Length unit conversion context. |
| `length` | `const_css_fixed` | [in] Length to convert. |
| `unit` | `const_css_unit` | [in] Current unit of length. |

**LMX result type:** `css_fixed`.

```c
css_fixed css_unit_len2device_px ( const css_computed_style * style , const css_unit_ctx * ctx , const css_fixed length , const css_unit unit )
```

Convert a length to device pixels.

Exported function, documented in libcss/unit.h.

**Result:** A length in device pixels.

**Call shape [`css_unit_len2device_px`](../document.lm2#L24772):**

```lm2
document\css\libcss\css_unit_len2device_px(input_style input_ctx input_length input_unit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unit.c:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=en#line-358)

Source: [unit.c:357](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/src/select/unit.c#L357) · [unit.h:136](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L136) · [unit.h:145](https://github.com/netsurf-browser/libcss/blob/0c4f51901a152ae551987aabdb7881c4f55cdc08/include/libcss/unit.h#L145)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)
