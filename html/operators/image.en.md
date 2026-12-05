# Images

Images — the cute_png, gifdec, jo_gif, LibNSBMP, LibNSGIF, libspng, libwebp, LodePNG, msf_gif, NanoJPEG, Olive.c, QOI, SDL 3, stb, TJpgDec and tPNG libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_stb.lm3) | Image loading and processing, fonts, geometry and utility containers. |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) | PNG processing and DEFLATE decompression. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_lodepng.lm3) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| NanoJPEG | [Help](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3) | Decode baseline JPEG images into library-owned buffers; the retained decoder keeps one global image state. |
| Olive.c | [Help](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_olive.lm3) | Draw into caller-owned pixel canvases with explicit width, height and row stride. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\SDL_CreateSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44929) — Allocate a new surface with a specific pixel format.
- [`image\SDL_CreateSurfaceFrom`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44943) — Allocate a new surface with a specific pixel format and existing pixel data.
- [`image\SDL_DestroySurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45403)
- [`image\SDL_DuplicateSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45618) — Creates a new surface identical to the existing surface.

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

- [`image\SDL_BlitSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43908) — Performs a fast blit from the source surface to the destination surface with clipping.
- [`image\SDL_BlitSurface9Grid`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43923) — Perform a scaled blit using the 9-grid algorithm to a destination surface, which may be of a different format.
- [`image\SDL_BlitSurfaceTiled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43960) — Perform a tiled blit to a destination surface, which may be of a different format.
- [`image\SDL_BlitSurfaceUnchecked`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43992)
- [`image\SDL_ClearSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44146) — Clear a surface with a specific color, with floating point precision.
- [`image\SDL_FlipSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45865) — Flip a surface vertically or horizontally.
- [`image\SDL_RotateSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53661)
- [`image\cp_flip_image_horizontal`](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3#L182)
- [`image\lodepng_info_copy`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1494)
- [`image\lodepng_state_copy`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1683)
- [`image\olivec_fill`](../../docs/core_catalog/bindings/graphics_olive.lm3#L299)
- [`image\olivec_sprite_copy`](../../docs/core_catalog/bindings/graphics_olive.lm3#L452)

<a id="family-surfaces-access"></a>
### Surface memory access

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `surface` | Surface locked for direct pixel access. Pass the same surface to UnlockSurface when pixel access is complete. |

- [`image\SDL_LockSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51703) — Set up a surface for directly accessing the pixels.
- [`image\SDL_UnlockSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56480) — Release a surface after directly accessing the pixels.

<a id="family-surfaces-settings"></a>
### Surface settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `surface`, `image` | Surface or canvas. Copy operations read `src`/`source` and modify `dst`/`dest`. |
| `blendMode`, `enabled` | Blending mode and whether the selected surface property is enabled. |
| `count` | Storage for the number of returned alternative images. |

- [`image\SDL_AddSurfaceAlternateImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43478) — Add an alternate version of a surface.
- [`image\SDL_GetSurfaceBlendMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49878) — Get the blend mode used for blit operations.
- [`image\SDL_GetSurfaceImages`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49944) — Get an array including all versions of a surface.
- [`image\SDL_GetSurfaceProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49969) — Get the properties associated with a surface.
- [`image\SDL_RemoveSurfaceAlternateImages`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53126) — Remove all alternate versions of a surface.
- [`image\SDL_SetSurfaceBlendMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55097) — Set the blend mode used for blit operations.
- [`image\SDL_SetSurfaceRLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55178) — Set the RLE acceleration hint for a surface.
- [`image\SDL_SurfaceHasAlternateImages`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56161)
- [`image\SDL_SurfaceHasRLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56185)
- [`image\njGetImageSize`](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3#L127)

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

- [`image\olivec_canvas`](../../docs/core_catalog/bindings/graphics_olive.lm3#L251)
- [`image\olivec_sprite_blend`](../../docs/core_catalog/bindings/graphics_olive.lm3#L435)
- [`image\olivec_subcanvas`](../../docs/core_catalog/bindings/graphics_olive.lm3#L486)

<a id="family-surfaces-stretch"></a>
### Stretching a surface

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `src`, `dst` | Surface or canvas. Copy operations read `src`/`source` and modify `dst`/`dest`. |
| `srcrect`, `dstrect` | Coordinates and rectangles for the affected region. Source and destination regions use their respective image coordinates. |
| `scaleMode` | Resize filter used when mapping the source rectangle to the destination. |

- [`image\SDL_StretchSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56109) — Perform a stretched pixel copy from one surface to another.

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

