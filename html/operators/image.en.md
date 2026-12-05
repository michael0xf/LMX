# Images

Images — the cute_png, gifdec, jo_gif, LibNSBMP, LibNSGIF, libspng, libwebp, LodePNG, msf_gif, NanoJPEG, Olive.c, QOI, SDL 3, stb, TJpgDec and tPNG libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L83596) | Image loading and processing, fonts, geometry and utility containers. |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2430) | PNG processing and DEFLATE decompression. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L78414) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| NanoJPEG | [Help](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L79912) | Decode baseline JPEG images into library-owned buffers; the retained decoder keeps one global image state. |
| Olive.c | [Help](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L80035) | Draw into caller-owned pixel canvases with explicit width, height and row stride. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L81482) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

## Related groups

- [Barcodes](image-barcode.en.md) — `image\barcode`.
- [Image capture](image-capture.en.md) — `image\capture`.
- [QR codes](image-code.en.md) — `image\code`.
- [Graphics and GPU](image-gpu.en.md) — `image\gpu`.
- [Images in HDF5](image-hdf5.en.md) — `image\hdf5`.
- [Graphics scenes](image-scene.en.md) — `image\scene`.
- [Sprites](image-sprite.en.md) — `image\sprite`.
- [SVG vector images](image-svg.en.md) — `image\svg`.
- [TIFF images](image-tiff.en.md) — `image\tiff`.

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Decoding and reading](image--decoding.en.md) | 112 |
| [Colors, palettes and pixel formats](image--colors.en.md) | 66 |
| [Tiles, voxels and connectivity](image--tiles.en.md) | 54 |
| [Frames and animation](image--animation.en.md) | 66 |
| [Metadata and file chunks](image--metadata.en.md) | 59 |
| [Encoding and writing](image--encoding.en.md) | 107 |
| [Contexts, memory and diagnostics](image--utilities.en.md) | 85 |

## Contents

