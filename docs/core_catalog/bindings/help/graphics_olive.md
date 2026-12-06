# graphics:olive — method reference

Pinned source version: `e2a3edb585ea`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_c8ba4b084c05d9cb"></a>
## `olivec_barycentric`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x1` | `int` | Parameter of the source C declaration. |
| `y1` | `int` | Parameter of the source C declaration. |
| `x2` | `int` | Parameter of the source C declaration. |
| `y2` | `int` | Parameter of the source C declaration. |
| `x3` | `int` | Parameter of the source C declaration. |
| `y3` | `int` | Parameter of the source C declaration. |
| `xp` | `int` | Parameter of the source C declaration. |
| `yp` | `int` | Parameter of the source C declaration. |
| `u1` | `int *` | Parameter of the source C declaration. |
| `u2` | `int *` | Parameter of the source C declaration. |
| `det` | `int *` | Parameter of the source C declaration. |

```c
static inline bool olivec_barycentric ( int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , int xp , int yp , int * u1 , int * u2 , int * det )
```

NOTE: we imply u3 = det - u1 - u2

**Native result:** `bool`.

**Call shape:**

```lm2
image\olive\olivec_barycentric(x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; x3 := input_x3; y3 := input_y3; xp := input_xp; yp := input_yp; u1 := input_u1; u2 := input_u2; det := input_det)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:743](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L743) · [olive.c:427](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L427)


<a id="method-capi_b8fc14b5872f4673"></a>
## `olivec_blend_color`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c1` | `uint32_t *` | Parameter of the source C declaration. |
| `c2` | `uint32_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\olive\olivec_blend_color(c1 := input_c1; c2 := input_c2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:527](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L527) · [olive.c:418](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L418) · [triangle3d.c:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/triangle3d.c#L108)


<a id="method-capi_4d08bfbc3e4edc02"></a>
## `olivec_canvas`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pixels` | `uint32_t *` | Parameter of the source C declaration. |
| `width` | `size_t` | Parameter of the source C declaration. |
| `height` | `size_t` | Parameter of the source C declaration. |
| `stride` | `size_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\olive\olivec_canvas(pixels := input_pixels; width := input_width; height := input_height; stride := input_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:415](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L415) · [dots3d.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_34da2eadac15f32b"></a>
## `olivec_circle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Parameter of the source C declaration. |
| `cx` | `int` | Parameter of the source C declaration. |
| `cy` | `int` | Parameter of the source C declaration. |
| `r` | `int` | Parameter of the source C declaration. |
| `color` | `uint32_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\olive\olivec_circle(oc := input_oc; cx := input_cx; cy := input_cy; r := input_r; color := input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:422](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L422) · [dots3d.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L59)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5066820c9d23df8b"></a>
## `olivec_ellipse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Parameter of the source C declaration. |
| `cx` | `int` | Parameter of the source C declaration. |
| `cy` | `int` | Parameter of the source C declaration. |
| `rx` | `int` | Parameter of the source C declaration. |
| `ry` | `int` | Parameter of the source C declaration. |
| `color` | `uint32_t` | Parameter of the source C declaration. |

