# Colors, palettes and pixel formats

Colors, palettes and pixel formats — the cute_png, libwebp, LodePNG, NanoJPEG, Olive.c, SDL 3, stb and tPNG libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_stb.lm3) | Image loading and processing, fonts, geometry and utility containers. |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3) | PNG processing and DEFLATE decompression. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_lodepng.lm3) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| NanoJPEG | [Help](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3) | Decode baseline JPEG images into library-owned buffers; the retained decoder keeps one global image state. |
| Olive.c | [Help](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_olive.lm3) | Draw into caller-owned pixel canvases with explicit width, height and row stride. |
| tPNG | [Help](../../docs/core_catalog/bindings/graphics_tpng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_tpng.lm3) | Decode a PNG byte buffer into allocated RGBA pixels with explicit width and height outputs. |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_libwebp.lm3) | WebP encoding and decoding, color conversion and animation containers. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-colors"></a>
## Colors, palettes and pixel formats

The pixel format determines channel order and pixel size. A palette maps an index to a color; format conversion transforms the channel values themselves. RGBA8, for example, contains four eight-bit channels per pixel.

The same red color in two representations: RGBA8 bytes and four normalized float components.

```lmx
Red:
    [4]u8: bytes [255 0 0 255]
    [4]float: normalized [1.0 0.0 0.0 1.0]
```

<a id="family-colors-palette"></a>
### Palettes and color indices

- `image\SDL_CreatePalette` — Create a palette structure with the specified number of color entries.
- `image\SDL_CreateSurfacePalette` — Create a palette and associate it with a surface.
- `image\SDL_DestroyPalette` — Free a palette created with SDL_CreatePalette().
- `image\SDL_GetSurfacePalette` — Get the palette used by a surface.
- `image\SDL_SetPaletteColors` — Set a range of colors in a palette.
- `image\SDL_SetSurfacePalette` — Set the palette used by a surface.
- `image\cp_depallete_indexed_image`
- `image\lodepng_has_palette_alpha`
- `image\lodepng_is_palette_type`
- `image\lodepng_palette_add`
- `image\lodepng_palette_clear`

<a id="family-colors-layout"></a>
### Channels and pixel formats

- `image\SDL_GetMasksForPixelFormat` — Convert one of the enumerated pixel formats to a bpp value and RGBA masks.
- `image\SDL_GetPixelFormatDetails` — Create an SDL_PixelFormatDetails structure corresponding to a pixel format.
- `image\SDL_GetPixelFormatForMasks` — Convert a bpp value and RGBA masks to an enumerated pixel format.
- `image\SDL_GetPixelFormatName` — Get the human readable name of a pixel format.
- `image\lodepng_color_mode_cleanup`
- `image\lodepng_color_mode_copy`
- `image\lodepng_color_mode_init`
- `image\lodepng_color_mode_make`
- `image\lodepng_get_bpp`
- `image\lodepng_get_channels`
- `image\lodepng_get_raw_size`

<a id="example-capi_40c443e47b01356f"></a>
#### Example: `image\lodepng_get_bpp`

Eight-bit RGBA has 32 bits per pixel.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_lodepng\capi_40c443e47b01356f(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `info` | Initialized LodePNGColorMode with colortype=LCT_RGBA and bitdepth=8. |

Conditions of this example:

- Use a correctly initialized mode and clean up owned palette storage after the fixture.

The example check expects: `32`.

[LMX example](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx#L61)

<a id="family-colors-convert"></a>
### Converting colors

- `image\SDL_ConvertPixels` — Copy a block of pixels of one format to another format.
- `image\SDL_ConvertPixelsAndColorspace` — Copy a block of pixels of one format and colorspace to another format and colorspace.
- `image\SDL_ConvertSurface` — Copy an existing surface to a new surface of the specified format.
- `image\SDL_ConvertSurfaceAndColorspace` — Copy an existing surface to a new surface of the specified format and colorspace.
- `image\SDL_GetRGB` — Get RGB values from a pixel in the specified format.
- `image\SDL_GetRGBA` — Get RGBA values from a pixel in the specified format.
- `image\SDL_GetSurfaceAlphaMod` — Get the additional alpha value used in blit operations.
- `image\SDL_MapRGB` — Map an RGB triple to an opaque pixel value for a given pixel format.
- `image\SDL_MapRGBA` — Map an RGBA quadruple to a pixel value for a given pixel format.
- `image\SDL_MapSurfaceRGB` — Map an RGB triple to an opaque pixel value for a surface.
- `image\SDL_MapSurfaceRGBA` — Map an RGBA quadruple to a pixel value for a surface.
- `image\SDL_PremultiplyAlpha` — Premultiply the alpha on a block of pixels.
- `image\SDL_PremultiplySurfaceAlpha` — Premultiply the alpha in a surface.
- `image\SDL_SetSurfaceAlphaMod` — Set an additional alpha value used in blit operations.
- `image\SharpYuvComputeConversionMatrix`
- `image\SharpYuvConvert`
- `image\SharpYuvConvertWithOptions`
- `image\SharpYuvGetConversionMatrix`
- `image\SharpYuvGetVersion`
- `image\SharpYuvOptionsInit`
- `image\SharpYuvOptionsInitInternal`
- `image\cp_premultiply`
- `image\lodepng_can_have_alpha`
- `image\lodepng_convert`
- `image\lodepng_is_alpha_type`
- `image\stbi_convert_iphone_png_to_rgb`
- `image\stbi_convert_wchar_to_utf8`
- `image\stbi_hdr_to_ldr_gamma`
- `image\stbi_ldr_to_hdr_gamma`
- `image\stbvox_get_fragment_shader_alpha_only`
- `image\tpng_get_rgba`
- `image\stbi_convert_iphone_png_to_rgb_thread`

<a id="example-capi_fccffc9fb2add23b"></a>
#### Example: `image\tpng_get_rgba`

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

[LMX example](../../docs/core_catalog/bindings/graphics_tpng.help.lmx#L60) · [LMX test](../../docs/core_catalog/bindings/graphics_tpng.help.lmx#L92)

<a id="family-colors-surface-color"></a>
### Surface color keys and settings

- `image\SDL_GetSurfaceColorKey` — Get the color key (transparent pixel) for a surface.
- `image\SDL_GetSurfaceColorMod` — Get the additional color value multiplied into blit operations.
- `image\SDL_GetSurfaceColorspace` — Get the colorspace used by a surface.
- `image\SDL_SetSurfaceColorKey` — Set the color key (transparent pixel) in a surface.
- `image\SDL_SetSurfaceColorMod` — Set an additional color value multiplied into blit operations.
- `image\SDL_SetSurfaceColorspace` — Set the colorspace used by a surface.
- `image\SDL_SurfaceHasColorKey`

<a id="family-colors-statistics"></a>
### Color composition and image statistics

- `image\lodepng_color_stats_init`
- `image\lodepng_compute_color_stats`
- `image\njIsColor`
- `image\lodepng_is_greyscale_type`

<a id="family-colors-blend"></a>
### Color blending

- `image\olivec_blend_color`

[All operator groups](../operators.en.md) · [Images](image.en.md)
