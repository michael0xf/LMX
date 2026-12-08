# graphics:olive — method reference

Pinned source version: `e2a3edb585ea`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_c8ba4b084c05d9cb"></a>
## `olivec_barycentric`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x1` | `int` | Horizontal coordinate of vertex 1. † |
| `y1` | `int` | Vertical coordinate of vertex 1. † |
| `x2` | `int` | Horizontal coordinate of vertex 2. † |
| `y2` | `int` | Vertical coordinate of vertex 2. † |
| `x3` | `int` | Horizontal coordinate of vertex 3. † |
| `y3` | `int` | Vertical coordinate of vertex 3. † |
| `xp` | `int` | Horizontal coordinate of the point tested against the triangle. † |
| `yp` | `int` | Vertical coordinate of the point tested against the triangle. † |
| `u1` | `@int` | Result location for the first unnormalized barycentric numerator. † |
| `u2` | `@int` | Result location for the second unnormalized barycentric numerator. † |
| `det` | `@int` | Result location for the triangle determinant used to normalize barycentric coordinates. † |

**LMX result type:** `native_bool`.

```c
static inline bool olivec_barycentric ( int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , int xp , int yp , int * u1 , int * u2 , int * det )
```

NOTE: we imply u3 = det - u1 - u2

**Native result:** `bool`.

**Call shape [`olivec_barycentric`](../image.lm2#L73696):**

```lm2
image\olive\olivec_barycentric(input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_xp input_yp input_u1 input_u2 input_det)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-744)

Source: [olive.c:743](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L743) · [olive.c:427](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L427) · [olive.c:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L427)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_barycentric](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L427)


<a id="method-capi_b8fc14b5872f4673"></a>
## `olivec_blend_color`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c1` | `@uint32_t` | Destination packed color, updated by alpha blending. † |
| `c2` | `uint32_t` | Source packed color blended over the destination. † |

```c
static inline void olivec_blend_color ( uint32_t * c1 , uint32_t c2 )
```

TODO: custom pixel formats Maybe we can store pixel format info in Olivec_Canvas

**Native result:** `void`.

**Upstream usage excerpt:**

```c
            z1 = 1.0f/z1;
            if (z1 >= 1.0) {
                z1 -= 1.0;
                uint32_t v = z1*255;
                if (v > 255) v = 255;
                olivec_blend_color(&OLIVEC_PIXEL(oc1, x, y), (v<<(3*8)));
            }
        }
    }

    return oc1;
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Интерактивный терминал с ANSI-последовательностями.

**Call shape [`olivec_blend_color`](../image.lm2#L73748):**

```lm2
image\olive\olivec_blend_color(input_c1 input_c2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-535)

Source: [olive.c:527](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L527) · [olive.c:418](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L418) · [triangle3d.c:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/triangle3d.c#L108) · [olive.c:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L418)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_blend_color](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L418)


<a id="method-capi_4d08bfbc3e4edc02"></a>
## `olivec_canvas`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pixels` | `@uint32_t` | Pixel storage exposed through the new canvas view. † |
| `width` | `size_t` | Canvas width in pixels. † |
| `height` | `size_t` | Canvas height in pixels. † |
| `stride` | `size_t` | Distance between row starts, measured in uint32_t pixel elements. † |

**LMX result type:** `Olivec_Canvas`.

```c
static inline Olivec_Canvas olivec_canvas ( uint32_t * pixels , size_t width , size_t height , size_t stride )
```

**Native result:** `Olivec_Canvas`.

**Upstream usage excerpt:**

```c

Olivec_Canvas vc_render(float dt)
{
    angle += 0.25*PI*dt;

    Olivec_Canvas oc = olivec_canvas(pixels, WIDTH, HEIGHT, WIDTH);

    olivec_fill(oc, BACKGROUND_COLOR);
    for (int ix = 0; ix < GRID_COUNT; ++ix) {
        for (int iy = 0; iy < GRID_COUNT; ++iy) {
            for (int iz = 0; iz < GRID_COUNT; ++iz) {
                float x = ix*GRID_PAD - GRID_SIZE/2;
                float y = iy*GRID_PAD - GRID_SIZE/2;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Интерактивный терминал с ANSI-последовательностями.

**Call shape [`olivec_canvas`](../image.lm2#L73736):**

```lm2
image\olive\olivec_canvas(input_pixels input_width input_height input_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-469)

Source: [olive.c:415](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L415) · [dots3d.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L27) · [olive.c:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L415)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_canvas](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L415)


<a id="method-capi_34da2eadac15f32b"></a>
## `olivec_circle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Canvas view containing the destination pixels, dimensions and row stride. † |
| `cx` | `int` | Horizontal coordinate of the shape center. † |
| `cy` | `int` | Vertical coordinate of the shape center. † |
| `r` | `int` | Radius of the circle. † |
| `color` | `uint32_t` | Packed drawing color. † |

```c
static inline void olivec_circle ( Olivec_Canvas oc , int cx , int cy , int r , uint32_t color )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c

            uint32_t r = ix*255/GRID_COUNT;
            uint32_t g = iy*255/GRID_COUNT;
            uint32_t b = iz*255/GRID_COUNT;
            uint32_t color = 0xFF000000 | (r<<(0*8)) | (g<<(1*8)) | (b<<(2*8));
            olivec_circle(oc, (x + 1)/2*WIDTH, (y + 1)/2*HEIGHT, CIRCLE_RADIUS, color);
        }
    }
}

size_t size = 8;
olivec_text(oc, "aboba", ABOBA_PADDING, HEIGHT - ABOBA_PADDING - olivec_default_font.height*size, olivec_default_font, size, 0xFFFFFFFF);

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Интерактивный терминал с ANSI-последовательностями.

**Call shape [`olivec_circle`](../image.lm2#L73654):**

```lm2
image\olive\olivec_circle(input_oc input_cx input_cy input_r input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-612)

Source: [olive.c:422](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L422) · [dots3d.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L59) · [olive.c:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L422)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_circle](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L422)