```c
static inline void olivec_ellipse ( Olivec_Canvas oc , int cx , int cy , int rx , int ry , uint32_t color )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\olive\olivec_ellipse(oc := input_oc; cx := input_cx; cy := input_cy; rx := input_rx; ry := input_ry; color := input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:423](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L423)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_df883c9ef71b0a37"></a>
## `olivec_fill`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Parameter of the source C declaration. |
| `color` | `uint32_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\olive\olivec_fill(oc := input_oc; color := input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:419](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L419) · [dots3d.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e48062f17698344a"></a>
## `olivec_frame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `thiccness` | `size_t` | Parameter of the source C declaration. |
| `color` | `uint32_t` | Parameter of the source C declaration. |

```c
static inline void olivec_frame ( Olivec_Canvas oc , int x , int y , int w , int h , size_t thiccness , uint32_t color )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\olive\olivec_frame(oc := input_oc; x := input_x; y := input_y; w := input_w; h := input_h; thiccness := input_thiccness; color := input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:421](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L421)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_72a92ba9e6bc5650"></a>
## `olivec_in_bounds`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |

```c
static inline bool olivec_in_bounds ( Olivec_Canvas oc , int x , int y )
```

**Native result:** `bool`.

**Call shape:**

```lm2
image\olive\olivec_in_bounds(oc := input_oc; x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:417](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L417)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f122704adca9e1c9"></a>
## `olivec_line`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Parameter of the source C declaration. |
| `x1` | `int` | Parameter of the source C declaration. |
| `y1` | `int` | Parameter of the source C declaration. |
| `x2` | `int` | Parameter of the source C declaration. |
| `y2` | `int` | Parameter of the source C declaration. |
| `color` | `uint32_t` | Parameter of the source C declaration. |

```c
static inline void olivec_line ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , uint32_t color )
```

TODO: lines with different thiccness

TODO: AA for line

**Native result:** `void`.

**Call shape:**

```lm2
image\olive\olivec_line(oc := input_oc; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; color := input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:643](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L643) · [olive.c:424](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L424) · [olive.c:425](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L425)


<a id="method-capi_40b10d4f82dc2b17"></a>
## `olivec_normalize_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `canvas_width` | `size_t` | Parameter of the source C declaration. |
| `canvas_height` | `size_t` | Parameter of the source C declaration. |
| `nr` | `Olivec_Normalized_Rect *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\olive\olivec_normalize_rect(x := input_x; y := input_y; w := input_w; h := input_h; canvas_width := input_canvas_width; canvas_height := input_canvas_height; nr := input_nr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:449](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L449) · [olive.c:461](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L461)


<a id="method-capi_c48b262c45308fc4"></a>
## `olivec_normalize_triangle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `width` | `size_t` | Parameter of the source C declaration. |
| `height` | `size_t` | Parameter of the source C declaration. |
| `x1` | `int` | Parameter of the source C declaration. |
| `y1` | `int` | Parameter of the source C declaration. |
| `x2` | `int` | Parameter of the source C declaration. |
| `y2` | `int` | Parameter of the source C declaration. |
| `x3` | `int` | Parameter of the source C declaration. |
| `y3` | `int` | Parameter of the source C declaration. |
| `lx` | `int *` | Parameter of the source C declaration. |
| `hx` | `int *` | Parameter of the source C declaration. |
| `ly` | `int *` | Parameter of the source C declaration. |
| `hy` | `int *` | Parameter of the source C declaration. |

```c
static inline bool olivec_normalize_triangle ( size_t width , size_t height , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , int * lx , int * hx , int * ly , int * hy )
```

**Native result:** `bool`.

**Call shape:**

```lm2
image\olive\olivec_normalize_triangle(width := input_width; height := input_height; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; x3 := input_x3; y3 := input_y3; lx := input_lx; hx := input_hx; ly := input_ly; hy := input_hy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:426](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L426)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4722bec7f1f36495"></a>
## `olivec_pixel_bilinear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sprite` | `Olivec_Canvas` | Parameter of the source C declaration. |
| `nx` | `int` | Parameter of the source C declaration. |
| `ny` | `int` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |

```c
static inline uint32_t olivec_pixel_bilinear ( Olivec_Canvas sprite , int nx , int ny , int w , int h )
```

TODO: olivec_pixel_bilinear does not check for out-of-bounds But maybe it shouldn't. Maybe it's a responsibility of the caller of the function.

**Native result:** `uint32_t`.

**Call shape:**

```lm2
image\olive\olivec_pixel_bilinear(sprite := input_sprite; nx := input_nx; ny := input_ny; w := input_w; h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:955](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L955) · [olive.c:437](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L437)


<a id="method-capi_259a65bacebe7e97"></a>
## `olivec_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `color` | `uint32_t` | Parameter of the source C declaration. |

```c
static inline void olivec_rect ( Olivec_Canvas oc , int x , int y , int w , int h , uint32_t color )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\olive\olivec_rect(oc := input_oc; x := input_x; y := input_y; w := input_w; h := input_h; color := input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:420](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L420)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_53acd31effbfe88a"></a>
## `olivec_sprite_blend`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `sprite` | `Olivec_Canvas` | Parameter of the source C declaration. |

```c
static inline void olivec_sprite_blend ( Olivec_Canvas oc , int x , int y , int w , int h , Olivec_Canvas sprite )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\olive\olivec_sprite_blend(oc := input_oc; x := input_x; y := input_y; w := input_w; h := input_h; sprite := input_sprite)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:434](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L434)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1a8016188a31f69b"></a>
## `olivec_sprite_copy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `sprite` | `Olivec_Canvas` | Parameter of the source C declaration. |

