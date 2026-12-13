# netsurf_extra:libcss — method reference

Pinned source version: `0.9.2`. License: MIT.

<a id="example"></a>
## LMX example · `css_int_to_fixed`

Represent 2 for CSS layout using a fixed-point number with ten fractional bits.

```lm2
FixedCssValue:
    return: document\css\libcss\css_fixed
    run:
        const: int: whole := 2
        return: document\css\libcss\css_int_to_fixed(whole)
```

One unit contains 1024 steps, so 2 is encoded as integer 2048.

[`css_int_to_fixed`](#method-capi_d727ee68b3b0352c)

## Practical examples

- [Load a stylesheet and add it to the cascade](#scenario-more_data_css_stylesheet)

## Function examples

[`css_computed_visibility`](#worked-capi_98aec801991de0e3) · [`css_computed_width_px`](#worked-capi_e0caeb8b00940f70) · [`css_font_face_count_srcs`](#worked-capi_fd7a9b136d1567cb) · [`css_round_fixed`](#worked-capi_a6202453d30e45bb)

[`css_select_ctx_create`](#worked-capi_515eca50da17d0ac) · [`css_select_font_faces_results_destroy`](#worked-capi_a40eaf1db7860b35) · [`css_stylesheet_size`](#worked-capi_722bc72dad943bde)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_315cb96c839b6e83"></a>
## `css_add_fixed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: css_fixed` | Left fixed-point operand of the addition. † |
| `y` | `const: css_fixed` | Right fixed-point operand of the addition. † |

**LMX result type:** `css_fixed`.

```c
static inline css_fixed css_add_fixed ( const css_fixed x , const css_fixed y )
```

**Native result:** `css_fixed`.

**Call shape [`css_add_fixed`](../document.lm2#L24455):**

```lm2
document\css\libcss\css_add_fixed(input_x input_y)
```

**Implementation in header:** [fpmath.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-29) · [LMX adapter: document.lm2:24448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24448)

Source: [fpmath.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-29) · [LMX adapter: document.lm2:24448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24448)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_c9b9ba8bac8023fa"></a>
## `css_computed_align_content`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_align_content ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_align_content`](../document.lm2#L25831):**

```lm2
document\css\libcss\css_computed_align_content(input_style)
```

**C implementation:** [computed.c:1200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1200)

Source: [computed.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-496) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:496 (libcss: css_computed_align_content)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-496) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_a8fde3542ff7b2c5"></a>
## `css_computed_align_items`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_align_items ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_align_items`](../document.lm2#L25836):**

```lm2
document\css\libcss\css_computed_align_items(input_style)
```

**C implementation:** [computed.c:1205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1205)

Source: [computed.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-499) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:499 (libcss: css_computed_align_items)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-499) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_c6be7d348fd6cbec"></a>
## `css_computed_align_self`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_align_self ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_align_self`](../document.lm2#L25841):**

```lm2
document\css\libcss\css_computed_align_self(input_style)
```

**C implementation:** [computed.c:1210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1210)

Source: [computed.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-502) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:502 (libcss: css_computed_align_self)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-502) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_ff8701bf1d5f9499"></a>
## `css_computed_background_attachment`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_background_attachment ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_background_attachment`](../document.lm2#L25846):**

```lm2
document\css\libcss\css_computed_background_attachment(input_style)
```

**C implementation:** [computed.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-724)

Source: [computed.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-262) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:262 (libcss: css_computed_background_attachment)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-262) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_5f8197c9547d4fe0"></a>
## `css_computed_background_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `color` | `@css_color` | Receives the computed CSS background-color colour value. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_background_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_background_color`](../document.lm2#L24877):**

```lm2
document\css\libcss\css_computed_background_color(input_style input_color)
```

**C implementation:** [computed.c:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-688)

Source: [computed.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-238) · [LMX adapter: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:238 (libcss: css_computed_background_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-238) · [LMX adapter: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)


<a id="method-capi_1d46a1f8f2615577"></a>
## `css_computed_background_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `url` | `@@lwc_string` | Receives the image URL stored in the computed CSS property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_background_image ( const css_computed_style * style , lwc_string * * url )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_background_image`](../document.lm2#L25388):**

```lm2
document\css\libcss\css_computed_background_image(input_style input_url)
```

**C implementation:** [computed.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-448)

Source: [computed.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-179) · [LMX adapter: document.lm2:25381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25381)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:179 (libcss: css_computed_background_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-179) · [LMX adapter: document.lm2:25381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25381)


<a id="method-capi_0c042d9d479727f9"></a>
## `css_computed_background_position`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `hlength` | `@css_fixed` | Receives the horizontal numeric component of computed CSS background-position; its unit is returned separately. † |
| `hunit` | `@css_unit` | Receives the CSS unit associated with the returned background-position dimension. † |
| `vlength` | `@css_fixed` | Receives the vertical numeric component of computed CSS background-position; its unit is returned separately. † |
| `vunit` | `@css_unit` | Receives the CSS unit associated with the returned background-position dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_background_position ( const css_computed_style * style , css_fixed * hlength , css_unit * hunit , css_fixed * vlength , css_unit * vunit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_background_position`](../document.lm2#L25276):**

```lm2
document\css\libcss\css_computed_background_position(input_style input_hlength input_hunit input_vlength input_vunit)
```

**C implementation:** [computed.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-965)

Source: [computed.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-380) · [LMX adapter: document.lm2:25261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25261)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:380 (libcss: css_computed_background_position)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-380) · [LMX adapter: document.lm2:25261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25261)


<a id="method-capi_6f14260b77dd80e3"></a>
## `css_computed_background_repeat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_background_repeat ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_background_repeat`](../document.lm2#L25851):**

```lm2
document\css\libcss\css_computed_background_repeat(input_style)
```

**C implementation:** [computed.c:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-882)

Source: [computed.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-327) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:327 (libcss: css_computed_background_repeat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-327) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_b268fa4c85a36298"></a>
## `css_computed_border_bottom_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `color` | `@css_color` | Receives the computed CSS border-bottom-color colour value. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_bottom_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_bottom_color`](../document.lm2#L24883):**

```lm2
document\css\libcss\css_computed_border_bottom_color(input_style input_color)
```

**C implementation:** [computed.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-659)

Source: [computed.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-219) · [LMX adapter: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:219 (libcss: css_computed_border_bottom_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-219) · [LMX adapter: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)


<a id="method-capi_ff7c95481ed2e994"></a>
## `css_computed_border_bottom_style`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_bottom_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_bottom_style`](../document.lm2#L25856):**

```lm2
document\css\libcss\css_computed_border_bottom_style(input_style)
```

**C implementation:** [computed.c:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1123)

Source: [computed.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-449) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:449 (libcss: css_computed_border_bottom_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-449) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_3d86e28379dbba51"></a>
## `css_computed_border_bottom_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS border-bottom-width; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned border-bottom-width dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_bottom_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_bottom_width`](../document.lm2#L24997):**

```lm2
document\css\libcss\css_computed_border_bottom_width(input_style input_length input_unit)
```

**C implementation:** [computed.c:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-436)

Source: [computed.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-171) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:171 (libcss: css_computed_border_bottom_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-171) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_f1ab169b2c491612"></a>
## `css_computed_border_collapse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_collapse ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_collapse`](../document.lm2#L25861):**

```lm2
document\css\libcss\css_computed_border_collapse(input_style)
```

**C implementation:** [computed.c:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-729)

Source: [computed.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-265) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:265 (libcss: css_computed_border_collapse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-265) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_bd9814eeea6c655a"></a>
## `css_computed_border_left_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `color` | `@css_color` | Receives the computed CSS border-left-color colour value. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_left_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_left_color`](../document.lm2#L24889):**

```lm2
document\css\libcss\css_computed_border_left_color(input_style input_color)
```

**C implementation:** [computed.c:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-665)

Source: [computed.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-223) · [LMX adapter: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:223 (libcss: css_computed_border_left_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-223) · [LMX adapter: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)


<a id="method-capi_7c4b48a30bf906b8"></a>
## `css_computed_border_left_style`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_left_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_left_style`](../document.lm2#L25866):**

```lm2
document\css\libcss\css_computed_border_left_style(input_style)
```

**C implementation:** [computed.c:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1128)

Source: [computed.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-452) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:452 (libcss: css_computed_border_left_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-452) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_7686248e1008f84b"></a>
## `css_computed_border_left_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS border-left-width; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned border-left-width dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_left_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_left_width`](../document.lm2#L25005):**

```lm2
document\css\libcss\css_computed_border_left_width(input_style input_length input_unit)
```

**C implementation:** [computed.c:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-442)

Source: [computed.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-175) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:175 (libcss: css_computed_border_left_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-175) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_3de720b500d46295"></a>
## `css_computed_border_right_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `color` | `@css_color` | Receives the computed CSS border-right-color colour value. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_right_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_right_color`](../document.lm2#L24895):**

```lm2
document\css\libcss\css_computed_border_right_color(input_style input_color)
```

**C implementation:** [computed.c:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-653)

Source: [computed.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-215) · [LMX adapter: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:215 (libcss: css_computed_border_right_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-215) · [LMX adapter: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)


<a id="method-capi_e5a624529e0d35da"></a>
## `css_computed_border_right_style`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_right_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_right_style`](../document.lm2#L25871):**

```lm2
document\css\libcss\css_computed_border_right_style(input_style)
```

**C implementation:** [computed.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1118)

Source: [computed.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-446) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:446 (libcss: css_computed_border_right_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-446) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_87179eb7351cd6b1"></a>
## `css_computed_border_right_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS border-right-width; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned border-right-width dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_right_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_right_width`](../document.lm2#L25013):**

```lm2
document\css\libcss\css_computed_border_right_width(input_style input_length input_unit)
```

**C implementation:** [computed.c:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-430)

Source: [computed.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-167) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:167 (libcss: css_computed_border_right_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-167) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_8614575738748f5b"></a>
## `css_computed_border_spacing`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `hlength` | `@css_fixed` | Receives the horizontal numeric component of computed CSS border-spacing; its unit is returned separately. † |
| `hunit` | `@css_unit` | Receives the CSS unit associated with the returned border-spacing dimension. † |
| `vlength` | `@css_fixed` | Receives the vertical numeric component of computed CSS border-spacing; its unit is returned separately. † |
| `vunit` | `@css_unit` | Receives the CSS unit associated with the returned border-spacing dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_spacing ( const css_computed_style * style , css_fixed * hlength , css_unit * hunit , css_fixed * vlength , css_unit * vunit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_spacing`](../document.lm2#L25287):**

```lm2
document\css\libcss\css_computed_border_spacing(input_style input_hlength input_hunit input_vlength input_vunit)
```

**C implementation:** [computed.c:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-364)

Source: [computed.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-126) · [LMX adapter: document.lm2:25261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25261)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:126 (libcss: css_computed_border_spacing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-126) · [LMX adapter: document.lm2:25261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25261)


<a id="method-capi_907c27bafcd5e22a"></a>
## `css_computed_border_top_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `color` | `@css_color` | Receives the computed CSS border-top-color colour value. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_top_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_top_color`](../document.lm2#L24901):**

```lm2
document\css\libcss\css_computed_border_top_color(input_style input_color)
```

**C implementation:** [computed.c:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-647)

Source: [computed.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-211) · [LMX adapter: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:211 (libcss: css_computed_border_top_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-211) · [LMX adapter: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)


<a id="method-capi_fb978c63ada390a3"></a>
## `css_computed_border_top_style`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_top_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_top_style`](../document.lm2#L25876):**

```lm2
document\css\libcss\css_computed_border_top_style(input_style)
```

**C implementation:** [computed.c:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1113)

Source: [computed.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-443) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:443 (libcss: css_computed_border_top_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-443) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_d9c0a2fd9a8f56e2"></a>
## `css_computed_border_top_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS border-top-width; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned border-top-width dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_border_top_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_border_top_width`](../document.lm2#L25021):**

```lm2
document\css\libcss\css_computed_border_top_width(input_style input_length input_unit)
```

**C implementation:** [computed.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-424)

Source: [computed.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-163) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:163 (libcss: css_computed_border_top_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-163) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_4b8122c60dbd7531"></a>
## `css_computed_bottom`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS bottom; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned bottom dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_bottom ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_bottom`](../document.lm2#L25028):**

```lm2
document\css\libcss\css_computed_bottom(input_style input_length input_unit)
```

**C implementation:** [computed.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-560)

Source: [computed.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-203) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:203 (libcss: css_computed_bottom)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-203) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_3ba6ba5a12f344b9"></a>
## `css_computed_box_sizing`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_box_sizing ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_box_sizing`](../document.lm2#L25881):**

```lm2
document\css\libcss\css_computed_box_sizing(input_style)
```

**C implementation:** [computed.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-671)

Source: [computed.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-227) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:227 (libcss: css_computed_box_sizing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-227) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_939a37f458ac393b"></a>
## `css_computed_break_after`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_break_after ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_break_after`](../document.lm2#L25886):**

```lm2
document\css\libcss\css_computed_break_after(input_style)
```

**C implementation:** [computed.c:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-972)

Source: [computed.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-385) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:385 (libcss: css_computed_break_after)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-385) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_e3a8cdddc8394cea"></a>
## `css_computed_break_before`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_break_before ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_break_before`](../document.lm2#L25891):**

```lm2
document\css\libcss\css_computed_break_before(input_style)
```

**C implementation:** [computed.c:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-977)

Source: [computed.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-388) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:388 (libcss: css_computed_break_before)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-388) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_b7198fe807ac25b6"></a>
## `css_computed_break_inside`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_break_inside ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_break_inside`](../document.lm2#L25896):**

```lm2
document\css\libcss\css_computed_break_inside(input_style)
```

**C implementation:** [computed.c:982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-982)

Source: [computed.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-391) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:391 (libcss: css_computed_break_inside)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-391) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_2626f68cec4561a0"></a>
## `css_computed_caption_side`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_caption_side ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_caption_side`](../document.lm2#L25901):**

```lm2
document\css\libcss\css_computed_caption_side(input_style)
```

**C implementation:** [computed.c:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-734)

Source: [computed.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-268) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:268 (libcss: css_computed_caption_side)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-268) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_bcdcad5b71b006f5"></a>
## `css_computed_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_clear ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_clear`](../document.lm2#L25906):**

```lm2
document\css\libcss\css_computed_clear(input_style)
```

**C implementation:** [computed.c:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-887)

Source: [computed.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-330) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:330 (libcss: css_computed_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-330) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_45910c35c48ad55a"></a>
## `css_computed_clip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `rect` | `@css_computed_clip_rect` | Receives the clipping rectangle sides, units and automatic-side flags. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_clip ( const css_computed_style * style , css_computed_clip_rect * rect )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_clip`](../document.lm2#L24931):**

```lm2
document\css\libcss\css_computed_clip(input_style input_rect)
```

**C implementation:** [computed.c:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-400)

Source: [computed.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-147) · [LMX adapter: document.lm2:24924](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24924)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:147 (libcss: css_computed_clip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-147) · [LMX adapter: document.lm2:24924](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24924)


<a id="method-capi_077db7f2875e6d82"></a>
## `css_computed_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `color` | `@css_color` | Receives the computed CSS color colour value. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_color`](../document.lm2#L24907):**

```lm2
document\css\libcss\css_computed_color(input_style input_color)
```

**C implementation:** [computed.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-454)

Source: [computed.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-183) · [LMX adapter: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:183 (libcss: css_computed_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-183) · [LMX adapter: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)


<a id="method-capi_555951df40efa7cf"></a>
## `css_computed_column_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `column_count` | `@int32_t` | Receives the numeric value of the computed CSS column-count property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_column_count ( const css_computed_style * style , int32_t * column_count )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_column_count`](../document.lm2#L25299):**

```lm2
document\css\libcss\css_computed_column_count(input_style input_column_count)
```

**C implementation:** [computed.c:987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-987)

Source: [computed.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-394) · [LMX adapter: document.lm2:25292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25292)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:394 (libcss: css_computed_column_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-394) · [LMX adapter: document.lm2:25292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25292)


<a id="method-capi_7925b92ceb40ab97"></a>
## `css_computed_column_fill`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_column_fill ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_column_fill`](../document.lm2#L25911):**

```lm2
document\css\libcss\css_computed_column_fill(input_style)
```

**C implementation:** [computed.c:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-993)

Source: [computed.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-398) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:398 (libcss: css_computed_column_fill)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-398) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_39044cf8c064c97d"></a>
## `css_computed_column_gap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS column-gap; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned column-gap dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_column_gap ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_column_gap`](../document.lm2#L25036):**

```lm2
document\css\libcss\css_computed_column_gap(input_style input_length input_unit)
```

**C implementation:** [computed.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-998)

Source: [computed.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-401) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:401 (libcss: css_computed_column_gap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-401) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_37b6a1339cb0672d"></a>
## `css_computed_column_rule_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `color` | `@css_color` | Receives the computed CSS column-rule-color colour value. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_column_rule_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_column_rule_color`](../document.lm2#L24913):**

```lm2
document\css\libcss\css_computed_column_rule_color(input_style input_color)
```

**C implementation:** [computed.c:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1010)

Source: [computed.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-405) · [LMX adapter: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:405 (libcss: css_computed_column_rule_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-405) · [LMX adapter: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)


<a id="method-capi_cf069582bf9726bf"></a>
## `css_computed_column_rule_style`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_column_rule_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_column_rule_style`](../document.lm2#L25916):**

```lm2
document\css\libcss\css_computed_column_rule_style(input_style)
```

**C implementation:** [computed.c:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1022)

Source: [computed.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-409) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:409 (libcss: css_computed_column_rule_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-409) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_51bbe120cad17832"></a>
## `css_computed_column_rule_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS column-rule-width; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned column-rule-width dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_column_rule_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_column_rule_width`](../document.lm2#L25044):**

```lm2
document\css\libcss\css_computed_column_rule_width(input_style input_length input_unit)
```

**C implementation:** [computed.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1027)

Source: [computed.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-412) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:412 (libcss: css_computed_column_rule_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-412) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_929e9fa2233bf63e"></a>
## `css_computed_column_span`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_column_span ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_column_span`](../document.lm2#L25921):**

```lm2
document\css\libcss\css_computed_column_span(input_style)
```

**C implementation:** [computed.c:1041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1041)

Source: [computed.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-416) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:416 (libcss: css_computed_column_span)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-416) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_bd4f832aa4197d4c"></a>
## `css_computed_column_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS column-width; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned column-width dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_column_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_column_width`](../document.lm2#L25052):**

```lm2
document\css\libcss\css_computed_column_width(input_style input_length input_unit)
```

**C implementation:** [computed.c:1046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1046)

Source: [computed.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-419) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:419 (libcss: css_computed_column_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-419) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_a11fe91bde69df2b"></a>
## `css_computed_content`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `content` | `const: @@css_computed_content_item` | Receives the computed generated-content item list, such as strings, images and counters. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_content ( const css_computed_style * style , const css_computed_content_item * * content )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_content`](../document.lm2#L25356):**

```lm2
document\css\libcss\css_computed_content(input_style input_content)
```

**C implementation:** [computed.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-406)

Source: [computed.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-151) · [LMX adapter: document.lm2:25348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25348)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:151 (libcss: css_computed_content)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-151) · [LMX adapter: document.lm2:25348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25348)


