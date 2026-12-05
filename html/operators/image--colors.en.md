# Colors, palettes and pixel formats

Colors, palettes and pixel formats — the cute_png, libwebp, LodePNG, NanoJPEG, Olive.c, SDL 3, stb and tPNG libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Group: `image`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_stb.lm3) | [Catalog](../../docs/core_catalog/catalog/base_stb.lmx) |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx) |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_lodepng.lm3) | [Catalog](../../docs/core_catalog/catalog/graphics_lodepng.lmx) |
| NanoJPEG | [Help](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3) | [Catalog](../../docs/core_catalog/catalog/graphics_nanojpeg.lmx) |
| Olive.c | [Help](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_olive.lm3) | [Catalog](../../docs/core_catalog/catalog/graphics_olive.lmx) |
| tPNG | [Help](../../docs/core_catalog/bindings/graphics_tpng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_tpng.lm3) | [Catalog](../../docs/core_catalog/catalog/graphics_tpng.lmx) |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_libwebp.lm3) | [Catalog](../../docs/core_catalog/catalog/media_libwebp.lmx) |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

<a id="purpose-colors"></a>
## Colors, palettes and pixel formats

- [`image\SDL_ConvertPixels`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4771) — Copy a block of pixels of one format to another format.
- [`image\SDL_ConvertPixelsAndColorspace`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4772) — Copy a block of pixels of one format and colorspace to another format and colorspace.
- [`image\SDL_ConvertSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4773) — Copy an existing surface to a new surface of the specified format.
- [`image\SDL_ConvertSurfaceAndColorspace`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4774) — Copy an existing surface to a new surface of the specified format and colorspace.
- [`image\SDL_CreatePalette`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4803) — Create a palette structure with the specified number of color entries.
- [`image\SDL_CreateSurfacePalette`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4816) — Create a palette and associate it with a surface.
- [`image\SDL_DestroyPalette`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4867) — Free a palette created with SDL_CreatePalette().
- [`image\SDL_GetMasksForPixelFormat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5222) — Convert one of the enumerated pixel formats to a bpp value and RGBA masks.
- [`image\SDL_GetPixelFormatDetails`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5252) — Create an SDL_PixelFormatDetails structure corresponding to a pixel format.
- [`image\SDL_GetPixelFormatForMasks`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5253) — Convert a bpp value and RGBA masks to an enumerated pixel format.
- [`image\SDL_GetPixelFormatName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5255) — Get the human readable name of a pixel format.
- [`image\SDL_GetRGB`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5268) — Get RGB values from a pixel in the specified format.
- [`image\SDL_GetRGBA`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5269) — Get RGBA values from a pixel in the specified format.
- [`image\SDL_GetSurfaceAlphaMod`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5328) — Get the additional alpha value used in blit operations.
- [`image\SDL_GetSurfaceColorKey`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5331) — Get the color key (transparent pixel) for a surface.
- [`image\SDL_GetSurfaceColorMod`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5332) — Get the additional color value multiplied into blit operations.
- [`image\SDL_GetSurfaceColorspace`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5333) — Get the colorspace used by a surface.
- [`image\SDL_GetSurfacePalette`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5335) — Get the palette used by a surface.
- [`image\SDL_MapRGB`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5608) — Map an RGB triple to an opaque pixel value for a given pixel format.
- [`image\SDL_MapRGBA`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5609) — Map an RGBA quadruple to a pixel value for a given pixel format.
- [`image\SDL_MapSurfaceRGB`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5610) — Map an RGB triple to an opaque pixel value for a surface.
- [`image\SDL_MapSurfaceRGBA`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5611) — Map an RGBA quadruple to a pixel value for a surface.
- [`image\SDL_PremultiplyAlpha`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5680) — Premultiply the alpha on a block of pixels.
- [`image\SDL_PremultiplySurfaceAlpha`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5681) — Premultiply the alpha in a surface.
- [`image\SDL_SetPaletteColors`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5948) — Set a range of colors in a palette.
- [`image\SDL_SetSurfaceAlphaMod`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5966) — Set an additional alpha value used in blit operations.
- [`image\SDL_SetSurfaceColorKey`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5969) — Set the color key (transparent pixel) in a surface.
- [`image\SDL_SetSurfaceColorMod`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5970) — Set an additional color value multiplied into blit operations.
- [`image\SDL_SetSurfaceColorspace`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5971) — Set the colorspace used by a surface.
- [`image\SDL_SetSurfacePalette`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5972) — Set the palette used by a surface.
- [`image\SDL_SurfaceHasColorKey`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6050)
- [`image\SharpYuvComputeConversionMatrix`](../../docs/core_catalog/catalog/media_libwebp.lmx#L56)
- [`image\SharpYuvConvert`](../../docs/core_catalog/catalog/media_libwebp.lmx#L57)
- [`image\SharpYuvConvertWithOptions`](../../docs/core_catalog/catalog/media_libwebp.lmx#L58)
- [`image\SharpYuvGetConversionMatrix`](../../docs/core_catalog/catalog/media_libwebp.lmx#L59)
- [`image\SharpYuvGetVersion`](../../docs/core_catalog/catalog/media_libwebp.lmx#L60)
- [`image\SharpYuvOptionsInit`](../../docs/core_catalog/catalog/media_libwebp.lmx#L61)
- [`image\SharpYuvOptionsInitInternal`](../../docs/core_catalog/catalog/media_libwebp.lmx#L62)
- [`image\cp_depallete_indexed_image`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L63)
- [`image\cp_premultiply`](../../docs/core_catalog/catalog/bundles_extra_cute_png.lmx#L95)
- [`image\lodepng_can_have_alpha`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L51)
- [`image\lodepng_color_mode_cleanup`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L72)
- [`image\lodepng_color_mode_copy`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L73)
- [`image\lodepng_color_mode_init`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L74)
- [`image\lodepng_color_mode_make`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L75)
- [`image\lodepng_color_stats_init`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L76)
- [`image\lodepng_compute_color_stats`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L78)
- [`image\lodepng_convert`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L79)
- [`image\lodepng_has_palette_alpha`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L103)
- [`image\lodepng_is_alpha_type`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L111)
- [`image\lodepng_is_palette_type`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L113)
- [`image\lodepng_palette_add`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L115)
- [`image\lodepng_palette_clear`](../../docs/core_catalog/catalog/graphics_lodepng.lmx#L116)
- [`image\njIsColor`](../../docs/core_catalog/catalog/graphics_nanojpeg.lmx#L73)
- [`image\olivec_blend_color`](../../docs/core_catalog/catalog/graphics_olive.lmx#L58)
- [`image\stbi_convert_iphone_png_to_rgb`](../../docs/core_catalog/catalog/base_stb.lmx#L929)
- [`image\stbi_convert_wchar_to_utf8`](../../docs/core_catalog/catalog/base_stb.lmx#L931)
- [`image\stbi_hdr_to_ldr_gamma`](../../docs/core_catalog/catalog/base_stb.lmx#L934)
- [`image\stbi_ldr_to_hdr_gamma`](../../docs/core_catalog/catalog/base_stb.lmx#L953)
- [`image\stbvox_get_fragment_shader_alpha_only`](../../docs/core_catalog/catalog/base_stb.lmx#L1772)
- [`image\tpng_get_rgba`](../../docs/core_catalog/catalog/graphics_tpng.lmx#L41)

<a id="example-capi_fccffc9fb2add23b"></a>
### Example: `image\tpng_get_rgba`

Reject an 8-byte zero signature and reset both output dimensions to zero.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_tpng\capi_fccffc9fb2add23b(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `rawData` | Exactly eight readable bytes, all zero. |
| `rawSize` | `8` — Actual input byte length. |
| `w` | Writable uint32_t initialized to 99. |
| `h` | Writable uint32_t initialized to 99. |

The example check expects: `1`.

[Example and result check](../../docs/core_catalog/bindings/graphics_tpng.help.lmx)

[All operator groups](../operators.en.md) · [Images](image.en.md)