```c
static inline void olivec_sprite_copy ( Olivec_Canvas oc , int x , int y , int w , int h , Olivec_Canvas sprite )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\olive\olivec_sprite_copy(oc := input_oc; x := input_x; y := input_y; w := input_w; h := input_h; sprite := input_sprite)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:435](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L435)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d78e2fb7afe62b67"></a>
## `olivec_sprite_copy_bilinear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |
| `sprite` | `Olivec_Canvas` | Parameter of the source C declaration. |

```c
static inline void olivec_sprite_copy_bilinear ( Olivec_Canvas oc , int x , int y , int w , int h , Olivec_Canvas sprite )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\olive\olivec_sprite_copy_bilinear(oc := input_oc; x := input_x; y := input_y; w := input_w; h := input_h; sprite := input_sprite)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:436](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L436)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7b79d42358deb4c8"></a>
## `olivec_subcanvas`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `w` | `int` | Parameter of the source C declaration. |
| `h` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\olive\olivec_subcanvas(oc := input_oc; x := input_x; y := input_y; w := input_w; h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:416](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L416) · [vc.c:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/vc.c#L528)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_91dd8ebf683f2dd3"></a>
## `olivec_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Parameter of the source C declaration. |
| `text` | `const char *` | Parameter of the source C declaration. |
| `x` | `int` | Parameter of the source C declaration. |
| `y` | `int` | Parameter of the source C declaration. |
| `font` | `Olivec_Font` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `color` | `uint32_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\olive\olivec_text(oc := input_oc; text := input_text; x := input_x; y := input_y; font := input_font; size := input_size; color := input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:433](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L433) · [dots3d.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/dots3d.c#L65)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ef98a55772782ac9"></a>
## `olivec_triangle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Parameter of the source C declaration. |
| `x1` | `int` | Parameter of the source C declaration. |
| `y1` | `int` | Parameter of the source C declaration. |
| `x2` | `int` | Parameter of the source C declaration. |
| `y2` | `int` | Parameter of the source C declaration. |
| `x3` | `int` | Parameter of the source C declaration. |
| `y3` | `int` | Parameter of the source C declaration. |
| `color` | `uint32_t` | Parameter of the source C declaration. |

```c
static inline void olivec_triangle ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , uint32_t color )
```

TODO: AA for triangle

**Native result:** `void`.

**Call shape:**

