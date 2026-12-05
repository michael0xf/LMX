# Images

Images — the cute_png, gifdec, jo_gif, LibNSBMP, LibNSGIF, libspng, libwebp, LodePNG, msf_gif, NanoJPEG, Olive.c, QOI, SDL 3, stb, TJpgDec and tPNG libraries.

[All operator groups](../operators.en.md)

Group: `image`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_stb.lm3) | [Catalog](../../docs/core_catalog/catalog/base_stb.lmx) |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx) |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_lodepng.lm3) | [Catalog](../../docs/core_catalog/catalog/graphics_lodepng.lmx) |
| NanoJPEG | [Help](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3) | [Catalog](../../docs/core_catalog/catalog/graphics_nanojpeg.lmx) |
| Olive.c | [Help](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_olive.lm3) | [Catalog](../../docs/core_catalog/catalog/graphics_olive.lmx) |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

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
| [Decoding and reading](image--decoding.en.md) | 114 |
| [Colors, palettes and pixel formats](image--colors.en.md) | 61 |
| [Tiles, voxels and connectivity](image--tiles.en.md) | 53 |
| [Frames and animation](image--animation.en.md) | 66 |
| [Metadata and file chunks](image--metadata.en.md) | 59 |
| [Encoding and writing](image--encoding.en.md) | 107 |
| [Contexts, memory and diagnostics](image--utilities.en.md) | 87 |

## Contents

