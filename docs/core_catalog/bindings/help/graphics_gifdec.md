# graphics:gifdec — method reference

Pinned source version: `1dcbae193635`. License: Public-domain dedication in upstream README.

<a id="example"></a>
## LMX example · `gd_is_bgcolor`

In the active GIF palette the background has components 10, 20 and 30. Supply three bytes in red, green, blue order.

```lm2
IsBackground:
    @image\gifdec\gd_GIF: gif
    @[]uint8_t: rgb
    return: int
    run:
        return: image\gifdec\gd_is_bgcolor(gif rgb)
```

The result 1 confirms a match with the current palette’s background.

[`gd_is_bgcolor`](#method-capi_f3edcc8f2606fd75)

## Practical examples

- [Read a GIF frame and rewind](#scenario-more_systems_gif_single_frame)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_4de055fe79192dc9"></a>
## `gd_close_gif`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@gd_GIF` | Open GIF decoder and its current animation-frame state. † |

```c
void gd_close_gif ( gd_GIF * gif )
```

**Native result:** `void`.

**Call shape [`gd_close_gif`](../image.lm2#L2613):**

```lm2
image\gifdec\gd_close_gif(input_gif)
```

**C implementation:** [gifdec.c:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=en#line-525)

Source: [gifdec.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-50) · [LMX adapter: image.lm2:2609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2609) · [gifdec.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-50) · [LMX adapter: image.lm2:2609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2609)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: gifdec.h:50 (gifdec: gd_close_gif)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-50) · [LMX adapter: image.lm2:2609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2609)


<a id="method-capi_d4936fc32c91ea9e"></a>
## `gd_get_frame`

Return 1 if got a frame; 0 if got GIF trailer; -1 if error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@gd_GIF` | Open GIF decoder and its current animation-frame state. † |

**LMX result type:** `int`.

```c
int gd_get_frame ( gd_GIF * gif )
```

**Native result:** `int`.

**Call shape [`gd_get_frame`](../image.lm2#L2605):**

```lm2
image\gifdec\gd_get_frame(input_gif)
```

**C implementation:** [gifdec.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=en#line-486)

Source: [gifdec.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=en#line-484) · [gifdec.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-46) · [LMX adapter: image.lm2:2599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2599) · [gifdec.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-46) · [LMX adapter: image.lm2:2599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2599)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: gifdec.h:46 (gifdec: gd_get_frame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-46) · [LMX adapter: image.lm2:2599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2599)


<a id="method-capi_f3edcc8f2606fd75"></a>
## `gd_is_bgcolor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@gd_GIF` | Open GIF decoder and its current animation-frame state. † |
| `color` | `@[]uint8_t` | RGB color to compare with the GIF background color. † |

**LMX result type:** `int`.

```c
int gd_is_bgcolor ( gd_GIF * gif , uint8_t color [ 3 ] )
```

**Native result:** `int`.

**Call shape [`gd_is_bgcolor`](../image.lm2#L2594):**

```lm2
image\gifdec\gd_is_bgcolor(input_gif input_color)
```

**C implementation:** [gifdec.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=en#line-513)

Source: [gifdec.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-48) · [LMX adapter: image.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2587) · [gifdec.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-48) · [LMX adapter: image.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2587)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: gifdec.h:48 (gifdec: gd_is_bgcolor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-48) · [LMX adapter: image.lm2:2587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2587)


<a id="method-capi_3f53eb9c0fa1f275"></a>
## `gd_open_gif`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fname` | `const: @char` | Path of the GIF file to open. † |

**LMX result type:** `@gd_GIF`.

```c
gd_GIF * gd_open_gif ( const char * fname )
```

**Native result:** `gd_GIF *`.

**Call shape [`gd_open_gif`](../image.lm2#L2561):**

```lm2
image\gifdec\gd_open_gif(input_fname)
```

**C implementation:** [gifdec.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=en#line-41)

Source: [gifdec.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-45) · [LMX adapter: image.lm2:2556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2556) · [gifdec.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-45) · [LMX adapter: image.lm2:2556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2556)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: gifdec.h:45 (gifdec: gd_open_gif)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-45) · [LMX adapter: image.lm2:2556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2556)

<a id="scenario-more_systems_gif_single_frame"></a>
**Read a GIF frame and rewind**

Write a minimal one-red-pixel GIF to a temporary file. gifdec reads frames sequentially and expands its palette into RGB.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "fixtures/more_systems_media.lm3"

MoreSystemsGifSingleFrame:
    return: int
    run:
        @Standard\File: file := Standard\fopen("pixel.gif" "wb")
        Standard\assert(file != 0 && Standard\fwrite(@SystemsFixtures\gif[0] 1 length(SystemsFixtures\gif) file) = length(SystemsFixtures\gif))
        Standard\assert(Standard\fclose(file) = 0)
        @image\gifdec\gd_GIF: gif := image\gifdec\gd_open_gif("pixel.gif")
        Standard\assert(gif != 0 && gif\width = 1 && gif\height = 1)
        [3]uchar: rgb
        Standard\assert(image\gifdec\gd_get_frame(gif) = 1)
        image\gifdec\gd_render_frame(gif @rgb[0])
        Standard\assert(rgb[0] = 255 && rgb[1] = 0 && rgb[2] = 0)
        Standard\assert(image\gifdec\gd_get_frame(gif) = 0)
        image\gifdec\gd_rewind(gif)
        Standard\assert(image\gifdec\gd_get_frame(gif) = 1)
        image\gifdec\gd_close_gif(gif)
        Standard\assert(Standard\remove("pixel.gif") = 0)
        Standard\puts("GIF: red frame, end, rewind")
        return: 0
```

The first frame produces (255, 0, 0), followed by end of stream. Rewinding makes that frame available again.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_gif_single_frame.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_gif_single_frame.lm3&lang=en&ref=main#line-1)


<a id="method-capi_7201a249ce2ea2f3"></a>
## `gd_render_frame`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@gd_GIF` | Open GIF decoder and its current animation-frame state. † |
| `buffer` | `@uint8_t` | Destination RGB pixel buffer for the composited current frame. † |

```c
void gd_render_frame ( gd_GIF * gif , uint8_t * buffer )
```

**Native result:** `void`.

**Call shape [`gd_render_frame`](../image.lm2#L2582):**

```lm2
image\gifdec\gd_render_frame(input_gif input_buffer)
```

**C implementation:** [gifdec.c:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=en#line-506)

Source: [gifdec.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-47) · [LMX adapter: image.lm2:2576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2576) · [gifdec.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-47) · [LMX adapter: image.lm2:2576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2576)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: gifdec.h:47 (gifdec: gd_render_frame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-47) · [LMX adapter: image.lm2:2576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2576)


<a id="method-capi_873df9178571cf2c"></a>
## `gd_rewind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@gd_GIF` | Open GIF decoder and its current animation-frame state. † |

```c
void gd_rewind ( gd_GIF * gif )
```

**Native result:** `void`.

**Call shape [`gd_rewind`](../image.lm2#L2618):**

```lm2
image\gifdec\gd_rewind(input_gif)
```

**C implementation:** [gifdec.c:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=en#line-519)

Source: [gifdec.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-49) · [LMX adapter: image.lm2:2609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2609) · [gifdec.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-49) · [LMX adapter: image.lm2:2609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2609)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: gifdec.h:49 (gifdec: gd_rewind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=en#line-49) · [LMX adapter: image.lm2:2609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2609)