<a id="method-capi_5066820c9d23df8b"></a>
## `olivec_ellipse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Canvas view containing the destination pixels, dimensions and row stride. † |
| `cx` | `int` | Horizontal coordinate of the shape center. † |
| `cy` | `int` | Vertical coordinate of the shape center. † |
| `rx` | `int` | Horizontal radius of the ellipse. † |
| `ry` | `int` | Vertical radius of the ellipse. † |
| `color` | `uint32_t` | Packed drawing color. † |

```c
static inline void olivec_ellipse ( Olivec_Canvas oc , int cx , int cy , int rx , int ry , uint32_t color )
```

**Native result:** `void`.

**Call shape [`olivec_ellipse`](../image.lm2#L73600):**

```lm2
image\olive\olivec_ellipse(input_oc input_cx input_cy input_rx input_ry input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-592)

Source: [olive.c:423](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L423) · [olive.c:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L423)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_ellipse](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L423)


<a id="method-capi_df883c9ef71b0a37"></a>
## `olivec_fill`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Canvas view containing the destination pixels, dimensions and row stride. † |
| `color` | `uint32_t` | Packed drawing color. † |

```c
static inline void olivec_fill ( Olivec_Canvas oc , uint32_t color )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
{
    angle += 0.25*PI*dt;

    Olivec_Canvas oc = olivec_canvas(pixels, WIDTH, HEIGHT, WIDTH);

    olivec_fill(oc, BACKGROUND_COLOR);
    for (int ix = 0; ix < GRID_COUNT; ++ix) {
        for (int iy = 0; iy < GRID_COUNT; ++iy) {
            for (int iz = 0; iz < GRID_COUNT; ++iz) {
                float x = ix*GRID_PAD - GRID_SIZE/2;
                float y = iy*GRID_PAD - GRID_SIZE/2;
                float z = Z_START + iz*GRID_PAD;

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Интерактивный терминал с ANSI-последовательностями.

**Call shape [`olivec_fill`](../image.lm2#L73665):**

```lm2
image\olive\olivec_fill(input_oc input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-554)

Source: [olive.c:419](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L419) · [dots3d.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L29) · [olive.c:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L419)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_fill](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L419)


<a id="method-capi_e48062f17698344a"></a>
## `olivec_frame`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Canvas view containing the destination pixels, dimensions and row stride. † |
| `x` | `int` | Horizontal coordinate of the position or rectangle origin. † |
| `y` | `int` | Vertical coordinate of the position or rectangle origin. † |
| `w` | `int` | Requested width of the rectangle or resampled sprite. † |
| `h` | `int` | Requested height of the rectangle or resampled sprite. † |
| `thiccness` | `size_t` | Thickness of the rectangular frame. † |
| `color` | `uint32_t` | Packed drawing color. † |

```c
static inline void olivec_frame ( Olivec_Canvas oc , int x , int y , int w , int h , size_t thiccness , uint32_t color )
```

**Native result:** `void`.

**Call shape [`olivec_frame`](../image.lm2#L73581):**

```lm2
image\olive\olivec_frame(input_oc input_x input_y input_w input_h input_thiccness input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-574)

Source: [olive.c:421](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L421) · [olive.c:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L421)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_frame](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L421)


<a id="method-capi_72a92ba9e6bc5650"></a>
## `olivec_in_bounds`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Canvas view containing the destination pixels, dimensions and row stride. † |
| `x` | `int` | Horizontal coordinate of the position or rectangle origin. † |
| `y` | `int` | Vertical coordinate of the position or rectangle origin. † |

**LMX result type:** `native_bool`.

```c
static inline bool olivec_in_bounds ( Olivec_Canvas oc , int x , int y )
```

**Native result:** `bool`.

**Call shape [`olivec_in_bounds`](../image.lm2#L73344):**

```lm2
image\olive\olivec_in_bounds(input_oc input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-638)

Source: [olive.c:417](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L417) · [olive.c:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L417)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_in_bounds](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L417)


<a id="method-capi_f122704adca9e1c9"></a>
## `olivec_line`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Canvas view containing the destination pixels, dimensions and row stride. † |
| `x1` | `int` | Horizontal coordinate of vertex 1. † |
| `y1` | `int` | Vertical coordinate of vertex 1. † |
| `x2` | `int` | Horizontal coordinate of vertex 2. † |
| `y2` | `int` | Vertical coordinate of vertex 2. † |
| `color` | `uint32_t` | Packed drawing color. † |

```c
static inline void olivec_line ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , uint32_t color )
```

TODO: lines with different thiccness

TODO: AA for line

**Native result:** `void`.

**Call shape [`olivec_line`](../image.lm2#L73619):**

```lm2
image\olive\olivec_line(input_oc input_x1 input_y1 input_x2 input_y2 input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-644)

Source: [olive.c:643](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L643) · [olive.c:424](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L424) · [olive.c:425](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L425) · [olive.c:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L425)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_line](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L425)


<a id="method-capi_40b10d4f82dc2b17"></a>
## `olivec_normalize_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `int` | Horizontal coordinate of the position or rectangle origin. † |
| `y` | `int` | Vertical coordinate of the position or rectangle origin. † |
| `w` | `int` | Requested width of the rectangle or resampled sprite. † |
| `h` | `int` | Requested height of the rectangle or resampled sprite. † |
| `canvas_width` | `size_t` | Width of the canvas used for clipping. † |
| `canvas_height` | `size_t` | Height of the canvas used for clipping. † |
| `nr` | `@Olivec_Normalized_Rect` | Result structure receiving the normalized and clipped rectangle. † |

**LMX result type:** `native_bool`.

```c
static inline bool olivec_normalize_rect ( int x , int y , int w , int h , size_t canvas_width , size_t canvas_height , Olivec_Normalized_Rect * nr )
```

The point of this function is to produce two ranges x1..x2 and y1..y2 that are guaranteed to be safe to iterate over the canvas of size pixels_width by pixels_height without any boundary checks.

Olivec_Normalized_Rect nr = {0};
if (olivec_normalize_rect(x, y, w, h, WIDTH, HEIGHT, &nr)) {
for (int x = nr.x1; x <= nr.x2; ++x) {
for (int y = nr.y1; y <= nr.y2; ++y) {
OLIVEC_PIXEL(oc, x, y) = 0x69696969;
}
}
} else {
// Rectangle is invisible cause it's completely out-of-bounds
}

**Native result:** `bool`.

**Call shape [`olivec_normalize_rect`](../image.lm2#L73720):**

```lm2
image\olive\olivec_normalize_rect(input_x input_y input_w input_h input_canvas_width input_canvas_height input_nr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-480)

Source: [olive.c:449](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L449) · [olive.c:461](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L461) · [olive.c:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L461)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_normalize_rect](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L461)


<a id="method-capi_c48b262c45308fc4"></a>
## `olivec_normalize_triangle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `width` | `size_t` | Width of the clipping canvas. † |
| `height` | `size_t` | Height of the clipping canvas. † |
| `x1` | `int` | Horizontal coordinate of vertex 1. † |
| `y1` | `int` | Vertical coordinate of vertex 1. † |
| `x2` | `int` | Horizontal coordinate of vertex 2. † |
| `y2` | `int` | Vertical coordinate of vertex 2. † |
| `x3` | `int` | Horizontal coordinate of vertex 3. † |
| `y3` | `int` | Vertical coordinate of vertex 3. † |
| `lx` | `@int` | Result location for the clipped minimum x coordinate. † |
| `hx` | `@int` | Result location for the clipped maximum x coordinate. † |
| `ly` | `@int` | Result location for the clipped minimum y coordinate. † |
| `hy` | `@int` | Result location for the clipped maximum y coordinate. † |

**LMX result type:** `native_bool`.

```c
static inline bool olivec_normalize_triangle ( size_t width , size_t height , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , int * lx , int * hx , int * ly , int * hy )
```

**Native result:** `bool`.

**Call shape [`olivec_normalize_triangle`](../image.lm2#L73780):**

```lm2
image\olive\olivec_normalize_triangle(input_width input_height input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_lx input_hx input_ly input_hy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-757)

Source: [olive.c:426](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L426) · [olive.c:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L426)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_normalize_triangle](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L426)


<a id="method-capi_4722bec7f1f36495"></a>
## `olivec_pixel_bilinear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sprite` | `Olivec_Canvas` | Source canvas containing the sprite pixels. † |
| `nx` | `int` | Horizontal position in the resampled sprite grid. † |
| `ny` | `int` | Vertical position in the resampled sprite grid. † |
| `w` | `int` | Requested width of the rectangle or resampled sprite. † |
| `h` | `int` | Requested height of the rectangle or resampled sprite. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t olivec_pixel_bilinear ( Olivec_Canvas sprite , int nx , int ny , int w , int h )
```

TODO: olivec_pixel_bilinear does not check for out-of-bounds But maybe it shouldn't. Maybe it's a responsibility of the caller of the function.

**Native result:** `uint32_t`.

**Call shape [`olivec_pixel_bilinear`](../image.lm2#L73381):**

```lm2
image\olive\olivec_pixel_bilinear(input_sprite input_nx input_ny input_w input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-957)

Source: [olive.c:955](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L955) · [olive.c:437](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L437) · [olive.c:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L437)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_pixel_bilinear](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L437)


<a id="method-capi_259a65bacebe7e97"></a>
## `olivec_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Canvas view containing the destination pixels, dimensions and row stride. † |
| `x` | `int` | Horizontal coordinate of the position or rectangle origin. † |
| `y` | `int` | Vertical coordinate of the position or rectangle origin. † |
| `w` | `int` | Requested width of the rectangle or resampled sprite. † |
| `h` | `int` | Requested height of the rectangle or resampled sprite. † |
| `color` | `uint32_t` | Packed drawing color. † |

```c
static inline void olivec_rect ( Olivec_Canvas oc , int x , int y , int w , int h , uint32_t color )
```

**Native result:** `void`.

**Call shape [`olivec_rect`](../image.lm2#L73637):**

```lm2
image\olive\olivec_rect(input_oc input_x input_y input_w input_h input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-563)

Source: [olive.c:420](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L420) · [olive.c:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L420)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_rect](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L420)


<a id="method-capi_53acd31effbfe88a"></a>
## `olivec_sprite_blend`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Canvas view containing the destination pixels, dimensions and row stride. † |
| `x` | `int` | Horizontal coordinate of the position or rectangle origin. † |
| `y` | `int` | Vertical coordinate of the position or rectangle origin. † |
| `w` | `int` | Requested width of the rectangle or resampled sprite. † |
| `h` | `int` | Requested height of the rectangle or resampled sprite. † |
| `sprite` | `Olivec_Canvas` | Source canvas containing the sprite pixels. † |

```c
static inline void olivec_sprite_blend ( Olivec_Canvas oc , int x , int y , int w , int h , Olivec_Canvas sprite )
```

**Native result:** `void`.

**Call shape [`olivec_sprite_blend`](../image.lm2#L73400):**

```lm2
image\olive\olivec_sprite_blend(input_oc input_x input_y input_w input_h input_sprite)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-911)

Source: [olive.c:434](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L434) · [olive.c:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L434)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_sprite_blend](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L434)


<a id="method-capi_1a8016188a31f69b"></a>
## `olivec_sprite_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Canvas view containing the destination pixels, dimensions and row stride. † |
| `x` | `int` | Horizontal coordinate of the position or rectangle origin. † |
| `y` | `int` | Vertical coordinate of the position or rectangle origin. † |
| `w` | `int` | Requested width of the rectangle or resampled sprite. † |
| `h` | `int` | Requested height of the rectangle or resampled sprite. † |
| `sprite` | `Olivec_Canvas` | Source canvas containing the sprite pixels. † |

```c
static inline void olivec_sprite_copy ( Olivec_Canvas oc , int x , int y , int w , int h , Olivec_Canvas sprite )
```

**Native result:** `void`.

**Call shape [`olivec_sprite_copy`](../image.lm2#L73410):**

```lm2
image\olive\olivec_sprite_copy(input_oc input_x input_y input_w input_h input_sprite)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-932)

Source: [olive.c:435](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L435) · [olive.c:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L435)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_sprite_copy](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L435)


<a id="method-capi_d78e2fb7afe62b67"></a>
## `olivec_sprite_copy_bilinear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Canvas view containing the destination pixels, dimensions and row stride. † |
| `x` | `int` | Horizontal coordinate of the position or rectangle origin. † |
| `y` | `int` | Vertical coordinate of the position or rectangle origin. † |
| `w` | `int` | Requested width of the rectangle or resampled sprite. † |
| `h` | `int` | Requested height of the rectangle or resampled sprite. † |
| `sprite` | `Olivec_Canvas` | Source canvas containing the sprite pixels. † |

```c
static inline void olivec_sprite_copy_bilinear ( Olivec_Canvas oc , int x , int y , int w , int h , Olivec_Canvas sprite )
```

**Native result:** `void`.

**Call shape [`olivec_sprite_copy_bilinear`](../image.lm2#L73420):**

```lm2
image\olive\olivec_sprite_copy_bilinear(input_oc input_x input_y input_w input_h input_sprite)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-997)

Source: [olive.c:436](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L436) · [olive.c:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L436)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_sprite_copy_bilinear](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L436)


<a id="method-capi_7b79d42358deb4c8"></a>
## `olivec_subcanvas`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Canvas view containing the destination pixels, dimensions and row stride. † |
| `x` | `int` | Horizontal coordinate of the position or rectangle origin. † |
| `y` | `int` | Vertical coordinate of the position or rectangle origin. † |
| `w` | `int` | Requested width of the rectangle or resampled sprite. † |
| `h` | `int` | Requested height of the rectangle or resampled sprite. † |

**LMX result type:** `Olivec_Canvas`.

```c
static inline Olivec_Canvas olivec_subcanvas ( Olivec_Canvas oc , int x , int y , int w , int h )
```

**Native result:** `Olivec_Canvas`.

**Upstream usage excerpt:**

```c
    vc_term_resize_char_canvas(oc.width, oc.height);
}

for (size_t y = 0; y < vc_term_scaled_down_height; ++y) {
    for (size_t x = 0; x < vc_term_scaled_down_width; ++x) {
        Olivec_Canvas soc = olivec_subcanvas(oc, x*VC_TERM_SCALE_DOWN_FACTOR, y*VC_TERM_SCALE_DOWN_FACTOR, VC_TERM_SCALE_DOWN_FACTOR, VC_TERM_SCALE_DOWN_FACTOR);
        uint32_t cp = vc_term_compress_pixels_chunk(soc);
        int r = OLIVEC_RED(cp);
        int g = OLIVEC_GREEN(cp);
        int b = OLIVEC_BLUE(cp);
        int a = OLIVEC_ALPHA(cp);
        r = a*r/255;
        g = a*g/255;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

**Call shape [`olivec_subcanvas`](../image.lm2#L73362):**

```lm2
image\olive\olivec_subcanvas(input_oc input_x input_y input_w input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-517)

Source: [olive.c:416](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L416) · [vc.c:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/vc.c#L528) · [olive.c:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L416)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_subcanvas](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L416)


<a id="method-capi_91dd8ebf683f2dd3"></a>
## `olivec_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Canvas view containing the destination pixels, dimensions and row stride. † |
| `text` | `const_char_ptr` | Character data processed by this text operation. † |
| `x` | `int` | Horizontal coordinate of the position or rectangle origin. † |
| `y` | `int` | Vertical coordinate of the position or rectangle origin. † |
| `font` | `Olivec_Font` | Bitmap font and its glyph dimensions. † |
| `size` | `size_t` | Scale applied to each bitmap-font glyph pixel. † |
| `color` | `uint32_t` | Packed drawing color. † |

```c
static inline void olivec_text ( Olivec_Canvas oc , const char * text , int x , int y , Olivec_Font font , size_t size , uint32_t color )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
            }
        }
    }

    size_t size = 8;
    olivec_text(oc, "aboba", ABOBA_PADDING, HEIGHT - ABOBA_PADDING - olivec_default_font.height*size, olivec_default_font, size, 0xFFFFFFFF);

    return oc;
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Интерактивный терминал с ANSI-последовательностями.

**Call shape [`olivec_text`](../image.lm2#L73330):**

```lm2
image\olive\olivec_text(input_oc input_text input_x input_y input_font input_size input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-891)

Source: [olive.c:433](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L433) · [dots3d.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L65) · [olive.c:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L433)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_text](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L433)


<a id="method-capi_ef98a55772782ac9"></a>
## `olivec_triangle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Canvas view containing the destination pixels, dimensions and row stride. † |
| `x1` | `int` | Horizontal coordinate of vertex 1. † |
| `y1` | `int` | Vertical coordinate of vertex 1. † |
| `x2` | `int` | Horizontal coordinate of vertex 2. † |
| `y2` | `int` | Vertical coordinate of vertex 2. † |
| `x3` | `int` | Horizontal coordinate of vertex 3. † |
| `y3` | `int` | Vertical coordinate of vertex 3. † |
| `color` | `uint32_t` | Packed drawing color. † |

```c
static inline void olivec_triangle ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , uint32_t color )
```

TODO: AA for triangle

**Native result:** `void`.

**Call shape [`olivec_triangle`](../image.lm2#L73533):**

```lm2
image\olive\olivec_triangle(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-876)

Source: [olive.c:875](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L875) · [olive.c:428](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L428) · [olive.c:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L428)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_triangle](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L428)


<a id="method-capi_67b1a70f34528390"></a>
## `olivec_triangle3c`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Canvas view containing the destination pixels, dimensions and row stride. † |
| `x1` | `int` | Horizontal coordinate of vertex 1. † |
| `y1` | `int` | Vertical coordinate of vertex 1. † |
| `x2` | `int` | Horizontal coordinate of vertex 2. † |
| `y2` | `int` | Vertical coordinate of vertex 2. † |
| `x3` | `int` | Horizontal coordinate of vertex 3. † |
| `y3` | `int` | Vertical coordinate of vertex 3. † |
| `c1` | `uint32_t` | Packed color at vertex 1. † |
| `c2` | `uint32_t` | Packed color at vertex 2. † |
| `c3` | `uint32_t` | Packed color at vertex 3. † |

```c
static inline void olivec_triangle3c ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , uint32_t c1 , uint32_t c2 , uint32_t c3 )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    float x2 = WIDTH/8, y2 = HEIGHT/2;
    float x3 = WIDTH*7/8, y3 = HEIGHT*7/8;
    rotate_point(&x1, &y1);
    rotate_point(&x2, &y2);
    rotate_point(&x3, &y3);
    olivec_triangle3c(oc, x1, y1, x2, y2, x3, y3, 0xFF2020FF, 0xFF20FF20, 0xFFFF2020);
}

// Circle
{
    float x = circle_x + circle_dx*dt;
    if (x - CIRCLE_RADIUS < 0 || x + CIRCLE_RADIUS >= WIDTH) {
        circle_dx *= -1;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Интерактивный терминал с ANSI-последовательностями.

**Call shape [`olivec_triangle3c`](../image.lm2#L73560):**

```lm2
image\olive\olivec_triangle3c(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_c1 input_c2 input_c3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-784)

Source: [olive.c:429](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L429) · [triangle.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/triangle.c#L49) · [olive.c:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L429)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_triangle3c](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L429)


<a id="method-capi_a3daab9f275e26b5"></a>
## `olivec_triangle3uv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Canvas view containing the destination pixels, dimensions and row stride. † |
| `x1` | `int` | Horizontal coordinate of vertex 1. † |
| `y1` | `int` | Vertical coordinate of vertex 1. † |
| `x2` | `int` | Horizontal coordinate of vertex 2. † |
| `y2` | `int` | Vertical coordinate of vertex 2. † |
| `x3` | `int` | Horizontal coordinate of vertex 3. † |
| `y3` | `int` | Vertical coordinate of vertex 3. † |
| `tx1` | `float` | Horizontal texture coordinate at vertex 1. † |
| `ty1` | `float` | Vertical texture coordinate at vertex 1. † |
| `tx2` | `float` | Horizontal texture coordinate at vertex 2. † |
| `ty2` | `float` | Vertical texture coordinate at vertex 2. † |
| `tx3` | `float` | Horizontal texture coordinate at vertex 3. † |
| `ty3` | `float` | Vertical texture coordinate at vertex 3. † |
| `z1` | `float` | Depth-related value associated with vertex 1 for interpolation. † |
| `z2` | `float` | Depth-related value associated with vertex 2 for interpolation. † |
| `z3` | `float` | Depth-related value associated with vertex 3 for interpolation. † |
| `texture` | `Olivec_Canvas` | Source canvas sampled as the triangle texture. † |

```c
static inline void olivec_triangle3uv ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , float tx1 , float ty1 , float tx2 , float ty2 , float tx3 , float ty3 , float z1 , float z2 , float z3 , Olivec_Canvas texture )
```

**Native result:** `void`.

**Call shape [`olivec_triangle3uv`](../image.lm2#L73488):**

```lm2
image\olive\olivec_triangle3uv(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_tx1 input_ty1 input_tx2 input_ty2 input_tx3 input_ty3 input_z1 input_z2 input_z3 input_texture)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-816)

Source: [olive.c:431](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L431) · [olive.c:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L431)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_triangle3uv](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L431)


<a id="method-capi_1cf1fd9093b0bd61"></a>
## `olivec_triangle3uv_bilinear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Canvas view containing the destination pixels, dimensions and row stride. † |
| `x1` | `int` | Horizontal coordinate of vertex 1. † |
| `y1` | `int` | Vertical coordinate of vertex 1. † |
| `x2` | `int` | Horizontal coordinate of vertex 2. † |
| `y2` | `int` | Vertical coordinate of vertex 2. † |
| `x3` | `int` | Horizontal coordinate of vertex 3. † |
| `y3` | `int` | Vertical coordinate of vertex 3. † |
| `tx1` | `float` | Horizontal texture coordinate at vertex 1. † |
| `ty1` | `float` | Vertical texture coordinate at vertex 1. † |
| `tx2` | `float` | Horizontal texture coordinate at vertex 2. † |
| `ty2` | `float` | Vertical texture coordinate at vertex 2. † |
| `tx3` | `float` | Horizontal texture coordinate at vertex 3. † |
| `ty3` | `float` | Vertical texture coordinate at vertex 3. † |
| `z1` | `float` | Depth-related value associated with vertex 1 for interpolation. † |
| `z2` | `float` | Depth-related value associated with vertex 2 for interpolation. † |
| `z3` | `float` | Depth-related value associated with vertex 3 for interpolation. † |
| `texture` | `Olivec_Canvas` | Source canvas sampled as the triangle texture. † |

```c
static inline void olivec_triangle3uv_bilinear ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , float tx1 , float ty1 , float tx2 , float ty2 , float tx3 , float ty3 , float z1 , float z2 , float z3 , Olivec_Canvas texture )
```

**Native result:** `void`.

**Call shape [`olivec_triangle3uv_bilinear`](../image.lm2#L73509):**

```lm2
image\olive\olivec_triangle3uv_bilinear(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_tx1 input_ty1 input_tx2 input_ty2 input_tx3 input_ty3 input_z1 input_z2 input_z3 input_texture)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-843)

Source: [olive.c:432](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L432) · [olive.c:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L432)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_triangle3uv_bilinear](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L432)


<a id="method-capi_e6b34a0c406fae41"></a>
## `olivec_triangle3z`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Canvas view containing the destination pixels, dimensions and row stride. † |
| `x1` | `int` | Horizontal coordinate of vertex 1. † |
| `y1` | `int` | Vertical coordinate of vertex 1. † |
| `x2` | `int` | Horizontal coordinate of vertex 2. † |
| `y2` | `int` | Vertical coordinate of vertex 2. † |
| `x3` | `int` | Horizontal coordinate of vertex 3. † |
| `y3` | `int` | Vertical coordinate of vertex 3. † |
| `z1` | `float` | Depth-related value associated with vertex 1 for interpolation. † |
| `z2` | `float` | Depth-related value associated with vertex 2 for interpolation. † |
| `z3` | `float` | Depth-related value associated with vertex 3 for interpolation. † |

```c
static inline void olivec_triangle3z ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , float z1 , float z2 , float z3 )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c

    Vector2 p1 = project_2d_scr(project_3d_2d(v1));
    Vector2 p2 = project_2d_scr(project_3d_2d(v2));
    Vector2 p3 = project_2d_scr(project_3d_2d(v3));

    olivec_triangle3z(zb1, p1.x, p1.y, p2.x, p2.y, p3.x, p3.y, 1.0f/v1.z, 1.0f/v2.z, 1.0f/v3.z);
    olivec_triangle3c(oc1, p1.x, p1.y, p2.x, p2.y, p3.x, p3.y, 0xFF1818FF, 0xFF18FF18, 0xFFFF1818);
}

Olivec_Canvas oc2 = olivec_canvas(pixels2, WIDTH, HEIGHT, WIDTH);
olivec_fill(oc2, 0xFF181818);
Olivec_Canvas zb2 = olivec_canvas((uint32_t*)zbuffer2, WIDTH, HEIGHT, WIDTH);
olivec_fill(zb2, 0);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Интерактивный терминал с ANSI-последовательностями.

**Call shape [`olivec_triangle3z`](../image.lm2#L73447):**

```lm2
image\olive\olivec_triangle3z(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_z1 input_z2 input_z3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [olive.c:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-800)

Source: [olive.c:430](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L430) · [triangle3d.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/triangle3d.c#L73) · [olive.c:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L430)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_triangle3z](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L430)
