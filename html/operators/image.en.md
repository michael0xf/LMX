# Images

Images — the cute_png, gifdec, jo_gif, LibNSBMP, LibNSGIF, libspng, libwebp, LodePNG, msf_gif, NanoJPEG, Olive.c, QOI, SDL 3, stb, TJpgDec and tPNG libraries.

[All operator groups](../operators.en.md)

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

- `image\SDL_CreateSurface` — Allocate a new surface with a specific pixel format.
- `image\SDL_CreateSurfaceFrom` — Allocate a new surface with a specific pixel format and existing pixel data.
- `image\SDL_DestroySurface`
- `image\SDL_DuplicateSurface` — Creates a new surface identical to the existing surface.

<a id="family-surfaces-copy"></a>
### Copying and filling pixels

- `image\SDL_BlitSurface` — Performs a fast blit from the source surface to the destination surface with clipping.
- `image\SDL_BlitSurface9Grid` — Perform a scaled blit using the 9-grid algorithm to a destination surface, which may be of a different format.
- `image\SDL_BlitSurfaceTiled` — Perform a tiled blit to a destination surface, which may be of a different format.
- `image\SDL_BlitSurfaceUnchecked`
- `image\SDL_ClearSurface` — Clear a surface with a specific color, with floating point precision.
- `image\SDL_FlipSurface` — Flip a surface vertically or horizontally.
- `image\SDL_RotateSurface`
- `image\cp_flip_image_horizontal`
- `image\lodepng_info_copy`
- `image\lodepng_state_copy`
- `image\olivec_fill`
- `image\olivec_sprite_copy`

<a id="family-surfaces-access"></a>
### Surface memory access

- `image\SDL_LockSurface` — Set up a surface for directly accessing the pixels.
- `image\SDL_UnlockSurface` — Release a surface after directly accessing the pixels.

<a id="family-surfaces-settings"></a>
### Surface settings

- `image\SDL_AddSurfaceAlternateImage` — Add an alternate version of a surface.
- `image\SDL_GetSurfaceBlendMode` — Get the blend mode used for blit operations.
- `image\SDL_GetSurfaceImages` — Get an array including all versions of a surface.
- `image\SDL_GetSurfaceProperties` — Get the properties associated with a surface.
- `image\SDL_RemoveSurfaceAlternateImages` — Remove all alternate versions of a surface.
- `image\SDL_SetSurfaceBlendMode` — Set the blend mode used for blit operations.
- `image\SDL_SetSurfaceRLE` — Set the RLE acceleration hint for a surface.
- `image\SDL_SurfaceHasAlternateImages`
- `image\SDL_SurfaceHasRLE`
- `image\njGetImageSize`

<a id="family-surfaces-canvas"></a>
### Canvas regions and sprites

- `image\olivec_canvas`
- `image\olivec_sprite_blend`
- `image\olivec_subcanvas`

<a id="family-surfaces-stretch"></a>
### Stretching a surface

- `image\SDL_StretchSurface` — Perform a stretched pixel copy from one surface to another.

<a id="purpose-geometry"></a>
## Rectangles, regions and primitives

Rectangles describe image regions; drawing operations change canvas pixels. A W-by-H canvas has coordinates from 0 to W − 1 and from 0 to H − 1.

<a id="family-geometry-regions"></a>
### Rectangles and intersections