<a id="method-capi_3949bd2169abdc6a"></a>
## `css_computed_counter_increment`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `counters` | `const: @@css_computed_counter` | Receives the counter names and numeric adjustments/resets of the computed CSS counter property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_counter_increment ( const css_computed_style * style , const css_computed_counter * * counters )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_counter_increment`](../document.lm2#L25369):**

```lm2
document\css\libcss\css_computed_counter_increment(input_style input_counters)
```

**C implementation:** [computed.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-382)

Source: [computed.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-135) · [LMX adapter: document.lm2:25361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25361)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:135 (libcss: css_computed_counter_increment)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-135) · [LMX adapter: document.lm2:25361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25361)


<a id="method-capi_e473c445e6b32615"></a>
## `css_computed_counter_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `counters` | `const: @@css_computed_counter` | Receives the counter names and numeric adjustments/resets of the computed CSS counter property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_counter_reset ( const css_computed_style * style , const css_computed_counter * * counters )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_counter_reset`](../document.lm2#L25376):**

```lm2
document\css\libcss\css_computed_counter_reset(input_style input_counters)
```

**C implementation:** [computed.c:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-388)

Source: [computed.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-139) · [LMX adapter: document.lm2:25361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25361)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:139 (libcss: css_computed_counter_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-139) · [LMX adapter: document.lm2:25361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25361)


<a id="method-capi_1555b9cfa5e0d0bc"></a>
## `css_computed_cursor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `urls` | `@@@lwc_string` | Receives the cursor-image URL list from the computed CSS cursor property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_cursor ( const css_computed_style * style , lwc_string * * * urls )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_cursor`](../document.lm2#L25429):**

```lm2
document\css\libcss\css_computed_cursor(input_style input_urls)
```

**C implementation:** [computed.c:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-394)

Source: [computed.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-143) · [LMX adapter: document.lm2:25422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25422)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:143 (libcss: css_computed_cursor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-143) · [LMX adapter: document.lm2:25422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25422)


<a id="method-capi_f0c2dc39f3745dc3"></a>
## `css_computed_direction`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_direction ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_direction`](../document.lm2#L25926):**

```lm2
document\css\libcss\css_computed_direction(input_style)
```

**C implementation:** [computed.c:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-739)

Source: [computed.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-271) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:271 (libcss: css_computed_direction)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-271) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_f2e12e301a92e3fd"></a>
## `css_computed_display`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `root` | `native_bool` | Whether the queried element is the document root, affecting computed display fix-up. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_display ( const css_computed_style * style , bool root )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_display`](../document.lm2#L24809):**

```lm2
document\css\libcss\css_computed_display(input_style input_root)
```

**C implementation:** [computed.c:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1052)

Source: [computed.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-427) · [LMX adapter: document.lm2:24802](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24802)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:427 (libcss: css_computed_display)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-427) · [LMX adapter: document.lm2:24802](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24802)


<a id="method-capi_2d28df76be62e36d"></a>
## `css_computed_display_static`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_display_static ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_display_static`](../document.lm2#L25931):**

```lm2
document\css\libcss\css_computed_display_static(input_style)
```

**C implementation:** [computed.c:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1092)

Source: [computed.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-430) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:430 (libcss: css_computed_display_static)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-430) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_b4efa8165fab9328"></a>
## `css_computed_empty_cells`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_empty_cells ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_empty_cells`](../document.lm2#L25936):**

```lm2
document\css\libcss\css_computed_empty_cells(input_style)
```

**C implementation:** [computed.c:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-821)

Source: [computed.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-307) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:307 (libcss: css_computed_empty_cells)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-307) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_706627dc2811a6e4"></a>
## `css_computed_fill_opacity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `fill_opacity` | `@css_fixed` | Receives the numeric value of the computed CSS fill-opacity property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_fill_opacity ( const css_computed_style * style , css_fixed * fill_opacity )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_fill_opacity`](../document.lm2#L24943):**

```lm2
document\css\libcss\css_computed_fill_opacity(input_style input_fill_opacity)
```

**C implementation:** [computed.c:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-937)

Source: [computed.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-362) · [LMX adapter: document.lm2:24936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24936)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:362 (libcss: css_computed_fill_opacity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-362) · [LMX adapter: document.lm2:24936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24936)


<a id="method-capi_0a51c432d9732be4"></a>
## `css_computed_flex_basis`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS flex-basis; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned flex-basis dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_flex_basis ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_flex_basis`](../document.lm2#L25060):**

```lm2
document\css\libcss\css_computed_flex_basis(input_style input_length input_unit)
```

**C implementation:** [computed.c:1215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1215)

Source: [computed.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-505) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:505 (libcss: css_computed_flex_basis)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-505) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_ec9c11a060b2f9f7"></a>
## `css_computed_flex_direction`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_flex_direction ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_flex_direction`](../document.lm2#L25941):**

```lm2
document\css\libcss\css_computed_flex_direction(input_style)
```

**C implementation:** [computed.c:1221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1221)

Source: [computed.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-510) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:510 (libcss: css_computed_flex_direction)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-510) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_6b451636e7a028d7"></a>
## `css_computed_flex_grow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `number` | `@css_fixed` | Receives the numeric value of the computed CSS flex-grow property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_flex_grow ( const css_computed_style * style , css_fixed * number )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_flex_grow`](../document.lm2#L24954):**

```lm2
document\css\libcss\css_computed_flex_grow(input_style input_number)
```

**C implementation:** [computed.c:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1226)

Source: [computed.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-513) · [LMX adapter: document.lm2:24947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24947)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:513 (libcss: css_computed_flex_grow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-513) · [LMX adapter: document.lm2:24947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24947)