- [Surfaces and pixel buffers](#purpose-surfaces)
- [Rectangles, regions and primitives](#purpose-geometry)
- [Sizing, scaling and filtering](#purpose-resize)

<a id="purpose-surfaces"></a>
## Surfaces and pixel buffers

- [`image\SDL_AddSurfaceAlternateImage`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4642) — Add an alternate version of a surface.
- [`image\SDL_BlitSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4714) — Performs a fast blit from the source surface to the destination surface with clipping.
- [`image\SDL_BlitSurface9Grid`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4715) — Perform a scaled blit using the 9-grid algorithm to a destination surface, which may be of a different format.
- [`image\SDL_BlitSurfaceTiled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4717) — Perform a tiled blit to a destination surface, which may be of a different format.
- [`image\SDL_BlitSurfaceUnchecked`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4719)
- [`image\SDL_ClearSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4744) — Clear a surface with a specific color, with floating point precision.
- [`image\SDL_CreateSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4814) — Allocate a new surface with a specific pixel format.
- [`image\SDL_CreateSurfaceFrom`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4815) — Allocate a new surface with a specific pixel format and existing pixel data.
- [`image\SDL_DestroySurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4873)
- [`image\SDL_DuplicateSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4891) — Creates a new surface identical to the existing surface.
- [`image\SDL_FlipSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4927) — Flip a surface vertically or horizontally.
- [`image\SDL_GetSurfaceBlendMode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5329) — Get the blend mode used for blit operations.
- [`image\SDL_GetSurfaceImages`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5334) — Get an array including all versions of a surface.
- [`image\SDL_GetSurfaceProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5336) — Get the properties associated with a surface.
- [`image\SDL_LockSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5582) — Set up a surface for directly accessing the pixels.
- [`image\SDL_RemoveSurfaceAlternateImages`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5760) — Remove all alternate versions of a surface.
- [`image\SDL_RotateSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5836)
- [`image\SDL_SetSurfaceBlendMode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5967) — Set the blend mode used for blit operations.
- [`image\SDL_SetSurfaceRLE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5973) — Set the RLE acceleration hint for a surface.
- [`image\SDL_StretchSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6045) — Perform a stretched pixel copy from one surface to another.
- [`image\SDL_SurfaceHasAlternateImages`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6049)
- [`image\SDL_SurfaceHasRLE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6051)
- [`image\SDL_UnlockSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6104) — Release a surface after directly accessing the pixels.
- [`image\cp_flip_image_horizontal`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L70)
- [`image\lodepng_info_copy`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L107)
- [`image\lodepng_state_copy`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L121)
- [`image\njGetImageSize`](../../docs/core_catalog/catalog/graphics_nanojpeg.lmx#L69)
- [`image\olivec_canvas`](../../docs/core_catalog/catalog/graphics_olive.lmx#L59)
- [`image\olivec_fill`](../../docs/core_catalog/catalog/graphics_olive.lmx#L62)
- [`image\olivec_sprite_blend`](../../docs/core_catalog/catalog/graphics_olive.lmx#L70)
- [`image\olivec_sprite_copy`](../../docs/core_catalog/catalog/graphics_olive.lmx#L71)
- [`image\olivec_subcanvas`](../../docs/core_catalog/catalog/graphics_olive.lmx#L73)

<a id="purpose-geometry"></a>
## Rectangles, regions and primitives

- [`image\SDL_FillSurfaceRect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4923) — Perform a fast fill of a rectangle with a specific color.
- [`image\SDL_FillSurfaceRects`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4924) — Perform a fast fill of a set of rectangles with a specific color.
- [`image\SDL_GetRectAndLineIntersection`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5272) — Calculate the intersection of a rectangle and line segment.
- [`image\SDL_GetRectAndLineIntersectionFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5273) — Calculate the intersection of a rectangle and line segment with float precision.
- [`image\SDL_GetRectEnclosingPoints`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5275) — Calculate a minimal rectangle enclosing a set of points.
- [`image\SDL_GetRectEnclosingPointsFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5276) — Calculate a minimal rectangle enclosing a set of points with float precision.
- [`image\SDL_GetRectIntersection`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5277) — Calculate the intersection of two rectangles.
- [`image\SDL_GetRectIntersectionFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5278) — Calculate the intersection of two rectangles with float precision.
- [`image\SDL_GetRectUnion`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5279) — Calculate the union of two rectangles.
- [`image\SDL_GetRectUnionFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5280) — Calculate the union of two rectangles with float precision.
- [`image\SDL_GetSurfaceClipRect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5330) — Get the clipping rectangle for a surface.
- [`image\SDL_HasRectIntersection`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5455) — Determine whether two rectangles intersect.
- [`image\SDL_HasRectIntersectionFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5456) — Determine whether two rectangles intersect with float precision.
- [`image\SDL_PointInRect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5676) — Determine whether a point resides inside a rectangle.
- [`image\SDL_PointInRectFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5677) — Determine whether a point resides inside a floating point rectangle.
- [`image\SDL_RectEmpty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5736) — Determine whether a rectangle has no area.
- [`image\SDL_RectEmptyFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5737) — Determine whether a floating point rectangle takes no space.
- [`image\SDL_RectToFRect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5739) — Convert an SDL_Rect to SDL_FRect
- [`image\SDL_RectsEqual`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5740) — Determine whether two rectangles are equal.
- [`image\SDL_RectsEqualEpsilon`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5741) — Determine whether two floating point rectangles are equal, within some given epsilon.
- [`image\SDL_RectsEqualFloat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5742) — Determine whether two floating point rectangles are equal, within a default epsilon.
- [`image\SDL_SetSurfaceClipRect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5968) — Set the clipping rectangle for a surface.
- [`image\olivec_barycentric`](../../docs/core_catalog/catalog/graphics_olive.lmx#L57)
- [`image\olivec_circle`](../../docs/core_catalog/catalog/graphics_olive.lmx#L60)
- [`image\olivec_ellipse`](../../docs/core_catalog/catalog/graphics_olive.lmx#L61)
- [`image\olivec_in_bounds`](../../docs/core_catalog/catalog/graphics_olive.lmx#L64)
- [`image\olivec_line`](../../docs/core_catalog/catalog/graphics_olive.lmx#L65)
- [`image\olivec_normalize_rect`](../../docs/core_catalog/catalog/graphics_olive.lmx#L66)
- [`image\olivec_normalize_triangle`](../../docs/core_catalog/catalog/graphics_olive.lmx#L67)
- [`image\olivec_pixel_bilinear`](../../docs/core_catalog/catalog/graphics_olive.lmx#L68)
- [`image\olivec_rect`](../../docs/core_catalog/catalog/graphics_olive.lmx#L69)
- [`image\olivec_sprite_copy_bilinear`](../../docs/core_catalog/catalog/graphics_olive.lmx#L72)
- [`image\olivec_triangle`](../../docs/core_catalog/catalog/graphics_olive.lmx#L75)
- [`image\olivec_triangle3c`](../../docs/core_catalog/catalog/graphics_olive.lmx#L76)
- [`image\olivec_triangle3uv`](../../docs/core_catalog/catalog/graphics_olive.lmx#L77)
- [`image\olivec_triangle3uv_bilinear`](../../docs/core_catalog/catalog/graphics_olive.lmx#L78)
- [`image\olivec_triangle3z`](../../docs/core_catalog/catalog/graphics_olive.lmx#L79)
- [`image\stbrp_init_target`](../../docs/core_catalog/catalog/base_stb.lmx#L1479)
- [`image\stbrp_pack_rects`](../../docs/core_catalog/catalog/base_stb.lmx#L1480)
- [`image\stbrp_setup_allow_out_of_mem`](../../docs/core_catalog/catalog/base_stb.lmx#L1481)
- [`image\stbrp_setup_heuristic`](../../docs/core_catalog/catalog/base_stb.lmx#L1482)
- [`image\stbvox_get_bounds`](../../docs/core_catalog/catalog/base_stb.lmx#L1768)

<a id="example-capi_72a92ba9e6bc5650"></a>
### Example: `image\olivec_in_bounds`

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

[Example and result check](../../docs/core_catalog/bindings/graphics_olive.help.lmx)

<a id="purpose-resize"></a>
## Sizing, scaling and filtering

- [`image\SDL_BlitSurfaceScaled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4716) — Perform a scaled blit to a destination surface, which may be of a different format.
- [`image\SDL_BlitSurfaceTiledWithScale`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4718) — Perform a scaled and tiled blit to a destination surface, which may be of a different format.
- [`image\SDL_BlitSurfaceUncheckedScaled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4720)
- [`image\SDL_ScaleSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5858) — Creates a new surface identical to the existing surface, scaled to the desired size.
- [`image\hexwave_generate_samples`](../../docs/core_catalog/catalog/base_stb.lmx#L463)
- [`image\lodepng_is_greyscale_type`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L112)
- [`image\stbi_hdr_to_ldr_scale`](../../docs/core_catalog/catalog/base_stb.lmx#L935)
- [`image\stbi_ldr_to_hdr_scale`](../../docs/core_catalog/catalog/base_stb.lmx#L954)
- [`image\stbir_build_samplers`](../../docs/core_catalog/catalog/base_stb.lmx#L1380)
- [`image\stbir_build_samplers_with_splits`](../../docs/core_catalog/catalog/base_stb.lmx#L1381)
- [`image\stbir_free_samplers`](../../docs/core_catalog/catalog/base_stb.lmx#L1382)
- [`image\stbir_resize`](../../docs/core_catalog/catalog/base_stb.lmx#L1393)
- [`image\stbir_resize_build_profile_info`](../../docs/core_catalog/catalog/base_stb.lmx#L1394)
- [`image\stbir_resize_extended`](../../docs/core_catalog/catalog/base_stb.lmx#L1395)
- [`image\stbir_resize_extended_profile_info`](../../docs/core_catalog/catalog/base_stb.lmx#L1396)
- [`image\stbir_resize_extended_split`](../../docs/core_catalog/catalog/base_stb.lmx#L1397)
- [`image\stbir_resize_float_linear`](../../docs/core_catalog/catalog/base_stb.lmx#L1398)
- [`image\stbir_resize_init`](../../docs/core_catalog/catalog/base_stb.lmx#L1399)
- [`image\stbir_resize_split_profile_info`](../../docs/core_catalog/catalog/base_stb.lmx#L1400)
- [`image\stbir_resize_uint8_linear`](../../docs/core_catalog/catalog/base_stb.lmx#L1401)
- [`image\stbir_resize_uint8_srgb`](../../docs/core_catalog/catalog/base_stb.lmx#L1402)
- [`image\stbir_set_buffer_ptrs`](../../docs/core_catalog/catalog/base_stb.lmx#L1405)
- [`image\stbir_set_datatypes`](../../docs/core_catalog/catalog/base_stb.lmx#L1406)
- [`image\stbir_set_edgemodes`](../../docs/core_catalog/catalog/base_stb.lmx#L1407)
- [`image\stbir_set_filter_callbacks`](../../docs/core_catalog/catalog/base_stb.lmx#L1408)
- [`image\stbir_set_filter_callbacks_new`](../../docs/core_catalog/catalog/base_stb.lmx#L1409)
- [`image\stbir_set_filters`](../../docs/core_catalog/catalog/base_stb.lmx#L1410)
- [`image\stbir_set_input_subrect`](../../docs/core_catalog/catalog/base_stb.lmx#L1411)
- [`image\stbir_set_non_pm_alpha_speed_over_quality`](../../docs/core_catalog/catalog/base_stb.lmx#L1412)
- [`image\stbir_set_output_pixel_subrect`](../../docs/core_catalog/catalog/base_stb.lmx#L1413)
- [`image\stbir_set_pixel_callbacks`](../../docs/core_catalog/catalog/base_stb.lmx#L1414)
- [`image\stbir_set_pixel_layouts`](../../docs/core_catalog/catalog/base_stb.lmx#L1415)
- [`image\stbir_set_pixel_subrect`](../../docs/core_catalog/catalog/base_stb.lmx#L1416)
- [`image\stbir_set_user_data`](../../docs/core_catalog/catalog/base_stb.lmx#L1417)

[All operator groups](../operators.en.md)