```lm2
image\olive\olivec_triangle(oc := input_oc; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; x3 := input_x3; y3 := input_y3; color := input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:875](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L875) · [olive.c:428](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L428)


<a id="method-capi_67b1a70f34528390"></a>
## `olivec_triangle3c`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Parameter of the source C declaration. |
| `x1` | `int` | Parameter of the source C declaration. |
| `y1` | `int` | Parameter of the source C declaration. |
| `x2` | `int` | Parameter of the source C declaration. |
| `y2` | `int` | Parameter of the source C declaration. |
| `x3` | `int` | Parameter of the source C declaration. |
| `y3` | `int` | Parameter of the source C declaration. |
| `c1` | `uint32_t` | Parameter of the source C declaration. |
| `c2` | `uint32_t` | Parameter of the source C declaration. |
| `c3` | `uint32_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\olive\olivec_triangle3c(oc := input_oc; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; x3 := input_x3; y3 := input_y3; c1 := input_c1; c2 := input_c2; c3 := input_c3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:429](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L429) · [triangle.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/triangle.c#L49)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a3daab9f275e26b5"></a>
## `olivec_triangle3uv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Parameter of the source C declaration. |
| `x1` | `int` | Parameter of the source C declaration. |
| `y1` | `int` | Parameter of the source C declaration. |
| `x2` | `int` | Parameter of the source C declaration. |
| `y2` | `int` | Parameter of the source C declaration. |
| `x3` | `int` | Parameter of the source C declaration. |
| `y3` | `int` | Parameter of the source C declaration. |
| `tx1` | `float` | Parameter of the source C declaration. |
| `ty1` | `float` | Parameter of the source C declaration. |
| `tx2` | `float` | Parameter of the source C declaration. |
| `ty2` | `float` | Parameter of the source C declaration. |
| `tx3` | `float` | Parameter of the source C declaration. |
| `ty3` | `float` | Parameter of the source C declaration. |
| `z1` | `float` | Parameter of the source C declaration. |
| `z2` | `float` | Parameter of the source C declaration. |
| `z3` | `float` | Parameter of the source C declaration. |
| `texture` | `Olivec_Canvas` | Parameter of the source C declaration. |

```c
static inline void olivec_triangle3uv ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , float tx1 , float ty1 , float tx2 , float ty2 , float tx3 , float ty3 , float z1 , float z2 , float z3 , Olivec_Canvas texture )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\olive\olivec_triangle3uv(oc := input_oc; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; x3 := input_x3; y3 := input_y3; tx1 := input_tx1; ty1 := input_ty1; tx2 := input_tx2; ty2 := input_ty2; tx3 := input_tx3; ty3 := input_ty3; z1 := input_z1; z2 := input_z2; z3 := input_z3; texture := input_texture)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:431](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L431)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1cf1fd9093b0bd61"></a>
## `olivec_triangle3uv_bilinear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Parameter of the source C declaration. |
| `x1` | `int` | Parameter of the source C declaration. |
| `y1` | `int` | Parameter of the source C declaration. |
| `x2` | `int` | Parameter of the source C declaration. |
| `y2` | `int` | Parameter of the source C declaration. |
| `x3` | `int` | Parameter of the source C declaration. |
| `y3` | `int` | Parameter of the source C declaration. |
| `tx1` | `float` | Parameter of the source C declaration. |
| `ty1` | `float` | Parameter of the source C declaration. |
| `tx2` | `float` | Parameter of the source C declaration. |
| `ty2` | `float` | Parameter of the source C declaration. |
| `tx3` | `float` | Parameter of the source C declaration. |
| `ty3` | `float` | Parameter of the source C declaration. |
| `z1` | `float` | Parameter of the source C declaration. |
| `z2` | `float` | Parameter of the source C declaration. |
| `z3` | `float` | Parameter of the source C declaration. |
| `texture` | `Olivec_Canvas` | Parameter of the source C declaration. |

```c
static inline void olivec_triangle3uv_bilinear ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , float tx1 , float ty1 , float tx2 , float ty2 , float tx3 , float ty3 , float z1 , float z2 , float z3 , Olivec_Canvas texture )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\olive\olivec_triangle3uv_bilinear(oc := input_oc; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; x3 := input_x3; y3 := input_y3; tx1 := input_tx1; ty1 := input_ty1; tx2 := input_tx2; ty2 := input_ty2; tx3 := input_tx3; ty3 := input_ty3; z1 := input_z1; z2 := input_z2; z3 := input_z3; texture := input_texture)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:432](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L432)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e6b34a0c406fae41"></a>
## `olivec_triangle3z`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `oc` | `Olivec_Canvas` | Parameter of the source C declaration. |
| `x1` | `int` | Parameter of the source C declaration. |
| `y1` | `int` | Parameter of the source C declaration. |
| `x2` | `int` | Parameter of the source C declaration. |
| `y2` | `int` | Parameter of the source C declaration. |
| `x3` | `int` | Parameter of the source C declaration. |
| `y3` | `int` | Parameter of the source C declaration. |
| `z1` | `float` | Parameter of the source C declaration. |
| `z2` | `float` | Parameter of the source C declaration. |
| `z3` | `float` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\olive\olivec_triangle3z(oc := input_oc; x1 := input_x1; y1 := input_y1; x2 := input_x2; y2 := input_y2; x3 := input_x3; y3 := input_y3; z1 := input_z1; z2 := input_z2; z3 := input_z3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [olive.c:430](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L430) · [triangle3d.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/olive/demos/triangle3d.c#L73)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