<a id="method-capi_d88d157253acfde2"></a>
## `css_computed_flex_shrink`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `number` | `@css_fixed` | Receives the numeric value of the computed CSS flex-shrink property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_flex_shrink ( const css_computed_style * style , css_fixed * number )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_flex_shrink`](../document.lm2#L24960):**

```lm2
document\css\libcss\css_computed_flex_shrink(input_style input_number)
```

**C implementation:** [computed.c:1232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1232)

Source: [computed.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-517) · [LMX adapter: document.lm2:24947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24947)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:517 (libcss: css_computed_flex_shrink)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-517) · [LMX adapter: document.lm2:24947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24947)


<a id="method-capi_180e044cf9db5661"></a>
## `css_computed_flex_wrap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_flex_wrap ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_flex_wrap`](../document.lm2#L25946):**

```lm2
document\css\libcss\css_computed_flex_wrap(input_style)
```

**C implementation:** [computed.c:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1238)

Source: [computed.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-521) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:521 (libcss: css_computed_flex_wrap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-521) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_2f2045241c1ad7c0"></a>
## `css_computed_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_float ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_float`](../document.lm2#L25951):**

```lm2
document\css\libcss\css_computed_float(input_style)
```

**C implementation:** [computed.c:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-826)

Source: [computed.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-310) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:310 (libcss: css_computed_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-310) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_8fbe70a866e2a503"></a>
## `css_computed_font_family`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `names` | `@@@lwc_string` | Receives the ordered font-family names from the computed CSS font-family property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_font_family ( const css_computed_style * style , lwc_string * * * names )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_font_family`](../document.lm2#L25406):**

```lm2
document\css\libcss\css_computed_font_family(input_style input_names)
```

**C implementation:** [computed.c:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1107)

Source: [computed.h:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-439) · [LMX adapter: document.lm2:25399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25399)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:439 (libcss: css_computed_font_family)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-439) · [LMX adapter: document.lm2:25399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25399)


<a id="method-capi_e0ecc82770deb999"></a>
## `css_computed_font_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS font-size; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned font-size dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_font_size ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_font_size`](../document.lm2#L25068):**

```lm2
document\css\libcss\css_computed_font_size(input_style input_length input_unit)
```

**C implementation:** [computed.c:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-418)

Source: [computed.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-159) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:159 (libcss: css_computed_font_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-159) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_d5f03bac5f2ed943"></a>
## `css_computed_font_style`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_font_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_font_style`](../document.lm2#L25956):**

```lm2
document\css\libcss\css_computed_font_style(input_style)
```

**C implementation:** [computed.c:839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-839)

Source: [computed.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-316) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:316 (libcss: css_computed_font_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-316) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_ed42d0741c6d2334"></a>
## `css_computed_font_variant`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_font_variant ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_font_variant`](../document.lm2#L25961):**

```lm2
document\css\libcss\css_computed_font_variant(input_style)
```

**C implementation:** [computed.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1097)

Source: [computed.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-433) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:433 (libcss: css_computed_font_variant)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-433) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_cfd99f8008d17782"></a>
## `css_computed_font_weight`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_font_weight ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_font_weight`](../document.lm2#L25966):**

```lm2
document\css\libcss\css_computed_font_weight(input_style)
```

**C implementation:** [computed.c:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1133)

Source: [computed.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-455) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:455 (libcss: css_computed_font_weight)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-455) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_e25444f6455746ef"></a>
## `css_computed_format_list_style`

Format a value into a text string controled by a list style

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | [in] The computed style to use for formatting |
| `value` | `int` | [in] The value to format |
| `buffer` | `@char` | [out] The buffer to recive the formatted result |
| `buffer_length` | `size_t` | [in] The length of the buffer |
| `format_length` | `@size_t` | [out] The complete length of the formatted result which may exceed buffer_length in which case the buffer data will not be complete. |

**LMX result type:** `css_error`.

```c
css_error css_computed_format_list_style ( const css_computed_style * style , int value , char * buffer , size_t buffer_length , size_t * format_length )
```

**Result:** CSS_OK on success and the buffer and format_length updated

**Call shape [`css_computed_format_list_style`](../document.lm2#L24797):**

```lm2
document\css\libcss\css_computed_format_list_style(input_style input_value input_buffer input_buffer_length input_format_length)
```

<details>
<summary>Details from the library documentation</summary>

exported interface defined in select.h

</details>

**C implementation:** [format_list_style.c:1192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fformat_list_style.c&lang=en#line-1192)

Source: [format_list_style.c:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fformat_list_style.c&lang=en#line-1191) · [computed.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-92) · [LMX adapter: document.lm2:24781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24781) · [computed.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-104) · [LMX adapter: document.lm2:24781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24781)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:104 (libcss: css_computed_format_list_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-104) · [LMX adapter: document.lm2:24781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24781)


<a id="method-capi_2d601333ca5cdb21"></a>
## `css_computed_height`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS height; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned height dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_height`](../document.lm2#L25075):**

```lm2
document\css\libcss\css_computed_height(input_style input_length input_unit)
```

**C implementation:** [computed.c:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-676)

Source: [computed.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-230) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:230 (libcss: css_computed_height)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-230) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_b34dc0eb3875bba6"></a>
## `css_computed_justify_content`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_justify_content ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_justify_content`](../document.lm2#L25971):**

```lm2
document\css\libcss\css_computed_justify_content(input_style)
```

**C implementation:** [computed.c:1243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1243)

Source: [computed.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-524) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:524 (libcss: css_computed_justify_content)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-524) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_0e15381201183947"></a>
## `css_computed_left`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS left; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned left dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_left ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_left`](../document.lm2#L25082):**

```lm2
document\css\libcss\css_computed_left(input_style input_length input_unit)
```

**C implementation:** [computed.c:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-598)

Source: [computed.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-207) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:207 (libcss: css_computed_left)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-207) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_978188605ba42988"></a>
## `css_computed_letter_spacing`

*************************************************************************** Property accessors * ****************************************************************************

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS letter-spacing; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned letter-spacing dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_letter_spacing ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_letter_spacing`](../document.lm2#L25092):**

```lm2
document\css\libcss\css_computed_letter_spacing(input_style input_length input_unit)
```

**C implementation:** [computed.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-339)

Source: [computed.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-334) · [computed.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-111) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987) · [computed.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-115) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987) · [computed.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-334) · [computed.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-111) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:115 (libcss: css_computed_letter_spacing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-115) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_d4c1d50bbda43084"></a>
## `css_computed_line_height`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS line-height; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned line-height dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_line_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_line_height`](../document.lm2#L25100):**

```lm2
document\css\libcss\css_computed_line_height(input_style input_length input_unit)
```

**C implementation:** [computed.c:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-682)

Source: [computed.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-234) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:234 (libcss: css_computed_line_height)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-234) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_7b19aecef074f4ec"></a>
## `css_computed_list_style_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `url` | `@@lwc_string` | Receives the image URL stored in the computed CSS property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_list_style_image ( const css_computed_style * style , lwc_string * * url )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_list_style_image`](../document.lm2#L25394):**

```lm2
document\css\libcss\css_computed_list_style_image(input_style input_url)
```

**C implementation:** [computed.c:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-460)

Source: [computed.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-187) · [LMX adapter: document.lm2:25381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25381)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:187 (libcss: css_computed_list_style_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-187) · [LMX adapter: document.lm2:25381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25381)


<a id="method-capi_3feeb693ea11d685"></a>
## `css_computed_list_style_position`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_list_style_position ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_list_style_position`](../document.lm2#L25976):**

```lm2
document\css\libcss\css_computed_list_style_position(input_style)
```

**C implementation:** [computed.c:1163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1163)

Source: [computed.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-473) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:473 (libcss: css_computed_list_style_position)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-473) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_5acda1e1e09c6338"></a>
## `css_computed_list_style_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_list_style_type ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_list_style_type`](../document.lm2#L25981):**

```lm2
document\css\libcss\css_computed_list_style_type(input_style)
```

**C implementation:** [computed.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1138)

Source: [computed.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-458) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:458 (libcss: css_computed_list_style_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-458) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_d850f76876251c6f"></a>
## `css_computed_margin_bottom`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS margin-bottom; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned margin-bottom dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_margin_bottom ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_margin_bottom`](../document.lm2#L25108):**

```lm2
document\css\libcss\css_computed_margin_bottom(input_style input_length input_unit)
```

**C implementation:** [computed.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-712)

Source: [computed.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-254) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:254 (libcss: css_computed_margin_bottom)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-254) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_11bf1fa480f71350"></a>
## `css_computed_margin_left`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS margin-left; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned margin-left dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_margin_left ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_margin_left`](../document.lm2#L25116):**

```lm2
document\css\libcss\css_computed_margin_left(input_style input_length input_unit)
```

**C implementation:** [computed.c:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-718)

Source: [computed.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-258) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:258 (libcss: css_computed_margin_left)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-258) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_427ee470c36d7a2b"></a>
## `css_computed_margin_right`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS margin-right; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned margin-right dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_margin_right ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_margin_right`](../document.lm2#L25124):**

```lm2
document\css\libcss\css_computed_margin_right(input_style input_length input_unit)
```

**C implementation:** [computed.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-706)

Source: [computed.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-250) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:250 (libcss: css_computed_margin_right)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-250) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_d80a55932e4195f6"></a>
## `css_computed_margin_top`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS margin-top; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned margin-top dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_margin_top ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_margin_top`](../document.lm2#L25132):**

```lm2
document\css\libcss\css_computed_margin_top(input_style input_length input_unit)
```

**C implementation:** [computed.c:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-700)

Source: [computed.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-246) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:246 (libcss: css_computed_margin_top)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-246) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_251e5b2d31c3aa2d"></a>
## `css_computed_max_height`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS max-height; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned max-height dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_max_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_max_height`](../document.lm2#L25140):**

```lm2
document\css\libcss\css_computed_max_height(input_style input_length input_unit)
```

**C implementation:** [computed.c:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-744)

Source: [computed.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-274) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:274 (libcss: css_computed_max_height)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-274) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_21467ef9da445572"></a>
## `css_computed_max_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS max-width; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned max-width dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_max_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_max_width`](../document.lm2#L25148):**

```lm2
document\css\libcss\css_computed_max_width(input_style input_length input_unit)
```

**C implementation:** [computed.c:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-750)

Source: [computed.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-278) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:278 (libcss: css_computed_max_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-278) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_86b67ba2c7176de2"></a>
## `css_computed_min_height`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS min-height; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned min-height dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_min_height ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_min_height`](../document.lm2#L25156):**

```lm2
document\css\libcss\css_computed_min_height(input_style input_length input_unit)
```

**C implementation:** [computed.c:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-844)

Source: [computed.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-319) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:319 (libcss: css_computed_min_height)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-319) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_56d680a3572bfb45"></a>
## `css_computed_min_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS min-width; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned min-width dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_min_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_min_width`](../document.lm2#L25164):**

```lm2
document\css\libcss\css_computed_min_width(input_style input_length input_unit)
```

**C implementation:** [computed.c:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-863)

Source: [computed.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-323) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:323 (libcss: css_computed_min_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-323) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_73b45efb3af53c48"></a>
## `css_computed_opacity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `opacity` | `@css_fixed` | Receives the numeric value of the computed CSS opacity property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_opacity ( const css_computed_style * style , css_fixed * opacity )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_opacity`](../document.lm2#L24971):**

```lm2
document\css\libcss\css_computed_opacity(input_style input_opacity)
```

**C implementation:** [computed.c:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-931)

Source: [computed.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-358) · [LMX adapter: document.lm2:24964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24964)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:358 (libcss: css_computed_opacity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-358) · [LMX adapter: document.lm2:24964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24964)


<a id="method-capi_2149a281cbf7803f"></a>
## `css_computed_order`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `order` | `@int32_t` | Receives the numeric value of the computed CSS order property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_order ( const css_computed_style * style , int32_t * order )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_order`](../document.lm2#L25310):**

```lm2
document\css\libcss\css_computed_order(input_style input_order)
```

**C implementation:** [computed.c:1248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1248)

Source: [computed.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-527) · [LMX adapter: document.lm2:25303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25303)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:527 (libcss: css_computed_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-527) · [LMX adapter: document.lm2:25303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25303)


<a id="method-capi_d524ffb05f9a8af6"></a>
## `css_computed_orphans`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `orphans` | `@int32_t` | Receives the numeric value of the computed CSS orphans property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_orphans ( const css_computed_style * style , int32_t * orphans )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_orphans`](../document.lm2#L25321):**

```lm2
document\css\libcss\css_computed_orphans(input_style input_orphans)
```