- [`image\SDL_FillSurfaceRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45810) — Perform a fast fill of a rectangle with a specific color.
- [`image\SDL_FillSurfaceRects`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45824) — Perform a fast fill of a set of rectangles with a specific color.
- [`image\SDL_GetRectAndLineIntersection`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49175) — Calculate the intersection of a rectangle and line segment.
- [`image\SDL_GetRectAndLineIntersectionFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49191) — Calculate the intersection of a rectangle and line segment with float precision.
- [`image\SDL_GetRectEnclosingPoints`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49207) — Calculate a minimal rectangle enclosing a set of points.
- [`image\SDL_GetRectEnclosingPointsFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49222) — Calculate a minimal rectangle enclosing a set of points with float precision.
- [`image\SDL_GetRectIntersection`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49237) — Calculate the intersection of two rectangles.
- [`image\SDL_GetRectIntersectionFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49251) — Calculate the intersection of two rectangles with float precision.
- [`image\SDL_GetRectUnion`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49265) — Calculate the union of two rectangles.
- [`image\SDL_GetRectUnionFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49279) — Calculate the union of two rectangles with float precision.
- [`image\SDL_GetSurfaceClipRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49891) — Get the clipping rectangle for a surface.
- [`image\SDL_HasRectIntersection`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51040) — Determine whether two rectangles intersect.
- [`image\SDL_HasRectIntersectionFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51053) — Determine whether two rectangles intersect with float precision.
- [`image\SDL_PointInRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52317) — Determine whether a point resides inside a rectangle.
- [`image\SDL_PointInRectFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52330) — Determine whether a point resides inside a floating point rectangle.
- [`image\SDL_RectEmpty`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52830) — Determine whether a rectangle has no area.
- [`image\SDL_RectEmptyFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52842) — Determine whether a floating point rectangle takes no space.
- [`image\SDL_RectToFRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52854) — Convert an SDL_Rect to SDL_FRect
- [`image\SDL_RectsEqual`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52867) — Determine whether two rectangles are equal.
- [`image\SDL_RectsEqualEpsilon`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52880) — Determine whether two floating point rectangles are equal, within some given epsilon.
- [`image\SDL_RectsEqualFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52894) — Determine whether two floating point rectangles are equal, within a default epsilon.
- [`image\SDL_SetSurfaceClipRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55110) — Set the clipping rectangle for a surface.
- [`image\olivec_normalize_rect`](../../docs/core_catalog/bindings/graphics_olive.lm3#L361)
- [`image\olivec_rect`](../../docs/core_catalog/bindings/graphics_olive.lm3#L418)
- [`image\stbrp_pack_rects`](../../docs/core_catalog/bindings/base_stb.lm3#L4801)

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

- [`image\olivec_circle`](../../docs/core_catalog/bindings/graphics_olive.lm3#L266)
- [`image\olivec_ellipse`](../../docs/core_catalog/bindings/graphics_olive.lm3#L282)
- [`image\olivec_line`](../../docs/core_catalog/bindings/graphics_olive.lm3#L344)
- [`image\olivec_normalize_triangle`](../../docs/core_catalog/bindings/graphics_olive.lm3#L379)
- [`image\olivec_pixel_bilinear`](../../docs/core_catalog/bindings/graphics_olive.lm3#L402)
- [`image\olivec_sprite_copy_bilinear`](../../docs/core_catalog/bindings/graphics_olive.lm3#L469)
- [`image\olivec_triangle`](../../docs/core_catalog/bindings/graphics_olive.lm3#L520)
- [`image\olivec_triangle3c`](../../docs/core_catalog/bindings/graphics_olive.lm3#L539)
- [`image\olivec_triangle3uv`](../../docs/core_catalog/bindings/graphics_olive.lm3#L560)
- [`image\olivec_triangle3uv_bilinear`](../../docs/core_catalog/bindings/graphics_olive.lm3#L588)
- [`image\olivec_triangle3z`](../../docs/core_catalog/bindings/graphics_olive.lm3#L616)

<a id="family-geometry-points"></a>
### Coordinate checks

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `oc`, `x`, `y` | Canvas and tested point for olivec_in_bounds. |
| `mm`, `bounds` | Voxel mesh builder and the output `bounds[2][3]` bounds array. |

- [`image\olivec_in_bounds`](../../docs/core_catalog/bindings/graphics_olive.lm3#L330)
- [`image\stbvox_get_bounds`](../../docs/core_catalog/bindings/base_stb.lm3#L6301)

<a id="example-capi_72a92ba9e6bc5650"></a>
#### Example: `image\olivec_in_bounds`

The last valid coordinate (1,2) is inside a 2 by 3 canvas.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_olive\capi_72a92ba9e6bc5650(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `oc` | By-value Olivec_Canvas for a live 2x3 pixel buffer with a valid stride; admit its native struct layout. |
| `x` | `1` — Horizontal pixel coordinate. |
| `y` | `2` — Vertical pixel coordinate. |

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/graphics_olive.help.lmx#L51) · [LMX test](../../docs/core_catalog/bindings/graphics_olive.help.lmx#L68)

<a id="family-geometry-packing"></a>
### Rectangle-packing setup

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `context`, `nodes`, `num_nodes` | Packing context, working node array and available node count. Keep the array alive during packing. |
| `width`, `height` | Width and height in pixels. A conversion specifies its input and output dimensions separately. |
| `allow_out_of_mem`, `heuristic` | Whether node exhaustion is allowed and which placement heuristic to use. |

- [`image\stbrp_init_target`](../../docs/core_catalog/bindings/base_stb.lm3#L4785)
- [`image\stbrp_setup_allow_out_of_mem`](../../docs/core_catalog/bindings/base_stb.lm3#L4815)
- [`image\stbrp_setup_heuristic`](../../docs/core_catalog/bindings/base_stb.lm3#L4828)

<a id="family-geometry-barycentric"></a>
### Barycentric coordinates

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `x1`, `y1`, `x2`, `y2`, `x3`, `y3`, `xp`, `yp` | Triangle vertices and the tested point. |
| `u1`, `u2`, `det` | Output barycentric numerators and determinant. Divide by det to obtain normalized coordinates. |

- [`image\olivec_barycentric`](../../docs/core_catalog/bindings/graphics_olive.lm3#L216)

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

- [`image\stbir_build_samplers`](../../docs/core_catalog/bindings/base_stb.lm3#L4368)
- [`image\stbir_build_samplers_with_splits`](../../docs/core_catalog/bindings/base_stb.lm3#L4380)
- [`image\stbir_free_samplers`](../../docs/core_catalog/bindings/base_stb.lm3#L4393)
- [`image\stbir_resize_init`](../../docs/core_catalog/bindings/base_stb.lm3#L4500)
- [`image\stbir_set_buffer_ptrs`](../../docs/core_catalog/bindings/base_stb.lm3#L4577)
- [`image\stbir_set_datatypes`](../../docs/core_catalog/bindings/base_stb.lm3#L4593)
- [`image\stbir_set_edgemodes`](../../docs/core_catalog/bindings/base_stb.lm3#L4607)
- [`image\stbir_set_filter_callbacks`](../../docs/core_catalog/bindings/base_stb.lm3#L4621)
- [`image\stbir_set_filter_callbacks_new`](../../docs/core_catalog/bindings/base_stb.lm3#L4637)
- [`image\stbir_set_filters`](../../docs/core_catalog/bindings/base_stb.lm3#L4655)
- [`image\stbir_set_input_subrect`](../../docs/core_catalog/bindings/base_stb.lm3#L4669)
- [`image\stbir_set_non_pm_alpha_speed_over_quality`](../../docs/core_catalog/bindings/base_stb.lm3#L4685)
- [`image\stbir_set_output_pixel_subrect`](../../docs/core_catalog/bindings/base_stb.lm3#L4698)
- [`image\stbir_set_pixel_callbacks`](../../docs/core_catalog/bindings/base_stb.lm3#L4714)
- [`image\stbir_set_pixel_layouts`](../../docs/core_catalog/bindings/base_stb.lm3#L4728)
- [`image\stbir_set_pixel_subrect`](../../docs/core_catalog/bindings/base_stb.lm3#L4742)
- [`image\stbir_set_user_data`](../../docs/core_catalog/bindings/base_stb.lm3#L4758)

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

- [`image\SDL_BlitSurfaceScaled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43944) — Perform a scaled blit to a destination surface, which may be of a different format.
- [`image\SDL_BlitSurfaceTiledWithScale`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43975) — Perform a scaled and tiled blit to a destination surface, which may be of a different format.
- [`image\SDL_BlitSurfaceUncheckedScaled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44007)
- [`image\SDL_ScaleSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53860) — Creates a new surface identical to the existing surface, scaled to the desired size.
- [`image\stbi_hdr_to_ldr_scale`](../../docs/core_catalog/bindings/base_stb.lm3#L3443)
- [`image\stbi_ldr_to_hdr_scale`](../../docs/core_catalog/bindings/base_stb.lm3#L3691)
- [`image\stbir_resize`](../../docs/core_catalog/bindings/base_stb.lm3#L4405)
- [`image\stbir_resize_build_profile_info`](../../docs/core_catalog/bindings/base_stb.lm3#L4428)
- [`image\stbir_resize_extended`](../../docs/core_catalog/bindings/base_stb.lm3#L4441)
- [`image\stbir_resize_extended_profile_info`](../../docs/core_catalog/bindings/base_stb.lm3#L4453)
- [`image\stbir_resize_extended_split`](../../docs/core_catalog/bindings/base_stb.lm3#L4466)
- [`image\stbir_resize_float_linear`](../../docs/core_catalog/bindings/base_stb.lm3#L4480)
- [`image\stbir_resize_split_profile_info`](../../docs/core_catalog/bindings/base_stb.lm3#L4522)
- [`image\stbir_resize_uint8_linear`](../../docs/core_catalog/bindings/base_stb.lm3#L4537)
- [`image\stbir_resize_uint8_srgb`](../../docs/core_catalog/bindings/base_stb.lm3#L4557)

[All operator groups](../operators.en.md)