- [Surfaces and pixel buffers](#purpose-surfaces)
- [Rectangles, regions and primitives](#purpose-geometry)
- [Sizing, scaling and filtering](#purpose-resize)

<a id="purpose-surfaces"></a>
## Surfaces and pixel buffers

A surface combines dimensions, a pixel format and access to pixel memory. Create or load it, perform the required transformations, then release it; copying a region also requires its format and row stride.

Two opaque pixels in packed RGBA8: red and green. This row occupies eight bytes.

```lmx
Pixels:
    size_t: width 2
    size_t: height 1
    [8]u8: rgba [255 0 0 255 0 255 0 255]
```

<a id="family-surfaces-create"></a>
### Creating and releasing surfaces

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `surface` | Surface or canvas. Copy operations read `src`/`source` and modify `dst`/`dest`. |
| `width`, `height` | Width and height in pixels. A conversion specifies its input and output dimensions separately. |
| `pitch` | Byte distance between successive row starts, including both pixel data and row padding. |
| `format` | Pixel representation: channel order, component type and bit depth. Match it to the supplied data. |
| `pixels` | Pixel storage for a surface backed by an existing buffer; keep it alive while the surface uses it. |

- [`image\CreateSurface`](../../docs/core_catalog/bindings/image.lm2#L81501) — Allocate a new surface with a specific pixel format.
- [`image\CreateSurfaceFrom`](../../docs/core_catalog/bindings/image.lm2#L81575) — Allocate a new surface with a specific pixel format and existing pixel data.
- [`image\DestroySurface`](../../docs/core_catalog/bindings/image.lm2#L82285)
- [`image\DuplicateSurface`](../../docs/core_catalog/bindings/image.lm2#L82290) — Creates a new surface identical to the existing surface.

<a id="family-surfaces-copy"></a>
### Copying and filling pixels

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `surface`, `src`, `dst`, `source`, `dest`, `img`, `oc` | Surface or canvas. Copy operations read `src`/`source` and modify `dst`/`dest`. |
| `srcrect`, `dstrect`, `x`, `y`, `w`, `h` | Coordinates and rectangles for the affected region. Source and destination regions use their respective image coordinates. |
| `color`, `r`, `g`, `b`, `a` | A color or its components. Separate channels and packed colors use the representation specified by the method signature. |
| `sprite` | Sprite whose pixels are copied to the canvas. |
| `angle`, `flip`, `scale`, `scaleMode` | Rotation, flipping, scale and the filtering mode used for resizing. |
| `top_height`, `bottom_height`, `left_width`, `right_width` | Border sizes for nine-slice scaling; the central region scales separately. |

- [`image\BlitSurface`](../../docs/core_catalog/bindings/image.lm2#L82260) — Performs a fast blit from the source surface to the destination surface with clipping.
- [`image\BlitSurface9Grid`](../../docs/core_catalog/bindings/image.lm2#L81997) — Perform a scaled blit using the 9-grid algorithm to a destination surface, which may be of a different format.
- [`image\BlitSurfaceTiled`](../../docs/core_catalog/bindings/image.lm2#L82265) — Perform a tiled blit to a destination surface, which may be of a different format.
- [`image\BlitSurfaceUnchecked`](../../docs/core_catalog/bindings/image.lm2#L82270)
- [`image\ClearSurface`](../../docs/core_catalog/bindings/image.lm2#L81722) — Clear a surface with a specific color, with floating point precision.
- [`image\FlipSurface`](../../docs/core_catalog/bindings/image.lm2#L81856) — Flip a surface vertically or horizontally.
- [`image\RotateSurface`](../../docs/core_catalog/bindings/image.lm2#L81707)
- [`image\cp_flip_image_horizontal`](../../docs/core_catalog/bindings/image.lm2#L2555)
- [`image\lodepng_info_copy`](../../docs/core_catalog/bindings/image.lm2#L78895)
- [`image\lodepng_state_copy`](../../docs/core_catalog/bindings/image.lm2#L78900)
- [`image\olivec_fill`](../../docs/core_catalog/bindings/image.lm2#L80333)
- [`image\olivec_sprite_copy`](../../docs/core_catalog/bindings/image.lm2#L80221)

<a id="family-surfaces-access"></a>
### Surface memory access

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `surface` | Surface locked for direct pixel access. Pass the same surface to UnlockSurface when pixel access is complete. |

- [`image\LockSurface`](../../docs/core_catalog/bindings/image.lm2#L82310) — Set up a surface for directly accessing the pixels.
- [`image\UnlockSurface`](../../docs/core_catalog/bindings/image.lm2#L82335) — Release a surface after directly accessing the pixels.

<a id="family-surfaces-settings"></a>
### Surface settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `surface`, `image` | Surface or canvas. Copy operations read `src`/`source` and modify `dst`/`dest`. |
| `blendMode`, `enabled` | Blending mode and whether the selected surface property is enabled. |
| `count` | Storage for the number of returned alternative images. |

- [`image\AddSurfaceAlternateImage`](../../docs/core_catalog/bindings/image.lm2#L82395) — Add an alternate version of a surface.
- [`image\GetSurfaceBlendMode`](../../docs/core_catalog/bindings/image.lm2#L82357) — Get the blend mode used for blit operations.
- [`image\GetSurfaceImages`](../../docs/core_catalog/bindings/image.lm2#L82368) — Get an array including all versions of a surface.
- [`image\GetSurfaceProperties`](../../docs/core_catalog/bindings/image.lm2#L82305) — Get the properties associated with a surface.
- [`image\RemoveSurfaceAlternateImages`](../../docs/core_catalog/bindings/image.lm2#L82315) — Remove all alternate versions of a surface.
- [`image\SetSurfaceBlendMode`](../../docs/core_catalog/bindings/image.lm2#L81834) — Set the blend mode used for blit operations.
- [`image\SetSurfaceRLE`](../../docs/core_catalog/bindings/image.lm2#L81671) — Set the RLE acceleration hint for a surface.
- [`image\SurfaceHasAlternateImages`](../../docs/core_catalog/bindings/image.lm2#L82320)
- [`image\SurfaceHasRLE`](../../docs/core_catalog/bindings/image.lm2#L82330)
- [`image\njGetImageSize`](../../docs/core_catalog/bindings/image.lm2#L79944)

<a id="family-surfaces-canvas"></a>
### Canvas regions and sprites

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `oc` | Surface or canvas. Copy operations read `src`/`source` and modify `dst`/`dest`. |
| `width`, `height`, `w`, `h` | Width and height in pixels. A conversion specifies its input and output dimensions separately. |
| `x`, `y` | Coordinates and rectangles for the affected region. Source and destination regions use their respective image coordinates. |
| `pixels` | Start of the canvas pixel array. |
| `stride` | Olivec row stride measured in pixels. |
| `sprite` | Source sprite canvas for blending. |

- [`image\olivec_canvas`](../../docs/core_catalog/bindings/image.lm2#L80347)
- [`image\olivec_sprite_blend`](../../docs/core_catalog/bindings/image.lm2#L80216)
- [`image\olivec_subcanvas`](../../docs/core_catalog/bindings/image.lm2#L80096)

<a id="family-surfaces-stretch"></a>
### Stretching a surface

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `src`, `dst` | Surface or canvas. Copy operations read `src`/`source` and modify `dst`/`dest`. |
| `srcrect`, `dstrect` | Coordinates and rectangles for the affected region. Source and destination regions use their respective image coordinates. |
| `scaleMode` | Resize filter used when mapping the source rectangle to the destination. |

- [`image\StretchSurface`](../../docs/core_catalog/bindings/image.lm2#L82049) — Perform a stretched pixel copy from one surface to another.

<a id="purpose-geometry"></a>
## Rectangles, regions and primitives

Rectangles describe image regions; drawing operations change canvas pixels. A W-by-H canvas has coordinates from 0 to W − 1 and from 0 to H − 1.

<a id="family-geometry-regions"></a>
### Rectangles and intersections

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `A`, `B`, `a`, `b` | Two rectangles to compare, intersect or unite. |
| `r`, `p`, `frect` | Test rectangle and point; frect receives a rectangle with float coordinates. |
| `rect`, `rects`, `clip`, `result` | Rectangle/region array, clipping region and result rectangle. GetSurfaceClipRect writes rect; SetSurfaceClipRect reads it. |
| `count`, `num_rects`, `points` | Rectangle or point count in the respective array; points supplies points to enclose. |
| `context`, `canvas_width`, `canvas_height`, `nr`, `epsilon` | Packing context, canvas dimensions, output normalized rectangle and coordinate-comparison tolerance. |
| `surface`, `dst`, `oc` | Surface or canvas. Copy operations read `src`/`source` and modify `dst`/`dest`. |
| `x`, `y`, `w`, `h` | Coordinates and rectangles for the affected region. Source and destination regions use their respective image coordinates. |
| `color` | A color or its components. Separate channels and packed colors use the representation specified by the method signature. |
| `X1`, `Y1`, `X2`, `Y2` | Line endpoints; rectangle clipping updates these coordinates. |

- [`image\FillSurfaceRect`](../../docs/core_catalog/bindings/image.lm2#L82024) — Perform a fast fill of a rectangle with a specific color.
- [`image\FillSurfaceRects`](../../docs/core_catalog/bindings/image.lm2#L82011) — Perform a fast fill of a set of rectangles with a specific color.
- [`image\GetRectAndLineIntersection`](../../docs/core_catalog/bindings/image.lm2#L82231) — Calculate the intersection of a rectangle and line segment.
- [`image\GetRectAndLineIntersectionFloat`](../../docs/core_catalog/bindings/image.lm2#L82236) — Calculate the intersection of a rectangle and line segment with float precision.
- [`image\GetRectEnclosingPoints`](../../docs/core_catalog/bindings/image.lm2#L81806) — Calculate a minimal rectangle enclosing a set of points.
- [`image\GetRectEnclosingPointsFloat`](../../docs/core_catalog/bindings/image.lm2#L81811) — Calculate a minimal rectangle enclosing a set of points with float precision.
- [`image\GetRectIntersection`](../../docs/core_catalog/bindings/image.lm2#L82125) — Calculate the intersection of two rectangles.
- [`image\GetRectIntersectionFloat`](../../docs/core_catalog/bindings/image.lm2#L82130) — Calculate the intersection of two rectangles with float precision.
- [`image\GetRectUnion`](../../docs/core_catalog/bindings/image.lm2#L82135) — Calculate the union of two rectangles.
- [`image\GetRectUnionFloat`](../../docs/core_catalog/bindings/image.lm2#L82140) — Calculate the union of two rectangles with float precision.
- [`image\GetSurfaceClipRect`](../../docs/core_catalog/bindings/image.lm2#L82441) — Get the clipping rectangle for a surface.
- [`image\HasRectIntersection`](../../docs/core_catalog/bindings/image.lm2#L82108) — Determine whether two rectangles intersect.
- [`image\HasRectIntersectionFloat`](../../docs/core_catalog/bindings/image.lm2#L82113) — Determine whether two rectangles intersect with float precision.
- [`image\PointInRect`](../../docs/core_catalog/bindings/image.lm2#L82187) — Determine whether a point resides inside a rectangle.
- [`image\PointInRectFloat`](../../docs/core_catalog/bindings/image.lm2#L82192) — Determine whether a point resides inside a floating point rectangle.
- [`image\RectEmpty`](../../docs/core_catalog/bindings/image.lm2#L82212) — Determine whether a rectangle has no area.
- [`image\RectEmptyFloat`](../../docs/core_catalog/bindings/image.lm2#L82217) — Determine whether a floating point rectangle takes no space.
- [`image\RectToFRect`](../../docs/core_catalog/bindings/image.lm2#L82247) — Convert an SDL_Rect to SDL_FRect
- [`image\RectsEqual`](../../docs/core_catalog/bindings/image.lm2#L82151) — Determine whether two rectangles are equal.
- [`image\RectsEqualEpsilon`](../../docs/core_catalog/bindings/image.lm2#L81947) — Determine whether two floating point rectangles are equal, within some given epsilon.
- [`image\RectsEqualFloat`](../../docs/core_catalog/bindings/image.lm2#L82156) — Determine whether two floating point rectangles are equal, within a default epsilon.
- [`image\SetSurfaceClipRect`](../../docs/core_catalog/bindings/image.lm2#L82446) — Set the clipping rectangle for a surface.
- [`image\olivec_normalize_rect`](../../docs/core_catalog/bindings/image.lm2#L80068)
- [`image\olivec_rect`](../../docs/core_catalog/bindings/image.lm2#L80289)
- [`image\stbrp_pack_rects`](../../docs/core_catalog/bindings/image.lm2#L84779)

<a id="family-geometry-drawing"></a>
### Drawing shapes

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `r`, `rx`, `ry` | Circle radius or per-axis ellipse radii. |
| `width`, `height` | Canvas dimensions bounding the triangle’s enclosing region. |
| `oc` | Destination canvas. |
| `x`, `y`, `x1`, `y1`, `x2`, `y2`, `x3`, `y3`, `w`, `h` | Coordinates and rectangles for the affected region. Source and destination regions use their respective image coordinates. |
| `color`, `c1`, `c2`, `c3` | A color or its components. Separate channels and packed colors use the representation specified by the method signature. |
| `cx`, `cy`, `lx`, `ly`, `hx`, `hy`, `nx`, `ny` | Shape center, radii and bounds in canvas coordinates. |
| `sprite`, `texture` | Source sprite or texture pixels. |
| `tx1`, `ty1`, `tx2`, `ty2`, `tx3`, `ty3`, `z1`, `z2`, `z3` | Texture coordinates and vertex depths for a textured triangle. |

- [`image\olivec_circle`](../../docs/core_catalog/bindings/image.lm2#L80304)
- [`image\olivec_ellipse`](../../docs/core_catalog/bindings/image.lm2#L80259)
- [`image\olivec_line`](../../docs/core_catalog/bindings/image.lm2#L80274)
- [`image\olivec_normalize_triangle`](../../docs/core_catalog/bindings/image.lm2#L80381)
- [`image\olivec_pixel_bilinear`](../../docs/core_catalog/bindings/image.lm2#L80110)
- [`image\olivec_sprite_copy_bilinear`](../../docs/core_catalog/bindings/image.lm2#L80226)
- [`image\olivec_triangle`](../../docs/core_catalog/bindings/image.lm2#L80180)
- [`image\olivec_triangle3c`](../../docs/core_catalog/bindings/image.lm2#L80200)
- [`image\olivec_triangle3uv`](../../docs/core_catalog/bindings/image.lm2#L80137)
- [`image\olivec_triangle3uv_bilinear`](../../docs/core_catalog/bindings/image.lm2#L80142)
- [`image\olivec_triangle3z`](../../docs/core_catalog/bindings/image.lm2#L80162)

<a id="family-geometry-points"></a>
### Coordinate checks

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `oc`, `x`, `y` | Canvas and tested point for olivec_in_bounds. |
| `mm`, `bounds` | Voxel mesh builder and the output `bounds[2][3]` bounds array. |

- [`image\olivec_in_bounds`](../../docs/core_catalog/bindings/image.lm2#L80081)
- [`image\stbvox_get_bounds`](../../docs/core_catalog/bindings/image.lm2#L84675)

<a id="example-capi_72a92ba9e6bc5650"></a>
#### Example: `image\olivec_in_bounds`

The last valid coordinate (1,2) is inside a 2 by 3 canvas.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\olive\prepared\olivec_in_bounds(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `oc` | By-value Olivec_Canvas for a live 2x3 pixel buffer with a valid stride; admit its native struct layout. |
| `x` | `1` — Horizontal pixel coordinate. |
| `y` | `2` — Vertical pixel coordinate. |

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/graphics_olive.help.lmx#L53) · [LMX test](../../docs/core_catalog/bindings/graphics_olive.help.lmx#L69)

<a id="family-geometry-packing"></a>
### Rectangle-packing setup

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `context`, `nodes`, `num_nodes` | Packing context, working node array and available node count. Keep the array alive during packing. |
| `width`, `height` | Width and height in pixels. A conversion specifies its input and output dimensions separately. |
| `allow_out_of_mem`, `heuristic` | Whether node exhaustion is allowed and which placement heuristic to use. |

- [`image\stbrp_init_target`](../../docs/core_catalog/bindings/image.lm2#L84438)
- [`image\stbrp_setup_allow_out_of_mem`](../../docs/core_catalog/bindings/image.lm2#L83914)
- [`image\stbrp_setup_heuristic`](../../docs/core_catalog/bindings/image.lm2#L83925)

<a id="family-geometry-barycentric"></a>
### Barycentric coordinates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `x1`, `y1`, `x2`, `y2`, `x3`, `y3`, `xp`, `yp` | Triangle vertices and the tested point. |
| `u1`, `u2`, `det` | Output barycentric numerators and determinant. Divide by det to obtain normalized coordinates. |

- [`image\olivec_barycentric`](../../docs/core_catalog/bindings/image.lm2#L80051)

<a id="purpose-resize"></a>
## Sizing, scaling and filtering

Resizing produces an image with different dimensions. The filter determines how neighboring samples contribute to each output pixel; format, channel count and row stride are separate inputs.

<a id="family-resize-config"></a>
### Resize filters and settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `resize` | Resize context holding the selected settings and working data. |
| `input_w`, `input_h`, `output_w`, `output_h` | Width and height in pixels. A conversion specifies its input and output dimensions separately. |
| `input_pixels`, `output_pixels` | Image or stream storage. The operation reads its input and writes its output using the specified pixel layout. |
| `input_stride_in_bytes`, `output_stride_in_bytes` | Byte distance between successive row starts, including both pixel data and row padding. |
| `pixel_layout`, `input_pixel_layout`, `output_pixel_layout`, `data_type`, `input_type`, `output_type` | Pixel representation: channel order, component type and bit depth. Match it to the supplied data. |
| `horizontal_edge`, `vertical_edge`, `horizontal_filter`, `vertical_filter`, `horizontal_radius`, `vertical_radius`, `horizontal_support`, `vertical_support` | Boundary handling and per-axis filters; radius and support specify a custom filter’s footprint. |
| `subx`, `suby`, `subw`, `subh`, `s0`, `t0`, `s1`, `t1` | Input subregion, destination region or transformation scale. |
| `input_cb`, `output_cb`, `user_data`, `try_splits`, `non_pma_alpha_speed_over_quality` | I/O callbacks and user data, work partitioning and alpha-processing options. A split index refers to the prepared partition. |

- [`image\stbir_build_samplers`](../../docs/core_catalog/bindings/image.lm2#L85392)
- [`image\stbir_build_samplers_with_splits`](../../docs/core_catalog/bindings/image.lm2#L83985)
- [`image\stbir_free_samplers`](../../docs/core_catalog/bindings/image.lm2#L85397)
- [`image\stbir_resize_init`](../../docs/core_catalog/bindings/image.lm2#L84869)
- [`image\stbir_set_buffer_ptrs`](../../docs/core_catalog/bindings/image.lm2#L84900)
- [`image\stbir_set_datatypes`](../../docs/core_catalog/bindings/image.lm2#L84750)
- [`image\stbir_set_edgemodes`](../../docs/core_catalog/bindings/image.lm2#L84714)
- [`image\stbir_set_filter_callbacks`](../../docs/core_catalog/bindings/image.lm2#L84621)
- [`image\stbir_set_filter_callbacks_new`](../../docs/core_catalog/bindings/image.lm2#L84638)
- [`image\stbir_set_filters`](../../docs/core_catalog/bindings/image.lm2#L84726)
- [`image\stbir_set_input_subrect`](../../docs/core_catalog/bindings/image.lm2#L84701)
- [`image\stbir_set_non_pm_alpha_speed_over_quality`](../../docs/core_catalog/bindings/image.lm2#L83974)
- [`image\stbir_set_output_pixel_subrect`](../../docs/core_catalog/bindings/image.lm2#L84160)
- [`image\stbir_set_pixel_callbacks`](../../docs/core_catalog/bindings/image.lm2#L84651)
- [`image\stbir_set_pixel_layouts`](../../docs/core_catalog/bindings/image.lm2#L84738)
- [`image\stbir_set_pixel_subrect`](../../docs/core_catalog/bindings/image.lm2#L84165)
- [`image\stbir_set_user_data`](../../docs/core_catalog/bindings/image.lm2#L85413)

<a id="family-resize-resize"></a>
### Performing a resize

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `resize` | Resize context holding the selected settings and working data. |
| `width`, `height`, `input_w`, `input_h`, `output_w`, `output_h` | Width and height in pixels. A conversion specifies its input and output dimensions separately. |
| `input_pixels`, `output_pixels` | Image or stream storage. The operation reads its input and writes its output using the specified pixel layout. |
| `input_stride_in_bytes`, `output_stride_in_bytes` | Byte distance between successive row starts, including both pixel data and row padding. |
| `pixel_layout`, `data_type`, `pixel_type` | Pixel representation: channel order, component type and bit depth. Match it to the supplied data. |
| `edge`, `filter`, `scaleMode` | Boundary handling and per-axis filters; radius and support specify a custom filter’s footprint. |
| `src`, `srcrect`, `dst`, `dstrect`, `surface`, `scale` | Input subregion, destination region or transformation scale. |
| `split_count`, `split_num`, `split_start`, `out_info` | I/O callbacks and user data, work partitioning and alpha-processing options. A split index refers to the prepared partition. |

- [`image\BlitSurfaceScaled`](../../docs/core_catalog/bindings/image.lm2#L82039) — Perform a scaled blit to a destination surface, which may be of a different format.
- [`image\BlitSurfaceTiledWithScale`](../../docs/core_catalog/bindings/image.lm2#L81963) — Perform a scaled and tiled blit to a destination surface, which may be of a different format.
- [`image\BlitSurfaceUncheckedScaled`](../../docs/core_catalog/bindings/image.lm2#L82044)
- [`image\ScaleSurface`](../../docs/core_catalog/bindings/image.lm2#L81770) — Creates a new surface identical to the existing surface, scaled to the desired size.
- [`image\stbi_hdr_to_ldr_scale`](../../docs/core_catalog/bindings/image.lm2#L83617)
- [`image\stbi_ldr_to_hdr_scale`](../../docs/core_catalog/bindings/image.lm2#L83622)
- [`image\stbir_resize`](../../docs/core_catalog/bindings/image.lm2#L84395)
- [`image\stbir_resize_build_profile_info`](../../docs/core_catalog/bindings/image.lm2#L85357)
- [`image\stbir_resize_extended`](../../docs/core_catalog/bindings/image.lm2#L85402)
- [`image\stbir_resize_extended_profile_info`](../../docs/core_catalog/bindings/image.lm2#L85362)
- [`image\stbir_resize_extended_split`](../../docs/core_catalog/bindings/image.lm2#L84047)
- [`image\stbir_resize_float_linear`](../../docs/core_catalog/bindings/image.lm2#L84363)
- [`image\stbir_resize_split_profile_info`](../../docs/core_catalog/bindings/image.lm2#L84819)
- [`image\stbir_resize_uint8_linear`](../../docs/core_catalog/bindings/image.lm2#L84368)
- [`image\stbir_resize_uint8_srgb`](../../docs/core_catalog/bindings/image.lm2#L84373)

[All operator groups](../operators.en.md)