**C implementation:** [computed.c:1188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1188)

Source: [computed.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-488) · [LMX adapter: document.lm2:25314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25314)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:488 (libcss: css_computed_orphans)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-488) · [LMX adapter: document.lm2:25314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25314)


<a id="method-capi_03bd466568cbad08"></a>
## `css_computed_outline_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `color` | `@css_color` | Receives the computed CSS outline-color colour value. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_outline_color ( const css_computed_style * style , css_color * color )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_outline_color`](../document.lm2#L24919):**

```lm2
document\css\libcss\css_computed_outline_color(input_style input_color)
```

**C implementation:** [computed.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-345)

Source: [computed.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-119) · [LMX adapter: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:119 (libcss: css_computed_outline_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-119) · [LMX adapter: document.lm2:24870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24870)


<a id="method-capi_f4337afff33c482a"></a>
## `css_computed_outline_style`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_outline_style ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_outline_style`](../document.lm2#L25986):**

```lm2
document\css\libcss\css_computed_outline_style(input_style)
```

**C implementation:** [computed.c:1143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1143)

Source: [computed.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-461) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:461 (libcss: css_computed_outline_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-461) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_51fa364151477df3"></a>
## `css_computed_outline_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS outline-width; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned outline-width dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_outline_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_outline_width`](../document.lm2#L25172):**

```lm2
document\css\libcss\css_computed_outline_width(input_style input_length input_unit)
```

**C implementation:** [computed.c:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-351)

Source: [computed.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-122) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:122 (libcss: css_computed_outline_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-122) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_14a1395eb7095fc1"></a>
## `css_computed_overflow_x`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_overflow_x ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_overflow_x`](../document.lm2#L25991):**

```lm2
document\css\libcss\css_computed_overflow_x(input_style)
```

**C implementation:** [computed.c:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-916)

Source: [computed.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-349) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:349 (libcss: css_computed_overflow_x)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-349) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_4d00ac3da1001fdf"></a>
## `css_computed_overflow_y`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_overflow_y ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_overflow_y`](../document.lm2#L25996):**

```lm2
document\css\libcss\css_computed_overflow_y(input_style)
```

**C implementation:** [computed.c:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-921)

Source: [computed.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-352) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:352 (libcss: css_computed_overflow_y)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-352) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_ea28883186608fb6"></a>
## `css_computed_padding_bottom`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS padding-bottom; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned padding-bottom dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_padding_bottom ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_padding_bottom`](../document.lm2#L25180):**

```lm2
document\css\libcss\css_computed_padding_bottom(input_style input_length input_unit)
```

**C implementation:** [computed.c:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-904)

Source: [computed.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-341) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:341 (libcss: css_computed_padding_bottom)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-341) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_157eff0bf3c8a666"></a>
## `css_computed_padding_left`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS padding-left; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned padding-left dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_padding_left ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_padding_left`](../document.lm2#L25188):**

```lm2
document\css\libcss\css_computed_padding_left(input_style input_length input_unit)
```

**C implementation:** [computed.c:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-910)

Source: [computed.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-345) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:345 (libcss: css_computed_padding_left)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-345) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_a47d359787ba5b78"></a>
## `css_computed_padding_right`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS padding-right; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned padding-right dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_padding_right ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_padding_right`](../document.lm2#L25196):**

```lm2
document\css\libcss\css_computed_padding_right(input_style input_length input_unit)
```

**C implementation:** [computed.c:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-898)

Source: [computed.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-337) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:337 (libcss: css_computed_padding_right)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-337) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_5b0c98a5cfe15718"></a>
## `css_computed_padding_top`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS padding-top; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned padding-top dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_padding_top ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_padding_top`](../document.lm2#L25204):**

```lm2
document\css\libcss\css_computed_padding_top(input_style input_length input_unit)
```

**C implementation:** [computed.c:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-892)

Source: [computed.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-333) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:333 (libcss: css_computed_padding_top)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-333) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_e373f21ebf9cd16c"></a>
## `css_computed_page_break_after`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_page_break_after ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_page_break_after`](../document.lm2#L26001):**

```lm2
document\css\libcss\css_computed_page_break_after(input_style)
```

**C implementation:** [computed.c:1173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1173)

Source: [computed.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-479) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:479 (libcss: css_computed_page_break_after)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-479) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_daecb92acb9cc04b"></a>
## `css_computed_page_break_before`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_page_break_before ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_page_break_before`](../document.lm2#L26006):**

```lm2
document\css\libcss\css_computed_page_break_before(input_style)
```

**C implementation:** [computed.c:1178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1178)

Source: [computed.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-482) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:482 (libcss: css_computed_page_break_before)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-482) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_85d1ac9ba3169d73"></a>
## `css_computed_page_break_inside`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_page_break_inside ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_page_break_inside`](../document.lm2#L26011):**

```lm2
document\css\libcss\css_computed_page_break_inside(input_style)
```

**C implementation:** [computed.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1183)

Source: [computed.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-485) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:485 (libcss: css_computed_page_break_inside)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-485) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_3608aea2c7af298e"></a>
## `css_computed_position`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_position ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_position`](../document.lm2#L26016):**

```lm2
document\css\libcss\css_computed_position(input_style)
```

**C implementation:** [computed.c:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-926)

Source: [computed.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-355) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:355 (libcss: css_computed_position)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-355) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_168e069844c55cc9"></a>
## `css_computed_quotes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `quotes` | `@@@lwc_string` | Receives the opening/closing quote-string pairs from the computed CSS quotes property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_quotes ( const css_computed_style * style , lwc_string * * * quotes )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_quotes`](../document.lm2#L25418):**

```lm2
document\css\libcss\css_computed_quotes(input_style input_quotes)
```

**C implementation:** [computed.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-466)

Source: [computed.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-191) · [LMX adapter: document.lm2:25410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25410)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:191 (libcss: css_computed_quotes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-191) · [LMX adapter: document.lm2:25410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25410)


<a id="method-capi_0d0092a1c6adbca3"></a>
## `css_computed_right`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS right; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned right dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_right ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_right`](../document.lm2#L25211):**

```lm2
document\css\libcss\css_computed_right(input_style input_length input_unit)
```

**C implementation:** [computed.c:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-511)

Source: [computed.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-199) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:199 (libcss: css_computed_right)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-199) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_77daa26727cc4206"></a>
## `css_computed_row_gap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS row-gap; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned row-gap dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_row_gap ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_row_gap`](../document.lm2#L25218):**

```lm2
document\css\libcss\css_computed_row_gap(input_style input_length input_unit)
```

**C implementation:** [computed.c:1004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1004)

Source: [computed.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-423) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:423 (libcss: css_computed_row_gap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-423) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_132ec53bd8cd6762"></a>
## `css_computed_stroke_opacity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `stroke_opacity` | `@css_fixed` | Receives the numeric value of the computed CSS stroke-opacity property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_stroke_opacity ( const css_computed_style * style , css_fixed * stroke_opacity )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_stroke_opacity`](../document.lm2#L24982):**

```lm2
document\css\libcss\css_computed_stroke_opacity(input_style input_stroke_opacity)
```

**C implementation:** [computed.c:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-943)

Source: [computed.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-366) · [LMX adapter: document.lm2:24975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24975)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:366 (libcss: css_computed_stroke_opacity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-366) · [LMX adapter: document.lm2:24975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24975)


<a id="method-capi_3ea89517dc21e917"></a>
## `css_computed_style_compose`

Compose two computed styles

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parent` | `const: @css_computed_style` | Parent style |
| `child` | `const: @css_computed_style` | Child style |
| `unit_ctx` | `const: @css_unit_ctx` | Environment used to resolve CSS units, including viewport dimensions and font-size context. † |
| `result` | `@@css_computed_style` | Updated to point to new composed style Ownership passed to client. |

**LMX result type:** `css_error`.

```c
css_error css_computed_style_compose ( const css_computed_style * restrict parent , const css_computed_style * restrict child , const css_unit_ctx * unit_ctx , css_computed_style * * restrict result )
```

**Result:** CSS_OK on success, appropriate error otherwise.

**Call shape [`css_computed_style_compose`](../document.lm2#L24776):**

```lm2
document\css\libcss\css_computed_style_compose(input_parent input_child input_unit_ctx input_result)
```

<details>
<summary>Details from the library documentation</summary>

pre: `parent` is a fully composed style (thus has no inherited properties)

</details>

**C implementation:** [computed.c:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-296)

Source: [computed.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-283) · [computed.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-82) · [LMX adapter: document.lm2:24762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24762) · [computed.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-283)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:82 (libcss: css_computed_style_compose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-82) · [LMX adapter: document.lm2:24762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24762)


<a id="method-capi_e1188fc0ff751cdc"></a>
## `css_computed_style_destroy`

Destroy a computed style

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@css_computed_style` | Style to destroy |

**LMX result type:** `css_error`.

```c
css_error css_computed_style_destroy ( css_computed_style * style )
```

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_computed_style_destroy`](../document.lm2#L26112):**

```lm2
document\css\libcss\css_computed_style_destroy(input_style)
```

**C implementation:** [computed.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-107)

Source: [computed.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-101) · [computed.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-80) · [LMX adapter: document.lm2:26105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26105)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:80 (libcss: css_computed_style_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-80) · [LMX adapter: document.lm2:26105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26105)


<a id="method-capi_441e9ecffe40cfe9"></a>
## `css_computed_table_layout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_table_layout ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_table_layout`](../document.lm2#L26021):**

```lm2
document\css\libcss\css_computed_table_layout(input_style)
```

**C implementation:** [computed.c:1148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1148)

Source: [computed.h:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-464) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:464 (libcss: css_computed_table_layout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-464) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_89fa87ae5ebce5b1"></a>
## `css_computed_text_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_text_align ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_text_align`](../document.lm2#L26026):**

```lm2
document\css\libcss\css_computed_text_align(input_style)
```

**C implementation:** [computed.c:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1168)

Source: [computed.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-476) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:476 (libcss: css_computed_text_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-476) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_8b6397b6cfb44710"></a>
## `css_computed_text_decoration`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_text_decoration ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_text_decoration`](../document.lm2#L26031):**

```lm2
document\css\libcss\css_computed_text_decoration(input_style)
```

**C implementation:** [computed.c:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1102)

Source: [computed.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-436) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:436 (libcss: css_computed_text_decoration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-436) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_16ed1c995a3faf6f"></a>
## `css_computed_text_indent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS text-indent; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned text-indent dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_text_indent ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_text_indent`](../document.lm2#L25226):**

```lm2
document\css\libcss\css_computed_text_indent(input_style input_length input_unit)
```

**C implementation:** [computed.c:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-954)

Source: [computed.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-373) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:373 (libcss: css_computed_text_indent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-373) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_5b10913bf6b5f5a0"></a>
## `css_computed_text_transform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_text_transform ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_text_transform`](../document.lm2#L26036):**

```lm2
document\css\libcss\css_computed_text_transform(input_style)
```

**C implementation:** [computed.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-949)

Source: [computed.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-370) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:370 (libcss: css_computed_text_transform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-370) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_853c7b6b9ea19a1f"></a>
## `css_computed_top`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS top; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned top dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_top ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_top`](../document.lm2#L25233):**

```lm2
document\css\libcss\css_computed_top(input_style input_length input_unit)
```

**C implementation:** [computed.c:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-472)

Source: [computed.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-195) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:195 (libcss: css_computed_top)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-195) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_cccaefa3af2bbf9c"></a>
## `css_computed_unicode_bidi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_unicode_bidi ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_unicode_bidi`](../document.lm2#L26041):**

```lm2
document\css\libcss\css_computed_unicode_bidi(input_style)
```

**C implementation:** [computed.c:1153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1153)

Source: [computed.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-467) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:467 (libcss: css_computed_unicode_bidi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-467) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_cc009cefda557394"></a>
## `css_computed_vertical_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS vertical-align; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned vertical-align dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_vertical_align ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_vertical_align`](../document.lm2#L25241):**

```lm2
document\css\libcss\css_computed_vertical_align(input_style input_length input_unit)
```

**C implementation:** [computed.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-412)

Source: [computed.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-155) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:155 (libcss: css_computed_vertical_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-155) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_98aec801991de0e3"></a>
## `css_computed_visibility`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_visibility ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_visibility`](../document.lm2#L26046):**

```lm2
document\css\libcss\css_computed_visibility(input_style)
```

<a id="worked-capi_98aec801991de0e3"></a>
**LMX example · `css_computed_visibility`**

