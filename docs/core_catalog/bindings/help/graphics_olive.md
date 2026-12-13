# graphics:olive — method reference

Pinned source version: `e2a3edb585ea`. License: MIT.

<a id="example"></a>
## LMX example · `olivec_in_bounds`

Test whether pixel (1, 2) lies inside a canvas two pixels wide and three high.

```lm2
LastPixel:
    image\olive\Olivec_Canvas: canvas
    return: native_bool
    run:
        int: column := 1
        int: row := 2
        return: image\olive\olivec_in_bounds(canvas column row)
```

Coordinates start at zero. The method confirms this is the last valid position along both axes.

[`olivec_in_bounds`](#method-capi_72a92ba9e6bc5650)

## Practical examples

- [Clip a rectangle to the image boundary](#scenario-more_systems_olive_clipped_rect)

## Function examples

[`olivec_barycentric`](#worked-capi_c8ba4b084c05d9cb) · [`olivec_blend_color`](#worked-capi_b8fc14b5872f4673) · [`olivec_frame`](#worked-capi_e48062f17698344a) · [`olivec_pixel_bilinear`](#worked-capi_4722bec7f1f36495)

[`olivec_sprite_blend`](#worked-capi_53acd31effbfe88a)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_c8ba4b084c05d9cb"></a>
## `olivec_barycentric`

NOTE: we imply u3 = det - u1 - u2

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

**Native result:** `bool`.

**Call shape [`olivec_barycentric`](../image.lm2#L73016):**

```lm2
image\olive\olivec_barycentric(input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_xp input_yp input_u1 input_u2 input_det)
```

<a id="worked-capi_c8ba4b084c05d9cb"></a>
**LMX example · `olivec_barycentric`**

Record the answer from `olivec_barycentric` and count true results.

```lm2
int: matches := 0
native_bool: flag := image\olive\olivec_barycentric(x1 y1 x2 y2 x3 y3 xp yp u1 u2 det)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [olive.c:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-744)

Source: [olive.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-743) · [olive.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-427) · [olive.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-427)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:427 (olive: olivec_barycentric)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-427)


<a id="method-capi_b8fc14b5872f4673"></a>
## `olivec_blend_color`

TODO: custom pixel formats Maybe we can store pixel format info in Olivec_Canvas

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c1` | `@uint32_t` | Destination packed color, updated by alpha blending. † |
| `c2` | `uint32_t` | Source packed color blended over the destination. † |

```c
static inline void olivec_blend_color ( uint32_t * c1 , uint32_t c2 )
```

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

Use an interactive terminal supporting ANSI escape sequences. Example license — MIT.

**Call shape [`olivec_blend_color`](../image.lm2#L73068):**

```lm2
image\olive\olivec_blend_color(input_c1 input_c2)
```

<a id="worked-capi_b8fc14b5872f4673"></a>
**LMX example · `olivec_blend_color`**

Count calls to `olivec_blend_color` while processing the next item.

```lm2
if: hasItem
    image\olive\olivec_blend_color(c1 c2)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**C implementation:** [olive.c:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-535)

Source: [olive.c:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-527) · [olive.c:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-418) · [triangle3d.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Folive%2Fdemos%2Ftriangle3d.c&lang=en#line-108) · [olive.c:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-418)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:418 (olive: olivec_blend_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-418)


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

Use an interactive terminal supporting ANSI escape sequences. Example license — MIT.

**Call shape [`olivec_canvas`](../image.lm2#L73056):**

```lm2
image\olive\olivec_canvas(input_pixels input_width input_height input_stride)
```

**C implementation:** [olive.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-469)

Source: [olive.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-415) · [dots3d.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Folive%2Fdemos%2Fdots3d.c&lang=en#line-27) · [olive.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-415)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:415 (olive: olivec_canvas)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-415)

<a id="scenario-more_systems_olive_clipped_rect"></a>
**Clip a rectangle to the image boundary**

Create a 4 × 3 image of 32-bit pixels and draw an opaque rectangle that starts beyond its left edge.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"

MoreSystemsOliveClippedRect:
    return: int
    run:
        [12]uint: pixels
        image\olive\Olivec_Canvas: canvas := image\olive\olivec_canvas(@pixels[0] 4 3 4)
        image\olive\olivec_fill(canvas 0xff000000)
        image\olive\olivec_rect(canvas, -1, 1, 3, 2, 0xff0000ff)
        int: y := 0
        while: y < 3
            int: x := 0
            while: x < 4
                uint: expected := 0xff000000
                if: y >= 1 && x < 2
                    expected := 0xff0000ff
                Standard\assert(pixels[y * 4 + x] = expected)
                x += 1
            y += 1
        Standard\puts("clipped rectangle: 4 pixels")
        return: 0
```

Exactly four visible pixels in the bottom two rows are painted. The remaining pixels retain the background colour.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_olive_clipped_rect.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_olive_clipped_rect.lm3&lang=en&ref=main#line-1)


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

Use an interactive terminal supporting ANSI escape sequences. Example license — MIT.

**Call shape [`olivec_circle`](../image.lm2#L72974):**

```lm2
image\olive\olivec_circle(input_oc input_cx input_cy input_r input_color)
```

**C implementation:** [olive.c:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-612)

Source: [olive.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-422) · [dots3d.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Folive%2Fdemos%2Fdots3d.c&lang=en#line-59) · [olive.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-422)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:422 (olive: olivec_circle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-422)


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

**Call shape [`olivec_ellipse`](../image.lm2#L72920):**

```lm2
image\olive\olivec_ellipse(input_oc input_cx input_cy input_rx input_ry input_color)
```

**C implementation:** [olive.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-592)

Source: [olive.c:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-423) · [olive.c:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-423)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:423 (olive: olivec_ellipse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-423)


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

Use an interactive terminal supporting ANSI escape sequences. Example license — MIT.

**Call shape [`olivec_fill`](../image.lm2#L72985):**

```lm2
image\olive\olivec_fill(input_oc input_color)
```

**C implementation:** [olive.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-554)

Source: [olive.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-419) · [dots3d.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Folive%2Fdemos%2Fdots3d.c&lang=en#line-29) · [olive.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-419)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:419 (olive: olivec_fill)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-419)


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

**Call shape [`olivec_frame`](../image.lm2#L72901):**

```lm2
image\olive\olivec_frame(input_oc input_x input_y input_w input_h input_thiccness input_color)
```

<a id="worked-capi_e48062f17698344a"></a>
**LMX example · `olivec_frame`**

Count calls to `olivec_frame` while processing the next item.

```lm2
if: hasItem
    image\olive\olivec_frame(oc x y w h thiccness color)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**C implementation:** [olive.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-574)

Source: [olive.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-421) · [olive.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-421)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:421 (olive: olivec_frame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-421)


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

**Call shape [`olivec_in_bounds`](../image.lm2#L72664):**

```lm2
image\olive\olivec_in_bounds(input_oc input_x input_y)
```

**C implementation:** [olive.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-638)

Source: [olive.c:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-417) · [olive.c:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-417)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:417 (olive: olivec_in_bounds)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-417)


<a id="method-capi_f122704adca9e1c9"></a>
## `olivec_line`

TODO: lines with different thiccness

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

**Native result:** `void`.

**Call shape [`olivec_line`](../image.lm2#L72939):**

```lm2
image\olive\olivec_line(input_oc input_x1 input_y1 input_x2 input_y2 input_color)
```

<details>
<summary>Details from the library documentation</summary>

TODO: AA for line

</details>

**C implementation:** [olive.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-644)

Source: [olive.c:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-643) · [olive.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-424) · [olive.c:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-425) · [olive.c:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-425)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:425 (olive: olivec_line)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-425)


<a id="method-capi_40b10d4f82dc2b17"></a>
## `olivec_normalize_rect`

The point of this function is to produce two ranges x1..x2 and y1..y2 that are guaranteed to be safe to iterate over the canvas of size pixels_width by pixels_height without any boundary checks.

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

**Native result:** `bool`.

**Call shape [`olivec_normalize_rect`](../image.lm2#L73040):**

```lm2
image\olive\olivec_normalize_rect(input_x input_y input_w input_h input_canvas_width input_canvas_height input_nr)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [olive.c:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-480)

Source: [olive.c:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-449) · [olive.c:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-461) · [olive.c:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-461)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:461 (olive: olivec_normalize_rect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-461)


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

**Call shape [`olivec_normalize_triangle`](../image.lm2#L73100):**

```lm2
image\olive\olivec_normalize_triangle(input_width input_height input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_lx input_hx input_ly input_hy)
```

**C implementation:** [olive.c:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-757)

Source: [olive.c:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-426) · [olive.c:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-426)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:426 (olive: olivec_normalize_triangle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-426)


<a id="method-capi_4722bec7f1f36495"></a>
## `olivec_pixel_bilinear`

TODO: olivec_pixel_bilinear does not check for out-of-bounds But maybe it shouldn't. Maybe it's a responsibility of the caller of the function.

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

**Native result:** `uint32_t`.

**Call shape [`olivec_pixel_bilinear`](../image.lm2#L72701):**

```lm2
image\olive\olivec_pixel_bilinear(input_sprite input_nx input_ny input_w input_h)
```

<a id="worked-capi_4722bec7f1f36495"></a>
**LMX example · `olivec_pixel_bilinear`**

Compare the result of `olivec_pixel_bilinear` with a reference value `expected` of the same type.

```lm2
uint32_t: observed := image\olive\olivec_pixel_bilinear(sprite nx ny w h)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [olive.c:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-957)

Source: [olive.c:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-955) · [olive.c:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-437) · [olive.c:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-437)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:437 (olive: olivec_pixel_bilinear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-437)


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

**Call shape [`olivec_rect`](../image.lm2#L72957):**

```lm2
image\olive\olivec_rect(input_oc input_x input_y input_w input_h input_color)
```

**C implementation:** [olive.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-563)

Source: [olive.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-420) · [olive.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-420)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:420 (olive: olivec_rect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-420)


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

**Call shape [`olivec_sprite_blend`](../image.lm2#L72720):**

```lm2
image\olive\olivec_sprite_blend(input_oc input_x input_y input_w input_h input_sprite)
```

<a id="worked-capi_53acd31effbfe88a"></a>
**LMX example · `olivec_sprite_blend`**

Count calls to `olivec_sprite_blend` while processing the next item.

```lm2
if: hasItem
    image\olive\olivec_sprite_blend(oc x y w h sprite)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**C implementation:** [olive.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-911)

Source: [olive.c:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-434) · [olive.c:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-434)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:434 (olive: olivec_sprite_blend)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-434)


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

**Call shape [`olivec_sprite_copy`](../image.lm2#L72730):**

```lm2
image\olive\olivec_sprite_copy(input_oc input_x input_y input_w input_h input_sprite)
```

**C implementation:** [olive.c:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-932)

Source: [olive.c:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-435) · [olive.c:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-435)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:435 (olive: olivec_sprite_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-435)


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

**Call shape [`olivec_sprite_copy_bilinear`](../image.lm2#L72740):**

```lm2
image\olive\olivec_sprite_copy_bilinear(input_oc input_x input_y input_w input_h input_sprite)
```

**C implementation:** [olive.c:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-997)

Source: [olive.c:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-436) · [olive.c:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-436)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:436 (olive: olivec_sprite_copy_bilinear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-436)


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

Example license — MIT.

**Call shape [`olivec_subcanvas`](../image.lm2#L72682):**

```lm2
image\olive\olivec_subcanvas(input_oc input_x input_y input_w input_h)
```

**C implementation:** [olive.c:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-517)

Source: [olive.c:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-416) · [vc.c:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Folive%2Fdemos%2Fvc.c&lang=en#line-528) · [olive.c:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-416)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:416 (olive: olivec_subcanvas)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-416)


<a id="method-capi_91dd8ebf683f2dd3"></a>
## `olivec_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Canvas view containing the destination pixels, dimensions and row stride. † |
| `text` | `const: @char` | Character data processed by this text operation. † |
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

Use an interactive terminal supporting ANSI escape sequences. Example license — MIT.

**Call shape [`olivec_text`](../image.lm2#L72650):**

```lm2
image\olive\olivec_text(input_oc input_text input_x input_y input_font input_size input_color)
```

**C implementation:** [olive.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-891)

Source: [olive.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-433) · [dots3d.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Folive%2Fdemos%2Fdots3d.c&lang=en#line-65) · [olive.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-433)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:433 (olive: olivec_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-433)


<a id="method-capi_ef98a55772782ac9"></a>
## `olivec_triangle`

TODO: AA for triangle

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

**Native result:** `void`.

**Call shape [`olivec_triangle`](../image.lm2#L72853):**

```lm2
image\olive\olivec_triangle(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_color)
```

**C implementation:** [olive.c:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-876)

Source: [olive.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-875) · [olive.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-428) · [olive.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-428)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:428 (olive: olivec_triangle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-428)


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

Use an interactive terminal supporting ANSI escape sequences. Example license — MIT.

**Call shape [`olivec_triangle3c`](../image.lm2#L72880):**

```lm2
image\olive\olivec_triangle3c(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_c1 input_c2 input_c3)
```

**C implementation:** [olive.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-784)

Source: [olive.c:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-429) · [triangle.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Folive%2Fdemos%2Ftriangle.c&lang=en#line-49) · [olive.c:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-429)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:429 (olive: olivec_triangle3c)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-429)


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

**Call shape [`olivec_triangle3uv`](../image.lm2#L72808):**

```lm2
image\olive\olivec_triangle3uv(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_tx1 input_ty1 input_tx2 input_ty2 input_tx3 input_ty3 input_z1 input_z2 input_z3 input_texture)
```

**C implementation:** [olive.c:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-816)

Source: [olive.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-431) · [olive.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-431)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:431 (olive: olivec_triangle3uv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-431)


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

**Call shape [`olivec_triangle3uv_bilinear`](../image.lm2#L72829):**

```lm2
image\olive\olivec_triangle3uv_bilinear(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_tx1 input_ty1 input_tx2 input_ty2 input_tx3 input_ty3 input_z1 input_z2 input_z3 input_texture)
```

**C implementation:** [olive.c:843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-843)

Source: [olive.c:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-432) · [olive.c:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-432)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:432 (olive: olivec_triangle3uv_bilinear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-432)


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

Use an interactive terminal supporting ANSI escape sequences. Example license — MIT.

**Call shape [`olivec_triangle3z`](../image.lm2#L72767):**

```lm2
image\olive\olivec_triangle3z(input_oc input_x1 input_y1 input_x2 input_y2 input_x3 input_y3 input_z1 input_z2 input_z3)
```

**C implementation:** [olive.c:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-800)

Source: [olive.c:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-430) · [triangle3d.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Folive%2Fdemos%2Ftriangle3d.c&lang=en#line-73) · [olive.c:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-430)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [C source: olive.c:430 (olive: olivec_triangle3z)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-430)
