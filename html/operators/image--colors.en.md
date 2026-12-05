# Colors, palettes and pixel formats

Colors, palettes and pixel formats — the cute_png, libwebp, LodePNG, NanoJPEG, Olive.c, SDL 3, stb and tPNG libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `palette`, `surface`, `img`, `info` | Palette, associated surface or color-mode description. |
| `colors`, `firstcolor`, `ncolors` | Color array, first modified index and number of colors to write. |
| `r`, `g`, `b`, `a` | A color or its components. Separate channels and packed colors use the representation specified by the method signature. |

- [`image\SDL_CreatePalette`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44791) — Create a palette structure with the specified number of color entries.
- [`image\SDL_CreateSurfacePalette`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44959) — Create a palette and associate it with a surface.
- [`image\SDL_DestroyPalette`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45331) — Free a palette created with SDL_CreatePalette().
- [`image\SDL_GetSurfacePalette`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49957) — Get the palette used by a surface.
- [`image\SDL_SetPaletteColors`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54834) — Set a range of colors in a palette.
- [`image\SDL_SetSurfacePalette`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55165) — Set the palette used by a surface.
- [`image\cp_depallete_indexed_image`](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3#L170)
- [`image\lodepng_has_palette_alpha`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1439)
- [`image\lodepng_is_palette_type`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1574)
- [`image\lodepng_palette_add`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1600)
- [`image\lodepng_palette_clear`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1616)

<a id="family-colors-layout"></a>
### Channels and pixel formats

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `format`, `bitdepth`, `colortype` | Pixel representation: channel order, component type and bit depth. Match it to the supplied data. |
| `Rmask`, `Gmask`, `Bmask`, `Amask`, `bpp` | Channel bit masks and bits per pixel, describing component positions in a packed value. |
| `info`, `color`, `source`, `dest` | Color-mode description; source/dest select the source and destination descriptions when copying. |
| `w`, `h` | Width and height in pixels. A conversion specifies its input and output dimensions separately. |

- [`image\SDL_GetMasksForPixelFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48642) — Convert one of the enumerated pixel formats to a bpp value and RGBA masks.
- [`image\SDL_GetPixelFormatDetails`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48930) — Create an SDL_PixelFormatDetails structure corresponding to a pixel format.
- [`image\SDL_GetPixelFormatForMasks`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48942) — Convert a bpp value and RGBA masks to an enumerated pixel format.
- [`image\SDL_GetPixelFormatName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48970) — Get the human readable name of a pixel format.
- [`image\lodepng_color_mode_cleanup`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L989)
- [`image\lodepng_color_mode_copy`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1001)
- [`image\lodepng_color_mode_init`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1014)
- [`image\lodepng_color_mode_make`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1026)
- [`image\lodepng_get_bpp`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1401)
- [`image\lodepng_get_channels`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1413)
- [`image\lodepng_get_raw_size`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1425)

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

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `src`, `dst`, `in`, `out`, `input`, `buffer`, `rawData` | Source/destination surface or pixel/component storage. Convert reads the input and writes the destination. |
| `arg1`, `arg2`, `arg3` | In SharpYuvOptionsInitInternal: arg1 is the RGB→YUV matrix, arg2 receives options, and arg3 is the SharpYUV ABI version. |
| `surface`, `img` | Surface or canvas. Copy operations read `src`/`source` and modify `dst`/`dest`. |
| `width`, `height`, `w`, `h` | Width and height in pixels. A conversion specifies its input and output dimensions separately. |
| `src_pitch`, `dst_pitch` | Byte distance between successive row starts, including both pixel data and row padding. |
| `r`, `g`, `b`, `a`, `alpha` | A color or its components. Separate channels and packed colors use the representation specified by the method signature. |
| `src_format`, `dst_format`, `format`, `mode_in`, `mode_out`, `rgb_bit_depth`, `yuv_bit_depth` | Source and destination component formats; bit depth is separate from channel count. |
| `colorspace`, `src_colorspace`, `dst_colorspace`, `src_properties`, `dst_properties`, `props`, `matrix`, `matrix_type`, `yuv_matrix`, `yuv_color_space`, `options`, `info` | Color spaces and conversion options, including the selected RGB/YUV matrix. |
| `rawSize`, `r_ptr`, `g_ptr`, `b_ptr`, `y_ptr`, `u_ptr`, `v_ptr`, `rgb_stride`, `rgb_step`, `y_stride`, `u_stride`, `v_stride`, `bufferlen` | Input and output storage. RGB/YUV planes are separate; stride is row spacing and rgb_step is spacing between consecutive samples of one channel. |
| `pixelvalue`, `palette`, `gamma`, `linear`, `flag_true_if_should_convert` | Packed pixel and palette for component extraction, or conversion coefficients and an enable flag. |

- [`image\SDL_ConvertPixels`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44374) — Copy a block of pixels of one format to another format.
- [`image\SDL_ConvertPixelsAndColorspace`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44393) — Copy a block of pixels of one format and colorspace to another format and colorspace.
- [`image\SDL_ConvertSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44416) — Copy an existing surface to a new surface of the specified format.
- [`image\SDL_ConvertSurfaceAndColorspace`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44429) — Copy an existing surface to a new surface of the specified format and colorspace.
- [`image\SDL_GetRGB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49116) — Get RGB values from a pixel in the specified format.
- [`image\SDL_GetRGBA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49133) — Get RGBA values from a pixel in the specified format.
- [`image\SDL_GetSurfaceAlphaMod`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49865) — Get the additional alpha value used in blit operations.
- [`image\SDL_MapRGB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51899) — Map an RGB triple to an opaque pixel value for a given pixel format.
- [`image\SDL_MapRGBA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51915) — Map an RGBA quadruple to a pixel value for a given pixel format.
- [`image\SDL_MapSurfaceRGB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51932) — Map an RGB triple to an opaque pixel value for a surface.
- [`image\SDL_MapSurfaceRGBA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51947) — Map an RGBA quadruple to a pixel value for a surface.
- [`image\SDL_PremultiplyAlpha`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52367) — Premultiply the alpha on a block of pixels.
- [`image\SDL_PremultiplySurfaceAlpha`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52387) — Premultiply the alpha in a surface.
- [`image\SDL_SetSurfaceAlphaMod`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55084) — Set an additional alpha value used in blit operations.
- [`image\SharpYuvComputeConversionMatrix`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1333)
- [`image\SharpYuvConvert`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1346)
- [`image\SharpYuvConvertWithOptions`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1373)
- [`image\SharpYuvGetConversionMatrix`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1400)
- [`image\SharpYuvGetVersion`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1301)
- [`image\SharpYuvOptionsInit`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1412)
- [`image\SharpYuvOptionsInitInternal`](../../docs/core_catalog/bindings/media_libwebp.lm3#L1425)
- [`image\cp_premultiply`](../../docs/core_catalog/bindings/bundles_extra_cute_png.lm3#L327)
- [`image\lodepng_can_have_alpha`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L723)
- [`image\lodepng_convert`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1079)
- [`image\lodepng_is_alpha_type`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1550)
- [`image\stbi_convert_iphone_png_to_rgb`](../../docs/core_catalog/bindings/base_stb.lm3#L3370)
- [`image\stbi_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/base_stb.lm3#L3394)
- [`image\stbi_hdr_to_ldr_gamma`](../../docs/core_catalog/bindings/base_stb.lm3#L3431)
- [`image\stbi_ldr_to_hdr_gamma`](../../docs/core_catalog/bindings/base_stb.lm3#L3679)
- [`image\stbvox_get_fragment_shader_alpha_only`](../../docs/core_catalog/bindings/base_stb.lm3#L6350)
- [`image\tpng_get_rgba`](../../docs/core_catalog/bindings/graphics_tpng.lm3#L18)
- [`image\stbi_convert_iphone_png_to_rgb_thread`](../../docs/core_catalog/bindings/base_stb.lm3#L3382)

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

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `surface` | Surface whose property is read or changed. |
| `r`, `g`, `b` | A color or its components. Separate channels and packed colors use the representation specified by the method signature. |
| `key`, `enabled` | Color key and its enable flag: pixels of that color are skipped during blitting. |
| `colorspace` | Surface color-space identifier. |

- [`image\SDL_GetSurfaceColorKey`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49904) — Get the color key (transparent pixel) for a surface.
- [`image\SDL_GetSurfaceColorMod`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49917) — Get the additional color value multiplied into blit operations.
- [`image\SDL_GetSurfaceColorspace`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49932) — Get the colorspace used by a surface.
- [`image\SDL_SetSurfaceColorKey`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55123) — Set the color key (transparent pixel) in a surface.
- [`image\SDL_SetSurfaceColorMod`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55137) — Set an additional color value multiplied into blit operations.
- [`image\SDL_SetSurfaceColorspace`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55152) — Set the colorspace used by a surface.
- [`image\SDL_SurfaceHasColorKey`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56173)

<a id="family-colors-statistics"></a>
### Color composition and image statistics

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `image`, `w`, `h` | Input pixels and image dimensions. |
| `info`, `mode_in` | Color-mode description used to read pixels or test a color type. |
| `stats` | Mutable color statistics accumulated while analyzing the image. |

- [`image\lodepng_color_stats_init`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1039)
- [`image\lodepng_compute_color_stats`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1063)
- [`image\njIsColor`](../../docs/core_catalog/bindings/graphics_nanojpeg.lm3#L160)
- [`image\lodepng_is_greyscale_type`](../../docs/core_catalog/bindings/graphics_lodepng.lm3#L1562)

<a id="family-colors-blend"></a>
### Color blending

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `c1` | Address of the packed color to modify; blending writes its result here. |
| `c2` | Overlay color including its alpha. |

- [`image\olivec_blend_color`](../../docs/core_catalog/bindings/graphics_olive.lm3#L238)

[All operator groups](../operators.en.md) · [Images](image.en.md)