Compare the result of `css_computed_visibility` with a reference value `expected` of the same type.

```lm2
uint8_t: observed := document\css\libcss\css_computed_visibility(style)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [computed.c:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1158)

Source: [computed.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-470) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:470 (libcss: css_computed_visibility)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-470) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_bc15e74a25dbe04c"></a>
## `css_computed_white_space`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_white_space ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_white_space`](../document.lm2#L26051):**

```lm2
document\css\libcss\css_computed_white_space(input_style)
```

**C implementation:** [computed.c:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-960)

Source: [computed.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-377) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:377 (libcss: css_computed_white_space)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-377) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_637bcd8095608069"></a>
## `css_computed_widows`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `widows` | `@int32_t` | Receives the numeric value of the computed CSS widows property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_widows ( const css_computed_style * style , int32_t * widows )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_widows`](../document.lm2#L25332):**

```lm2
document\css\libcss\css_computed_widows(input_style input_widows)
```

**C implementation:** [computed.c:1194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-1194)

Source: [computed.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-492) · [LMX adapter: document.lm2:25325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25325)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:492 (libcss: css_computed_widows)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-492) · [LMX adapter: document.lm2:25325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25325)


<a id="method-capi_596a5dc5062839e0"></a>
## `css_computed_width`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS width; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned width dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_width ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_width`](../document.lm2#L25248):**

```lm2
document\css\libcss\css_computed_width(input_style input_length input_unit)
```

**C implementation:** [computed.c:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-807)

Source: [computed.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-304) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:304 (libcss: css_computed_width)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-304) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_e0caeb8b00940f70"></a>
## `css_computed_width_px`

Get the width property value in device pixels.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | [in] A computed style. |
| `unit_ctx` | `const: @css_unit_ctx` | [in] Unit conversion context. |
| `available_px` | `int` | [in] The available width in pixels. |
| `px_out` | `@int` | [out] Returns width in pixels if and only if the call returns CSS_WIDTH_SET. |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_width_px ( const css_computed_style * style , const css_unit_ctx * unit_ctx , int available_px , int * px_out )
```

**Result:** CSS_WIDTH_SET or CSS_WIDTH_AUTO.

**Call shape [`css_computed_width_px`](../document.lm2#L24865):**

```lm2
document\css\libcss\css_computed_width_px(input_style input_unit_ctx input_available_px input_px_out)
```

<a id="worked-capi_e0caeb8b00940f70"></a>
**LMX example · `css_computed_width_px`**

Compare the result of `css_computed_width_px` with a threshold of 16, including the boundary.

```lm2
uint8_t: measured := document\css\libcss\css_computed_width_px(style unit_ctx available_px px_out)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

<details>
<summary>Details from the library documentation</summary>

note: If available_px is set to a negative number (invalid) then,
if the computation would have required a valid available
width, it will return CSS_WIDTH_AUTO.

This will resolve `calc()` expressions to used values.

</details>

**C implementation:** [computed.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-756)

Source: [computed.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-282) · [LMX adapter: document.lm2:24852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24852) · [computed.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-298) · [LMX adapter: document.lm2:24852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24852)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:298 (libcss: css_computed_width_px)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-298) · [LMX adapter: document.lm2:24852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24852)


<a id="method-capi_45aac5a3de0e3522"></a>
## `css_computed_word_spacing`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `length` | `@css_fixed` | Receives the numeric component of computed CSS word-spacing; its unit is returned separately. † |
| `unit` | `@css_unit` | Receives the CSS unit associated with the returned word-spacing dimension. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_word_spacing ( const css_computed_style * style , css_fixed * length , css_unit * unit )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_word_spacing`](../document.lm2#L25256):**

```lm2
document\css\libcss\css_computed_word_spacing(input_style input_length input_unit)
```

**C implementation:** [computed.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-371)

Source: [computed.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-131) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:131 (libcss: css_computed_word_spacing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-131) · [LMX adapter: document.lm2:24987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24987)


<a id="method-capi_2075d58ced58983f"></a>
## `css_computed_writing_mode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_writing_mode ( const css_computed_style * style )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_writing_mode`](../document.lm2#L26056):**

```lm2
document\css\libcss\css_computed_writing_mode(input_style)
```

**C implementation:** [computed.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-377)

Source: [computed.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-313) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:313 (libcss: css_computed_writing_mode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-313) · [LMX adapter: document.lm2:25826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25826)


<a id="method-capi_baf343d3301bd45c"></a>
## `css_computed_z_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | Computed CSS style containing resolved property values. † |
| `z_index` | `@int32_t` | Receives the numeric value of the computed CSS z-index property. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_computed_z_index ( const css_computed_style * style , int32_t * z_index )
```

**Native result:** `uint8_t`.

**Call shape [`css_computed_z_index`](../document.lm2#L25343):**

```lm2
document\css\libcss\css_computed_z_index(input_style input_z_index)
```

**C implementation:** [computed.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fcomputed.c&lang=en#line-694)

Source: [computed.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-242) · [LMX adapter: document.lm2:25336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25336)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: computed.h:242 (libcss: css_computed_z_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fcomputed.h&lang=en#line-242) · [LMX adapter: document.lm2:25336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25336)


<a id="method-capi_baa366239306685c"></a>
## `css_divide_fixed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: css_fixed` | Left fixed-point operand of the division. † |
| `y` | `const: css_fixed` | Right fixed-point operand of the division. † |

**LMX result type:** `css_fixed`.

```c
static inline css_fixed css_divide_fixed ( const css_fixed x , const css_fixed y )
```

**Native result:** `css_fixed`.

**Call shape [`css_divide_fixed`](../document.lm2#L24461):**

```lm2
document\css\libcss\css_divide_fixed(input_x input_y)
```

**Implementation in header:** [fpmath.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-55) · [LMX adapter: document.lm2:24448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24448)

Source: [fpmath.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-55) · [LMX adapter: document.lm2:24448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24448)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_2565fef9f27072d1"></a>
## `css_error_to_string`

Convert a libcss error value to a string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `css_error` | The error code to convert |

**LMX result type:** `const: @char`.

```c
const char * css_error_to_string ( css_error error )
```

**Result:** Pointer to string representation of error, or NULL if unknown.

**Call shape [`css_error_to_string`](../document.lm2#L24565):**

```lm2
document\css\libcss\css_error_to_string(input_error)
```

<details>
<summary>Details from the library documentation</summary>

Convert a LibCSS error code to a string

</details>

**C implementation:** [errors.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Futils%2Ferrors.c&lang=en#line-18)

Source: [errors.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Futils%2Ferrors.c&lang=en#line-12) · [errors.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ferrors.h&lang=en#line-32) · [LMX adapter: document.lm2:24558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24558) · [errors.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ferrors.h&lang=en#line-33) · [LMX adapter: document.lm2:24558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24558)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_eb8f485296e358af"></a>
## `css_float_to_fixed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: float` | Numeric value to convert into the CSS fixed-point representation. † |

**LMX result type:** `css_fixed`.

```c
static inline css_fixed css_float_to_fixed ( const float a )
```

**Native result:** `css_fixed`.

**Call shape [`css_float_to_fixed`](../document.lm2#L24483):**

```lm2
document\css\libcss\css_float_to_fixed(input_a)
```

**Implementation in header:** [fpmath.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-94) · [LMX adapter: document.lm2:24478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24478)

Source: [fpmath.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-94) · [LMX adapter: document.lm2:24478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24478)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_fd7a9b136d1567cb"></a>
## `css_font_face_count_srcs`

Get the number of potential src locations for a font-face

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font_face` | `const: @css_font_face` | The font-face |
| `count` | `@uint32_t` | Pointer to location to receive result |

**LMX result type:** `css_error`.

```c
css_error css_font_face_count_srcs ( const css_font_face * font_face , uint32_t * count )
```

**Result:** CSS_OK on success,
CSS_BADPARM on bad parameters.