- `image\SDL_FillSurfaceRect` — Perform a fast fill of a rectangle with a specific color.
- `image\SDL_FillSurfaceRects` — Perform a fast fill of a set of rectangles with a specific color.
- `image\SDL_GetRectAndLineIntersection` — Calculate the intersection of a rectangle and line segment.
- `image\SDL_GetRectAndLineIntersectionFloat` — Calculate the intersection of a rectangle and line segment with float precision.
- `image\SDL_GetRectEnclosingPoints` — Calculate a minimal rectangle enclosing a set of points.
- `image\SDL_GetRectEnclosingPointsFloat` — Calculate a minimal rectangle enclosing a set of points with float precision.
- `image\SDL_GetRectIntersection` — Calculate the intersection of two rectangles.
- `image\SDL_GetRectIntersectionFloat` — Calculate the intersection of two rectangles with float precision.
- `image\SDL_GetRectUnion` — Calculate the union of two rectangles.
- `image\SDL_GetRectUnionFloat` — Calculate the union of two rectangles with float precision.
- `image\SDL_GetSurfaceClipRect` — Get the clipping rectangle for a surface.
- `image\SDL_HasRectIntersection` — Determine whether two rectangles intersect.
- `image\SDL_HasRectIntersectionFloat` — Determine whether two rectangles intersect with float precision.
- `image\SDL_PointInRect` — Determine whether a point resides inside a rectangle.
- `image\SDL_PointInRectFloat` — Determine whether a point resides inside a floating point rectangle.
- `image\SDL_RectEmpty` — Determine whether a rectangle has no area.
- `image\SDL_RectEmptyFloat` — Determine whether a floating point rectangle takes no space.
- `image\SDL_RectToFRect` — Convert an SDL_Rect to SDL_FRect
- `image\SDL_RectsEqual` — Determine whether two rectangles are equal.
- `image\SDL_RectsEqualEpsilon` — Determine whether two floating point rectangles are equal, within some given epsilon.
- `image\SDL_RectsEqualFloat` — Determine whether two floating point rectangles are equal, within a default epsilon.
- `image\SDL_SetSurfaceClipRect` — Set the clipping rectangle for a surface.
- `image\olivec_normalize_rect`
- `image\olivec_rect`
- `image\stbrp_pack_rects`

<a id="family-geometry-drawing"></a>
### Drawing shapes

- `image\olivec_circle`
- `image\olivec_ellipse`
- `image\olivec_line`
- `image\olivec_normalize_triangle`
- `image\olivec_pixel_bilinear`
- `image\olivec_sprite_copy_bilinear`
- `image\olivec_triangle`
- `image\olivec_triangle3c`
- `image\olivec_triangle3uv`
- `image\olivec_triangle3uv_bilinear`
- `image\olivec_triangle3z`

<a id="family-geometry-points"></a>
### Coordinate checks

- `image\olivec_in_bounds`
- `image\stbvox_get_bounds`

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

- `image\stbrp_init_target`
- `image\stbrp_setup_allow_out_of_mem`
- `image\stbrp_setup_heuristic`

<a id="family-geometry-barycentric"></a>
### Barycentric coordinates

- `image\olivec_barycentric`

<a id="purpose-resize"></a>
## Sizing, scaling and filtering

Resizing produces an image with different dimensions. The filter determines how neighboring samples contribute to each output pixel; format, channel count and row stride are separate inputs.

<a id="family-resize-config"></a>
### Resize filters and settings

- `image\stbir_build_samplers`
- `image\stbir_build_samplers_with_splits`
- `image\stbir_free_samplers`
- `image\stbir_resize_init`
- `image\stbir_set_buffer_ptrs`
- `image\stbir_set_datatypes`
- `image\stbir_set_edgemodes`
- `image\stbir_set_filter_callbacks`
- `image\stbir_set_filter_callbacks_new`
- `image\stbir_set_filters`
- `image\stbir_set_input_subrect`
- `image\stbir_set_non_pm_alpha_speed_over_quality`
- `image\stbir_set_output_pixel_subrect`
- `image\stbir_set_pixel_callbacks`
- `image\stbir_set_pixel_layouts`
- `image\stbir_set_pixel_subrect`
- `image\stbir_set_user_data`

<a id="family-resize-resize"></a>
### Performing a resize

- `image\SDL_BlitSurfaceScaled` — Perform a scaled blit to a destination surface, which may be of a different format.
- `image\SDL_BlitSurfaceTiledWithScale` — Perform a scaled and tiled blit to a destination surface, which may be of a different format.
- `image\SDL_BlitSurfaceUncheckedScaled`
- `image\SDL_ScaleSurface` — Creates a new surface identical to the existing surface, scaled to the desired size.
- `image\stbi_hdr_to_ldr_scale`
- `image\stbi_ldr_to_hdr_scale`
- `image\stbir_resize`
- `image\stbir_resize_build_profile_info`
- `image\stbir_resize_extended`
- `image\stbir_resize_extended_profile_info`
- `image\stbir_resize_extended_split`
- `image\stbir_resize_float_linear`
- `image\stbir_resize_split_profile_info`
- `image\stbir_resize_uint8_linear`
- `image\stbir_resize_uint8_srgb`

[All operator groups](../operators.en.md)