**Call shape [`css_font_face_count_srcs`](../document.lm2#L25457):**

```lm2
document\css\libcss\css_font_face_count_srcs(input_font_face input_count)
```

<a id="worked-capi_fd7a9b136d1567cb"></a>
**LMX example · `css_font_face_count_srcs`**

Call `css_font_face_count_srcs` once and compare the status with the one expected for this case.

```lm2
document\css\libcss\css_error: observed := document\css\libcss\css_font_face_count_srcs(font_face count)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [font_face.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-152)

Source: [font_face.c:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-144) · [font_face.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=en#line-60) · [LMX adapter: document.lm2:25448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25448)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_724490157bf9407c"></a>
## `css_font_face_font_style`

Get the style of font for a font-face.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font_face` | `const: @css_font_face` | Parsed @font-face descriptor carrying family, style, weight and font source information. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_font_face_font_style ( const css_font_face * font_face )
```

**Result:** The style, as a css_font_style_e

**Call shape [`css_font_face_font_style`](../document.lm2#L26069):**

```lm2
document\css\libcss\css_font_face_font_style(input_font_face)
```

**C implementation:** [font_face.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-128)

Source: [font_face.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-122) · [font_face.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=en#line-72) · [LMX adapter: document.lm2:26061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26061) · [font_face.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-122)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_da5eb3a56742f09f"></a>
## `css_font_face_font_weight`

Get the weight of font for a font-face.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font_face` | `const: @css_font_face` | Parsed @font-face descriptor carrying family, style, weight and font source information. † |

**LMX result type:** `uint8_t`.

```c
uint8_t css_font_face_font_weight ( const css_font_face * font_face )
```

**Result:** The style, as a css_font_weight_e

**Call shape [`css_font_face_font_weight`](../document.lm2#L26077):**

```lm2
document\css\libcss\css_font_face_font_weight(input_font_face)
```

**C implementation:** [font_face.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-139)

Source: [font_face.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-133) · [font_face.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=en#line-73) · [LMX adapter: document.lm2:26061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26061) · [font_face.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-133)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_1371fe5a009f8cf8"></a>
## `css_font_face_get_font_family`

Get a font-face's font-family name

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font_face` | `const: @css_font_face` | The font-face |
| `font_family` | `@@lwc_string` | Receives the declared @font-face family name. † |

**LMX result type:** `css_error`.

```c
css_error css_font_face_get_font_family ( const css_font_face * font_face , lwc_string * * font_family )
```

**Result:** CSS_OK on success,
CSS_BADPARM on bad parameters.

**Call shape [`css_font_face_get_font_family`](../document.lm2#L25443):**

```lm2
document\css\libcss\css_font_face_get_font_family(input_font_face input_font_family)
```

**C implementation:** [font_face.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-111)

Source: [font_face.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-103) · [font_face.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=en#line-56) · [LMX adapter: document.lm2:25434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25434) · [font_face.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-103)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_fc871ceb124df683"></a>
## `css_font_face_get_src`

Get a specific src location from a font-face

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `font_face` | `const: @css_font_face` | The font-face |
| `index` | `uint32_t` | The index for the wanted src. |
| `src` | `const: @@css_font_face_src` | Font-face source entry selected by the index. † |

**LMX result type:** `css_error`.

```c
css_error css_font_face_get_src ( const css_font_face * font_face , uint32_t index , const css_font_face_src * * src )
```

**Result:** CSS_OK on success,
CSS_BADPARM on bad parameters.

**Call shape [`css_font_face_get_src`](../document.lm2#L25489):**

```lm2
document\css\libcss\css_font_face_get_src(input_font_face input_index input_src)
```

**C implementation:** [font_face.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-171)

Source: [font_face.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-162) · [font_face.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=en#line-62) · [LMX adapter: document.lm2:25478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25478) · [font_face.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-177)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_3972ad1227ba508b"></a>
## `css_font_face_src_format`

Get the format of font for a font-face src.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @css_font_face_src` | The font-face src |

**LMX result type:** `css_font_face_format`.

```c
css_font_face_format css_font_face_src_format ( const css_font_face_src * src )
```

**Result:** The format, if specified

**Call shape [`css_font_face_src_format`](../document.lm2#L26089):**

```lm2
document\css\libcss\css_font_face_src_format(input_src)
```

**C implementation:** [font_face.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-223)

Source: [font_face.c:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-217) · [font_face.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=en#line-70) · [LMX adapter: document.lm2:26082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26082)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_a9810ee4e1dd79d5"></a>
## `css_font_face_src_get_location`

Get the location for a font-face src.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @css_font_face_src` | One @font-face source entry, containing a local font name or URL and its format information. † |
| `location` | `@@lwc_string` | Receives the font source location, interpreted as a URL or local font name according to its source type. † |

**LMX result type:** `css_error`.

```c
css_error css_font_face_src_get_location ( const css_font_face_src * src , lwc_string * * location )
```

**Result:** CSS_OK on success,
CSS_BADPARM on bad parameters.

**Call shape [`css_font_face_src_get_location`](../document.lm2#L25473):**

```lm2
document\css\libcss\css_font_face_src_get_location(input_src input_location)
```

<details>
<summary>Details from the library documentation</summary>

note: The type of location (local or URL) can be gathered from
css_font_face_src_location_type, and the format of font (if specified)
from css_font_face_src_format.

</details>

**C implementation:** [font_face.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-194)

Source: [font_face.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-182) · [font_face.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=en#line-65) · [LMX adapter: document.lm2:25462](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25462) · [font_face.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-182)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_b31beab700c08902"></a>
## `css_font_face_src_location_type`

Get the location type for a font-face src.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @css_font_face_src` | The font-face src |

**LMX result type:** `css_font_face_location_type`.

```c
css_font_face_location_type css_font_face_src_location_type ( const css_font_face_src * src )
```

**Result:** The location type

**Call shape [`css_font_face_src_location_type`](../document.lm2#L26100):**

```lm2
document\css\libcss\css_font_face_src_location_type(input_src)
```

**C implementation:** [font_face.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-211)

Source: [font_face.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Ffont_face.c&lang=en#line-205) · [font_face.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffont_face.h&lang=en#line-68) · [LMX adapter: document.lm2:26093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26093)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_d727ee68b3b0352c"></a>
## `css_int_to_fixed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: int` | Numeric value to convert into the CSS fixed-point representation. † |

**LMX result type:** `css_fixed`.

```c
static inline css_fixed css_int_to_fixed ( const int a )
```

**Native result:** `css_fixed`.

**Call shape [`css_int_to_fixed`](../document.lm2#L24493):**

```lm2
document\css\libcss\css_int_to_fixed(input_a)
```

**Implementation in header:** [fpmath.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-81) · [LMX adapter: document.lm2:24488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24488)

Source: [fpmath.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-81) · [LMX adapter: document.lm2:24488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24488)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_1a90a59527bc0641"></a>
## `css_libcss_node_data_handler`

Handle libcss_node_data on DOM changes/deletion.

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

**Result:** CSS_OK on success, or appropriate error otherwise

**Call shape [`css_libcss_node_data_handler`](../document.lm2#L25675):**

```lm2
document\css\libcss\css_libcss_node_data_handler(input_handler input_action input_pw input_node input_clone_node input_libcss_node_data)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [select.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-184)

Source: [select.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-183) · [select.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-171) · [LMX adapter: document.lm2:25658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25658) · [select.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-198) · [LMX adapter: document.lm2:25658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25658)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:198 (libcss: css_libcss_node_data_handler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-198) · [LMX adapter: document.lm2:25658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25658)


<a id="method-capi_e27868817aafe0c4"></a>
## `css_multiply_fixed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: css_fixed` | Left fixed-point operand of the multiplication. † |
| `y` | `const: css_fixed` | Right fixed-point operand of the multiplication. † |

**LMX result type:** `css_fixed`.

```c
static inline css_fixed css_multiply_fixed ( const css_fixed x , const css_fixed y )
```

**Native result:** `css_fixed`.

**Call shape [`css_multiply_fixed`](../document.lm2#L24467):**

```lm2
document\css\libcss\css_multiply_fixed(input_x input_y)
```

**Implementation in header:** [fpmath.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-68) · [LMX adapter: document.lm2:24448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24448)

Source: [fpmath.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-68) · [LMX adapter: document.lm2:24448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24448)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_a6202453d30e45bb"></a>
## `css_round_fixed`

Round a css_fixed value to the nearest whole number.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `css_fixed` | [in] Value to be rounded. |

**LMX result type:** `css_fixed`.

```c
static inline css_fixed css_round_fixed ( css_fixed value )
```

**Result:** The value rounded to a whole number.

**Call shape [`css_round_fixed`](../document.lm2#L24587):**

```lm2
document\css\libcss\css_round_fixed(input_value)
```

<a id="worked-capi_a6202453d30e45bb"></a>
**LMX example · `css_round_fixed`**

Collect the inputs of `css_round_fixed` in one method description.

```lm2
ReadCssRoundFixed:
    document\css\libcss\css_fixed: givenValue
    return: document\css\libcss\css_fixed
    run:
        return: document\css\libcss\css_round_fixed(givenValue)
```

Calling `run` yields a `css_fixed` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

Values within 0.5 of F_MAX are rounded down to avoid overflow.

</details>

**Implementation in header:** [fpmath.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-165) · [LMX adapter: document.lm2:24580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24580)

Source: [fpmath.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-157) · [LMX adapter: document.lm2:24580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24580) · [fpmath.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-165) · [LMX adapter: document.lm2:24580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24580)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_dc9481c01608de7d"></a>
## `css_select_ctx_append_sheet`

Append a stylesheet to a selection context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@css_select_ctx` | The context to append to |
| `sheet` | `const: @css_stylesheet` | The sheet to append |
| `origin` | `css_origin` | Origin of the sheet |
| `media` | `const: @char` | Media string for the stylesheet |

**LMX result type:** `css_error`.

```c
css_error css_select_ctx_append_sheet ( css_select_ctx * ctx , const css_stylesheet * sheet , css_origin origin , const char * media )
```

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_select_ctx_append_sheet`](../document.lm2#L25585):**

```lm2
document\css\libcss\css_select_ctx_append_sheet(input_ctx input_sheet input_origin input_media)
```

**C implementation:** [select.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-309)

Source: [select.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-300) · [select.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-205) · [LMX adapter: document.lm2:25572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25572)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:205 (libcss: css_select_ctx_append_sheet)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-205) · [LMX adapter: document.lm2:25572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25572)


<a id="method-capi_e44b4587256a2cb8"></a>
## `css_select_ctx_count_sheets`

Count the number of top-level sheets in a selection context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@css_select_ctx` | Context to consider |
| `count` | `@uint32_t` | Pointer to location to receive count of sheets |

**LMX result type:** `css_error`.

```c
css_error css_select_ctx_count_sheets ( css_select_ctx * ctx , uint32_t * count )
```

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_select_ctx_count_sheets`](../document.lm2#L25637):**

```lm2
document\css\libcss\css_select_ctx_count_sheets(input_ctx input_count)
```

**C implementation:** [select.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-428)

Source: [select.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-421) · [select.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-214) · [LMX adapter: document.lm2:25628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25628)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:214 (libcss: css_select_ctx_count_sheets)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-214) · [LMX adapter: document.lm2:25628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25628)


<a id="method-capi_515eca50da17d0ac"></a>
## `css_select_ctx_create`

Create a selection context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@@css_select_ctx` | Pointer to location to receive created context |

**LMX result type:** `css_error`.

```c
css_error css_select_ctx_create ( css_select_ctx * * result )
```

**Result:** CSS_OK on success, appropriate error otherwise.

**Call shape [`css_select_ctx_create`](../document.lm2#L26193):**

```lm2
document\css\libcss\css_select_ctx_create(input_result)
```

<a id="worked-capi_515eca50da17d0ac"></a>
**LMX example · `css_select_ctx_create`**

Call `css_select_ctx_create` once and compare the status with the one expected for this case.

```lm2
document\css\libcss\css_error: observed := document\css\libcss\css_select_ctx_create(givenResult)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [select.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-240)

Source: [select.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-234) · [select.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-202) · [LMX adapter: document.lm2:26186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26186)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:202 (libcss: css_select_ctx_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-202) · [LMX adapter: document.lm2:26186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26186)


<a id="method-capi_162b0915aa5af4bf"></a>
## `css_select_ctx_destroy`

Destroy a selection context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@css_select_ctx` | The context to destroy |

**LMX result type:** `css_error`.

```c
css_error css_select_ctx_destroy ( css_select_ctx * ctx )
```

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_select_ctx_destroy`](../document.lm2#L26124):**

```lm2
document\css\libcss\css_select_ctx_destroy(input_ctx)
```

**C implementation:** [select.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-276)

Source: [select.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-270) · [select.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-203) · [LMX adapter: document.lm2:26117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26117)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:203 (libcss: css_select_ctx_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-203) · [LMX adapter: document.lm2:26117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26117)


<a id="method-capi_68e8cb54a596970c"></a>
## `css_select_ctx_get_sheet`

Retrieve a sheet from a selection context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@css_select_ctx` | Context to look in |
| `index` | `uint32_t` | Index in context to look |
| `sheet` | `const: @@css_stylesheet` | Pointer to location to receive sheet |

**LMX result type:** `css_error`.

```c
css_error css_select_ctx_get_sheet ( css_select_ctx * ctx , uint32_t index , const css_stylesheet * * sheet )
```

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_select_ctx_get_sheet`](../document.lm2#L25653):**

```lm2
document\css\libcss\css_select_ctx_get_sheet(input_ctx input_index input_sheet)
```

**C implementation:** [select.c:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-446)

Source: [select.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-438) · [select.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-215) · [LMX adapter: document.lm2:25642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25642)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:215 (libcss: css_select_ctx_get_sheet)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-215) · [LMX adapter: document.lm2:25642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25642)


<a id="method-capi_af5f0b8f85d20410"></a>
## `css_select_ctx_insert_sheet`

Insert a stylesheet into a selection context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@css_select_ctx` | The context to insert into |
| `sheet` | `const: @css_stylesheet` | Sheet to insert |
| `index` | `uint32_t` | Index in context to insert sheet |
| `origin` | `css_origin` | Origin of the sheet |
| `media` | `const: @char` | Media string for the stylesheet |

**LMX result type:** `css_error`.

```c
css_error css_select_ctx_insert_sheet ( css_select_ctx * ctx , const css_stylesheet * sheet , uint32_t index , css_origin origin , const char * media )
```

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_select_ctx_insert_sheet`](../document.lm2#L25605):**

```lm2
document\css\libcss\css_select_ctx_insert_sheet(input_ctx input_sheet input_index input_origin input_media)
```

**C implementation:** [select.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-330)

Source: [select.c:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-320) · [select.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-208) · [LMX adapter: document.lm2:25590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25590)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:208 (libcss: css_select_ctx_insert_sheet)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-208) · [LMX adapter: document.lm2:25590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25590)


<a id="method-capi_273e3251e86975fa"></a>
## `css_select_ctx_remove_sheet`

Remove a sheet from a selection context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@css_select_ctx` | The context to remove from |
| `sheet` | `const: @css_stylesheet` | Sheet to remove |

**LMX result type:** `css_error`.

```c
css_error css_select_ctx_remove_sheet ( css_select_ctx * ctx , const css_stylesheet * sheet )
```

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_select_ctx_remove_sheet`](../document.lm2#L25567):**

```lm2
document\css\libcss\css_select_ctx_remove_sheet(input_ctx input_sheet)
```

**C implementation:** [select.c:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-394)

Source: [select.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-387) · [select.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-211) · [LMX adapter: document.lm2:25558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25558)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:211 (libcss: css_select_ctx_remove_sheet)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-211) · [LMX adapter: document.lm2:25558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25558)


<a id="method-capi_df18c02f84a02de1"></a>
## `css_select_default_style`

Get a default style, e.g. for an implied element's anonymous box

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

**Result:** CSS_OK on success, appropriate error otherwise.

**Call shape [`css_select_default_style`](../document.lm2#L25623):**

```lm2
document\css\libcss\css_select_default_style(input_ctx input_handler input_pw input_style)
```

**C implementation:** [select.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-507)

Source: [select.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-498) · [select.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-218) · [LMX adapter: document.lm2:25610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25610)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:218 (libcss: css_select_default_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-218) · [LMX adapter: document.lm2:25610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25610)


<a id="method-capi_4d55caf1b0213847"></a>
## `css_select_font_faces`

Search a selection context for defined font faces

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@css_select_ctx` | Selection context |
| `media` | `const: @css_media` | Currently active media spec |
| `unit_ctx` | `const: @css_unit_ctx` | Current unit conversion context. |
| `font_family` | `@lwc_string` | Font family to search for |
| `result` | `@@css_select_font_faces_results` | Pointer to location to receive result |

**LMX result type:** `css_error`.

```c
css_error css_select_font_faces ( css_select_ctx * ctx , const css_media * media , const css_unit_ctx * unit_ctx , lwc_string * font_family , css_select_font_faces_results * * result )
```

**Result:** CSS_OK on success, appropriate error otherwise.

**Call shape [`css_select_font_faces`](../document.lm2#L25553):**

```lm2
document\css\libcss\css_select_font_faces(input_ctx input_media input_unit_ctx input_font_family input_result)
```

**C implementation:** [select.c:1567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1567)

Source: [select.c:1557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1557) · [select.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-228) · [LMX adapter: document.lm2:25538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25538)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:228 (libcss: css_select_font_faces)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-228) · [LMX adapter: document.lm2:25538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25538)


<a id="method-capi_a40eaf1db7860b35"></a>
## `css_select_font_faces_results_destroy`

Destroy a font-face result set

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `results` | `@css_select_font_faces_results` | Result set to destroy |

**LMX result type:** `css_error`.

```c
css_error css_select_font_faces_results_destroy ( css_select_font_faces_results * results )
```

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_select_font_faces_results_destroy`](../document.lm2#L26136):**

```lm2
document\css\libcss\css_select_font_faces_results_destroy(input_results)
```

<a id="worked-capi_a40eaf1db7860b35"></a>
**LMX example · `css_select_font_faces_results_destroy`**

Call `css_select_font_faces_results_destroy` once and compare the status with the one expected for this case.

```lm2
document\css\libcss\css_error: observed := document\css\libcss\css_select_font_faces_results_destroy(results)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [select.c:1676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1676)

Source: [select.c:1670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1670) · [select.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-233) · [LMX adapter: document.lm2:26129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26129)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:233 (libcss: css_select_font_faces_results_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-233) · [LMX adapter: document.lm2:26129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26129)


<a id="method-capi_8d24c22db59b6570"></a>
## `css_select_results_destroy`

Destroy a selection result set

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `results` | `@css_select_results` | Result set to destroy |

**LMX result type:** `css_error`.

```c
css_error css_select_results_destroy ( css_select_results * results )
```

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_select_results_destroy`](../document.lm2#L26148):**

```lm2
document\css\libcss\css_select_results_destroy(input_results)
```

**C implementation:** [select.c:1540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1540)

Source: [select.c:1534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1534) · [select.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-226) · [LMX adapter: document.lm2:26141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26141)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:226 (libcss: css_select_results_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-226) · [LMX adapter: document.lm2:26141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26141)


<a id="method-capi_0675c075dbb701ff"></a>
## `css_select_style`

Select a style for the given node

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@css_select_ctx` | Selection context to use |
| `node` | `@` | Node to select style for |
| `unit_ctx` | `const: @css_unit_ctx` | Context for length unit conversions. |
| `media` | `const: @css_media` | Currently active media specification |
| `inline_style` | `const: @css_stylesheet` | Corresponding inline style for node, or NULL |
| `handler` | `@css_select_handler` | Dispatch table of handler functions |
| `pw` | `@` | Client-specific private data for handler functions |
| `result` | `@@css_select_results` | Pointer to location to receive result set |

**LMX result type:** `css_error`.

```c
css_error css_select_style ( css_select_ctx * ctx , void * node , const css_unit_ctx * unit_ctx , const css_media * media , const css_stylesheet * inline_style , css_select_handler * handler , void * pw , css_select_results * * result )
```

**Result:** CSS_OK on success, appropriate error otherwise.

In computing the style, no reference is made to the parent node's
style. Therefore, the resultant computed style is not ready for
immediate use, as some properties may be marked as inherited.
Use css_computed_style_compose() to obtain a fully computed style.

This two-step approach to style computation is designed to allow
the client to store the partially computed style and efficiently
update the fully computed style for a node when layout changes.

**Call shape [`css_select_style`](../document.lm2#L25533):**

```lm2
document\css\libcss\css_select_style(input_ctx input_node input_unit_ctx input_media input_inline_style input_handler input_pw input_result)
```

**C implementation:** [select.c:1255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1255)

Source: [select.c:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Fselect.c&lang=en#line-1233) · [select.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-221) · [LMX adapter: document.lm2:25508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25508)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: select.h:221 (libcss: css_select_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fselect.h&lang=en#line-221) · [LMX adapter: document.lm2:25508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25508)


<a id="method-capi_c524fac499dafeeb"></a>
## `css_stylesheet_append_data`

Append source data to a stylesheet

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | The stylesheet to append data to |
| `data` | `const: @uint8_t` | Pointer to data to append |
| `len` | `size_t` | Length, in bytes, of data to append |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_append_data ( css_stylesheet * sheet , const uint8_t * data , size_t len )
```

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_stylesheet_append_data`](../document.lm2#L25718):**

```lm2
document\css\libcss\css_stylesheet_append_data(input_sheet input_data input_len)
```

**C implementation:** [stylesheet.c:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-314)

Source: [stylesheet.c:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-306) · [stylesheet.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-142) · [LMX adapter: document.lm2:25707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25707)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:142 (libcss: css_stylesheet_append_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-142) · [LMX adapter: document.lm2:25707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25707)

<a id="scenario-more_data_css_stylesheet"></a>
**Load a stylesheet and add it to the cascade**

Parse a CSS rule for a heading’s color and font size. A selection context stores stylesheets participating in the cascade, the order used to apply rules to elements.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/netsurf_extra_libcss.lm2"

CssStylesheet:
    return: int
    run:
        []char: text := "h1 { color: red; font-size: 20px; }\0"
        CssNative\Parameters: options
        Standard\memset(@options, 0, sizeof(options))
        @document\css\libcss\css_stylesheet: sheet
        @document\css\libcss\css_select_ctx: context
        size_t: before
        size_t: after
        uint32_t: count
        options\params_version := CssNative\CSS_STYLESHEET_PARAMS_VERSION_1()
        options\level := CssNative\CSS_LEVEL_21()
        options\charset := "UTF-8"
        options\url := "fixture.css"
        options\resolve := CssNative\resolveUrlCallback()
        Standard\assert(document\css\css_stylesheet_create(@options, @sheet) = CssNative\CSS_OK())
        Standard\assert(document\css\css_stylesheet_size(sheet, @before) = CssNative\CSS_OK())
        document\css\libcss\css_error: status := document\css\css_stylesheet_append_data(sheet, (cast: (const: @uint8_t) @text[0]), Standard\strlen(@text[0]))
        Standard\assert(status = CssNative\CSS_OK() || status = CssNative\CSS_NEEDDATA())
        Standard\assert(document\css\css_stylesheet_data_done(sheet) = CssNative\CSS_OK())
        Standard\assert(document\css\css_stylesheet_size(sheet, @after) = CssNative\CSS_OK() && after > before)
        Standard\assert(document\css\css_select_ctx_create(@context) = CssNative\CSS_OK())
        Standard\assert(document\css\css_select_ctx_append_sheet(context, sheet, CssNative\CSS_ORIGIN_AUTHOR(), 0) = CssNative\CSS_OK())
        Standard\assert(document\css\css_select_ctx_count_sheets(context, @count) = CssNative\CSS_OK() && count = 1)
        Standard\assert(document\css\css_select_ctx_remove_sheet(context, sheet) = CssNative\CSS_OK())
        Standard\assert(document\css\css_select_ctx_count_sheets(context, @count) = CssNative\CSS_OK() && count = 0)
        Standard\assert(document\css\css_select_ctx_destroy(context) = CssNative\CSS_OK())
        Standard\assert(document\css\css_stylesheet_destroy(sheet) = CssNative\CSS_OK())
        Standard\puts("CSS rule parsed; cascade sheet count: 1 -> 0")
        return: 0
```

Parsing increases the stylesheet’s stored size; adding and removing it changes the context’s sheet count from zero to one and back. Release the context before the stylesheet.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_css_stylesheet.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_css_stylesheet.lm3&lang=en&ref=main#line-1)


<a id="method-capi_8d68065ab8641ff8"></a>
## `css_stylesheet_create`

Create a stylesheet

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `params` | `const: @css_stylesheet_params` | Stylesheet parameters |
| `stylesheet` | `@@css_stylesheet` | Pointer to location to receive stylesheet |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_create ( const css_stylesheet_params * params , css_stylesheet * * stylesheet )
```

**Result:** CSS_OK on success,
CSS_BADPARM on bad parameters,
CSS_NOMEM on memory exhaustion

**Call shape [`css_stylesheet_create`](../document.lm2#L25503):**

```lm2
document\css\libcss\css_stylesheet_create(input_params input_stylesheet)
```

**C implementation:** [stylesheet.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-128)

Source: [stylesheet.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-119) · [stylesheet.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-138) · [LMX adapter: document.lm2:25494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25494)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:138 (libcss: css_stylesheet_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-138) · [LMX adapter: document.lm2:25494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25494)


<a id="method-capi_2b5b28013e80c753"></a>
## `css_stylesheet_data_done`

Flag that the last of a stylesheet's data has been seen

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | The stylesheet in question |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_data_done ( css_stylesheet * sheet )
```

**Result:** CSS_OK on success,
CSS_IMPORTS_PENDING if there are imports pending,
appropriate error otherwise

**Call shape [`css_stylesheet_data_done`](../document.lm2#L26174):**

```lm2
document\css\libcss\css_stylesheet_data_done(input_sheet)
```

**C implementation:** [stylesheet.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-334)

Source: [stylesheet.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-326) · [stylesheet.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-144) · [LMX adapter: document.lm2:26167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26167)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:144 (libcss: css_stylesheet_data_done)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-144) · [LMX adapter: document.lm2:26167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26167)


<a id="method-capi_ea5c46202801267a"></a>
## `css_stylesheet_destroy`

Destroy a stylesheet

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | The stylesheet to destroy |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_destroy ( css_stylesheet * sheet )
```

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_stylesheet_destroy`](../document.lm2#L26181):**

```lm2
document\css\libcss\css_stylesheet_destroy(input_sheet)
```

**C implementation:** [stylesheet.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-255)

Source: [stylesheet.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-249) · [stylesheet.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-140) · [LMX adapter: document.lm2:26167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26167)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:140 (libcss: css_stylesheet_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-140) · [LMX adapter: document.lm2:26167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26167)


<a id="method-capi_5dd3193ae10b4656"></a>
## `css_stylesheet_get_disabled`

Get disabled status of a stylesheet

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | The stylesheet to consider |
| `disabled` | `@native_bool` | Pointer to location to receive disabled state |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_get_disabled ( css_stylesheet * sheet , bool * disabled )
```

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_stylesheet_get_disabled`](../document.lm2#L25773):**

```lm2
document\css\libcss\css_stylesheet_get_disabled(input_sheet input_disabled)
```

**C implementation:** [stylesheet.c:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-557)

Source: [stylesheet.c:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-550) · [stylesheet.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-158) · [LMX adapter: document.lm2:25764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25764)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:158 (libcss: css_stylesheet_get_disabled)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-158) · [LMX adapter: document.lm2:25764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25764)


<a id="method-capi_9715894bede9ee21"></a>
## `css_stylesheet_get_language_level`

Retrieve the language level of a stylesheet

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | The stylesheet to retrieve the language level of |
| `level` | `@css_language_level` | Pointer to location to receive language level |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_get_language_level ( css_stylesheet * sheet , css_language_level * level )
```

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_stylesheet_get_language_level`](../document.lm2#L25746):**

```lm2
document\css\libcss\css_stylesheet_get_language_level(input_sheet input_level)
```

**C implementation:** [stylesheet.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-470)

Source: [stylesheet.c:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-463) · [stylesheet.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-151) · [LMX adapter: document.lm2:25737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25737)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:151 (libcss: css_stylesheet_get_language_level)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-151) · [LMX adapter: document.lm2:25737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25737)


<a id="method-capi_48c7077751189a02"></a>
## `css_stylesheet_get_title`

Retrieve the title associated with a stylesheet

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | The stylesheet to retrieve the title from |
| `title` | `const: @@char` | Pointer to location to receive pointer to title |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_get_title ( css_stylesheet * sheet , const char * * title )
```

**Result:** CSS_Ok on success, appropriate error otherwise

**Call shape [`css_stylesheet_get_title`](../document.lm2#L25689):**

```lm2
document\css\libcss\css_stylesheet_get_title(input_sheet input_title)
```

**C implementation:** [stylesheet.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-505)

Source: [stylesheet.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-498) · [stylesheet.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-154) · [LMX adapter: document.lm2:25680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25680)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:154 (libcss: css_stylesheet_get_title)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-154) · [LMX adapter: document.lm2:25680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25680)


<a id="method-capi_dcd5aaa34bbe30e6"></a>
## `css_stylesheet_get_url`

Retrieve the URL associated with a stylesheet

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | The stylesheet to retrieve the URL from |
| `url` | `const: @@char` | Pointer to location to receive pointer to URL |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_get_url ( css_stylesheet * sheet , const char * * url )
```

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_stylesheet_get_url`](../document.lm2#L25702):**

```lm2
document\css\libcss\css_stylesheet_get_url(input_sheet input_url)
```

**C implementation:** [stylesheet.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-488)

Source: [stylesheet.c:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-481) · [stylesheet.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-153) · [LMX adapter: document.lm2:25693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25693)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:153 (libcss: css_stylesheet_get_url)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-153) · [LMX adapter: document.lm2:25693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25693)


<a id="method-capi_bfa6e43f326a21d8"></a>
## `css_stylesheet_next_pending_import`

Retrieve the next pending import for the parent stylesheet

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parent` | `@css_stylesheet` | Parent stylesheet |
| `url` | `@@lwc_string` | Pointer to object to be populated with details of URL of imported stylesheet (potentially relative) |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_next_pending_import ( css_stylesheet * parent , lwc_string * * url )
```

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

**Call shape [`css_stylesheet_next_pending_import`](../document.lm2#L25807):**

```lm2
document\css\libcss\css_stylesheet_next_pending_import(input_parent input_url)
```

**C implementation:** [stylesheet.c:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-400)

Source: [stylesheet.c:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-378) · [stylesheet.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-146) · [LMX adapter: document.lm2:25791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25791)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:146 (libcss: css_stylesheet_next_pending_import)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-146) · [LMX adapter: document.lm2:25791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25791)


<a id="method-capi_e9f2366b60474298"></a>
## `css_stylesheet_quirks_allowed`

Determine whether quirky parsing was permitted on a stylesheet

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | The stylesheet to consider |
| `allowed` | `@native_bool` | Receives whether quirks-mode parsing is allowed for this stylesheet. † |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_quirks_allowed ( css_stylesheet * sheet , bool * allowed )
```

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_stylesheet_quirks_allowed`](../document.lm2#L25760):**

```lm2
document\css\libcss\css_stylesheet_quirks_allowed(input_sheet input_allowed)
```

**C implementation:** [stylesheet.c:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-522)

Source: [stylesheet.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-515) · [stylesheet.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-155) · [LMX adapter: document.lm2:25751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25751) · [stylesheet.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-515)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:155 (libcss: css_stylesheet_quirks_allowed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-155) · [LMX adapter: document.lm2:25751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25751)


<a id="method-capi_2b5c74fa3e4286fb"></a>
## `css_stylesheet_register_import`

Register an imported stylesheet with its parent

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parent` | `@css_stylesheet` | Parent stylesheet |
| `child` | `@css_stylesheet` | Imported sheet |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_register_import ( css_stylesheet * parent , css_stylesheet * child )
```

**Result:** CSS_OK on success,
CSS_INVALID if there are no outstanding imports,
appropriate error otherwise.

Ownership of the imported stylesheet is retained by the client.

**Call shape [`css_stylesheet_register_import`](../document.lm2#L26163):**

```lm2
document\css\libcss\css_stylesheet_register_import(input_parent input_child)
```

**C implementation:** [stylesheet.c:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-437)

Source: [stylesheet.c:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-426) · [stylesheet.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-148) · [LMX adapter: document.lm2:26153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26153)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:148 (libcss: css_stylesheet_register_import)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-148) · [LMX adapter: document.lm2:26153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26153)


<a id="method-capi_9c46cefc8d04c715"></a>
## `css_stylesheet_set_disabled`

Set a stylesheet's disabled state

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | The stylesheet to modify |
| `disabled` | `native_bool` | The new disabled state |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_set_disabled ( css_stylesheet * sheet , bool disabled )
```

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_stylesheet_set_disabled`](../document.lm2#L25732):**

```lm2
document\css\libcss\css_stylesheet_set_disabled(input_sheet input_disabled)
```

**C implementation:** [stylesheet.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-574)

Source: [stylesheet.c:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-567) · [stylesheet.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-159) · [LMX adapter: document.lm2:25723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25723)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:159 (libcss: css_stylesheet_set_disabled)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-159) · [LMX adapter: document.lm2:25723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25723)


<a id="method-capi_722bc72dad943bde"></a>
## `css_stylesheet_size`

Determine the memory-resident size of a stylesheet

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | Sheet to consider |
| `size` | `@size_t` | Pointer to location to receive byte count |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_size ( css_stylesheet * sheet , size_t * size )
```

**Result:** CSS_OK on success.

**Call shape [`css_stylesheet_size`](../document.lm2#L25821):**

```lm2
document\css\libcss\css_stylesheet_size(input_sheet input_size)
```

<a id="worked-capi_722bc72dad943bde"></a>
**LMX example · `css_stylesheet_size`**

Call `css_stylesheet_size` once and compare the status with the one expected for this case.

```lm2
document\css\libcss\css_error: observed := document\css\libcss\css_stylesheet_size(sheet size)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

<details>
<summary>Details from the library documentation</summary>

note: The returned size will not include the size of interned strings
or imported stylesheets.

</details>

**C implementation:** [stylesheet.c:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-596)

Source: [stylesheet.c:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-586) · [stylesheet.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-161) · [LMX adapter: document.lm2:25812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25812)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:161 (libcss: css_stylesheet_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-161) · [LMX adapter: document.lm2:25812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25812)


<a id="method-capi_8643f22bc690e4db"></a>
## `css_stylesheet_used_quirks`

Determine whether quirky parsing was used on a stylesheet

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheet` | `@css_stylesheet` | The stylesheet to consider |
| `quirks` | `@native_bool` | Pointer to location to receive quirkyness |

**LMX result type:** `css_error`.

```c
css_error css_stylesheet_used_quirks ( css_stylesheet * sheet , bool * quirks )
```

**Result:** CSS_OK on success, appropriate error otherwise

**Call shape [`css_stylesheet_used_quirks`](../document.lm2#L25786):**

```lm2
document\css\libcss\css_stylesheet_used_quirks(input_sheet input_quirks)
```

**C implementation:** [stylesheet.c:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-540)

Source: [stylesheet.c:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fstylesheet.c&lang=en#line-533) · [stylesheet.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-156) · [LMX adapter: document.lm2:25777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25777)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [C source: stylesheet.h:156 (libcss: css_stylesheet_used_quirks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Fstylesheet.h&lang=en#line-156) · [LMX adapter: document.lm2:25777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-25777)


<a id="method-capi_85192469cad7a517"></a>
## `css_subtract_fixed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `const: css_fixed` | Left fixed-point operand of the subtraction. † |
| `y` | `const: css_fixed` | Right fixed-point operand of the subtraction. † |

**LMX result type:** `css_fixed`.

```c
static inline css_fixed css_subtract_fixed ( const css_fixed x , const css_fixed y )
```

**Native result:** `css_fixed`.

**Call shape [`css_subtract_fixed`](../document.lm2#L24473):**

```lm2
document\css\libcss\css_subtract_fixed(input_x input_y)
```

**Implementation in header:** [fpmath.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-42) · [LMX adapter: document.lm2:24448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24448)

Source: [fpmath.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Ffpmath.h&lang=en#line-42) · [LMX adapter: document.lm2:24448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24448)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_d0b443b616874540"></a>
## `css_unit_css2device_px`

Convert css pixels to physical pixels.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `css_pixels` | `const: css_fixed` | [in] Length in css pixels. |
| `device_dpi` | `const: css_fixed` | [in] Device dots per inch. |

**LMX result type:** `css_fixed`.

```c
static inline css_fixed css_unit_css2device_px ( const css_fixed css_pixels , const css_fixed device_dpi )
```

**Result:** Length in device pixels.

**Call shape [`css_unit_css2device_px`](../document.lm2#L24431):**

```lm2
document\css\libcss\css_unit_css2device_px(input_css_pixels input_device_dpi)
```

**Implementation in header:** [unit.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-85) · [LMX adapter: document.lm2:24422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24422)

Source: [unit.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-78) · [LMX adapter: document.lm2:24422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24422) · [unit.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-85) · [LMX adapter: document.lm2:24422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24422)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_c3a1d57d79f9b47b"></a>
## `css_unit_device2css_px`

Convert device pixels to css pixels.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `device_pixels` | `const: css_fixed` | [in] Length in physical pixels. |
| `device_dpi` | `const: css_fixed` | [in] Device dots per inch. |

**LMX result type:** `css_fixed`.

```c
static inline css_fixed css_unit_device2css_px ( const css_fixed device_pixels , const css_fixed device_dpi )
```

**Result:** Length in css pixels.

**Call shape [`css_unit_device2css_px`](../document.lm2#L24444):**

```lm2
document\css\libcss\css_unit_device2css_px(input_device_pixels input_device_dpi)
```

**Implementation in header:** [unit.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-99) · [LMX adapter: document.lm2:24435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24435)

Source: [unit.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-92) · [LMX adapter: document.lm2:24435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24435) · [unit.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-99) · [LMX adapter: document.lm2:24435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24435)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_f95ceeafdd355ee3"></a>
## `css_unit_font_size_len2pt`

Convert a length to points (pt).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | [in] Style to perform conversion for or NULL. |
| `ctx` | `const: @css_unit_ctx` | [in] Length unit conversion context. |
| `length` | `const: css_fixed` | [in] Length to convert. |
| `unit` | `const: css_unit` | [in] Current unit of length. |

**LMX result type:** `css_fixed`.

```c
css_fixed css_unit_font_size_len2pt ( const css_computed_style * style , const css_unit_ctx * ctx , const css_fixed length , const css_unit unit )
```

**Result:** A length in points.

**Call shape [`css_unit_font_size_len2pt`](../document.lm2#L24827):**

```lm2
document\css\libcss\css_unit_font_size_len2pt(input_style input_ctx input_length input_unit)
```

<details>
<summary>Details from the library documentation</summary>

Exported function, documented in libcss/unit.h.

</details>

**C implementation:** [unit.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=en#line-119)

Source: [unit.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=en#line-118) · [unit.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-106) · [LMX adapter: document.lm2:24814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24814) · [unit.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-115) · [LMX adapter: document.lm2:24814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24814)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_e74ac8ef874528e5"></a>
## `css_unit_len2css_px`

Convert a length to CSS pixels.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | [in] Style to perform conversion for or NULL. |
| `ctx` | `const: @css_unit_ctx` | [in] Length unit conversion context. |
| `length` | `const: css_fixed` | [in] Length to convert. |
| `unit` | `const: css_unit` | [in] Current unit of length. |

**LMX result type:** `css_fixed`.

```c
css_fixed css_unit_len2css_px ( const css_computed_style * style , const css_unit_ctx * ctx , const css_fixed length , const css_unit unit )
```

**Result:** A length in CSS pixels.

**Call shape [`css_unit_len2css_px`](../document.lm2#L24837):**

```lm2
document\css\libcss\css_unit_len2css_px(input_style input_ctx input_length input_unit)
```

<details>
<summary>Details from the library documentation</summary>

Exported function, documented in libcss/unit.h.

</details>

**C implementation:** [unit.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=en#line-338)

Source: [unit.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=en#line-337) · [unit.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-121) · [LMX adapter: document.lm2:24814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24814) · [unit.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-130) · [LMX adapter: document.lm2:24814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24814)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)


<a id="method-capi_56f39ee9b76e6ffc"></a>
## `css_unit_len2device_px`

Convert a length to device pixels.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `const: @css_computed_style` | [in] Style to perform conversion for or NULL. |
| `ctx` | `const: @css_unit_ctx` | [in] Length unit conversion context. |
| `length` | `const: css_fixed` | [in] Length to convert. |
| `unit` | `const: css_unit` | [in] Current unit of length. |

**LMX result type:** `css_fixed`.

```c
css_fixed css_unit_len2device_px ( const css_computed_style * style , const css_unit_ctx * ctx , const css_fixed length , const css_unit unit )
```

**Result:** A length in device pixels.

**Call shape [`css_unit_len2device_px`](../document.lm2#L24847):**

```lm2
document\css\libcss\css_unit_len2device_px(input_style input_ctx input_length input_unit)
```

<details>
<summary>Details from the library documentation</summary>

Exported function, documented in libcss/unit.h.

</details>

**C implementation:** [unit.c:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=en#line-358)

Source: [unit.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Fsrc%2Fselect%2Funit.c&lang=en#line-357) · [unit.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-136) · [LMX adapter: document.lm2:24814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24814) · [unit.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcss%2Finclude%2Flibcss%2Funit.h&lang=en#line-145) · [LMX adapter: document.lm2:24814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-24814)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: CSS](https://en.wikipedia.org/wiki/CSS) · [Repository: libcss](https://github.com/netsurf-browser/libcss)
