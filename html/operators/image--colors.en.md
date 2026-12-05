# Colors, palettes and pixel formats

Colors, palettes and pixel formats — the cute_png, libwebp, LodePNG, NanoJPEG, Olive.c, SDL 3, stb and tPNG libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L83596) | Image loading and processing, fonts, geometry and utility containers. |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2430) | PNG processing and DEFLATE decompression. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L78414) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| NanoJPEG | [Help](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L79912) | Decode baseline JPEG images into library-owned buffers; the retained decoder keeps one global image state. |
| Olive.c | [Help](../../docs/core_catalog/bindings/graphics_olive.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L80035) | Draw into caller-owned pixel canvases with explicit width, height and row stride. |
| tPNG | [Help](../../docs/core_catalog/bindings/graphics_tpng.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L90497) | Decode a PNG byte buffer into allocated RGBA pixels with explicit width and height outputs. |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L75638) | WebP encoding and decoding, color conversion and animation containers. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L81482) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\CreatePalette`](../../docs/core_catalog/bindings/image.lm2#L81488) — Create a palette structure with the specified number of color entries.
- [`image\CreateSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L82280) — Create a palette and associate it with a surface.
- [`image\DestroyPalette`](../../docs/core_catalog/bindings/image.lm2#L82202) — Free a palette created with SDL_CreatePalette().
- [`image\GetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L82300) — Get the palette used by a surface.
- [`image\SetPaletteColors`](../../docs/core_catalog/bindings/image.lm2#L81977) — Set a range of colors in a palette.
- [`image\SetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L82417) — Set the palette used by a surface.
- [`image\cp_depallete_indexed_image`](../../docs/core_catalog/bindings/image.lm2#L2550)
- [`image\lodepng_has_palette_alpha`](../../docs/core_catalog/bindings/image.lm2#L78955)
- [`image\lodepng_is_palette_type`](../../docs/core_catalog/bindings/image.lm2#L78980)
- [`image\lodepng_palette_add`](../../docs/core_catalog/bindings/image.lm2#L78793)
- [`image\lodepng_palette_clear`](../../docs/core_catalog/bindings/image.lm2#L78985)

<a id="family-colors-layout"></a>
### Channels and pixel formats

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `format`, `bitdepth`, `colortype` | Pixel representation: channel order, component type and bit depth. Match it to the supplied data. |
| `Rmask`, `Gmask`, `Bmask`, `Amask`, `bpp` | Channel bit masks and bits per pixel, describing component positions in a packed value. |
| `info`, `color`, `source`, `dest` | Color-mode description; source/dest select the source and destination descriptions when copying. |
| `w`, `h` | Width and height in pixels. A conversion specifies its input and output dimensions separately. |

- [`image\GetMasksForPixelFormat`](../../docs/core_catalog/bindings/image.lm2#L81606) — Convert one of the enumerated pixel formats to a bpp value and RGBA masks.
- [`image\GetPixelFormatDetails`](../../docs/core_catalog/bindings/image.lm2#L82091) — Create an SDL_PixelFormatDetails structure corresponding to a pixel format.
- [`image\GetPixelFormatForMasks`](../../docs/core_catalog/bindings/image.lm2#L81590) — Convert a bpp value and RGBA masks to an enumerated pixel format.
- [`image\GetPixelFormatName`](../../docs/core_catalog/bindings/image.lm2#L82096) — Get the human readable name of a pixel format.
- [`image\lodepng_color_mode_cleanup`](../../docs/core_catalog/bindings/image.lm2#L78935)
- [`image\lodepng_color_mode_copy`](../../docs/core_catalog/bindings/image.lm2#L78890)
- [`image\lodepng_color_mode_init`](../../docs/core_catalog/bindings/image.lm2#L78940)
- [`image\lodepng_color_mode_make`](../../docs/core_catalog/bindings/image.lm2#L78433)
- [`image\lodepng_get_bpp`](../../docs/core_catalog/bindings/image.lm2#L78945)
- [`image\lodepng_get_channels`](../../docs/core_catalog/bindings/image.lm2#L78950)
- [`image\lodepng_get_raw_size`](../../docs/core_catalog/bindings/image.lm2#L78806)

<a id="example-capi_40c443e47b01356f"></a>
#### Example: `image\lodepng_get_bpp`

Eight-bit RGBA has 32 bits per pixel.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\lodepng\prepared\lodepng_get_bpp(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `info` | Initialized LodePNGColorMode with colortype=LCT_RGBA and bitdepth=8. |

Conditions of this example:

- Use a correctly initialized mode and clean up owned palette storage after the fixture.

The example check expects: `32`.

[LMX example](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/graphics_lodepng.help.lmx#L62)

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

- [`image\ConvertPixels`](../../docs/core_catalog/bindings/image.lm2#L81541) — Copy a block of pixels of one format to another format.
- [`image\ConvertPixelsAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L81523) — Copy a block of pixels of one format and colorspace to another format and colorspace.
- [`image\ConvertSurface`](../../docs/core_catalog/bindings/image.lm2#L81867) — Copy an existing surface to a new surface of the specified format.
- [`image\ConvertSurfaceAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L81882) — Copy an existing surface to a new surface of the specified format and colorspace.
- [`image\GetRGB`](../../docs/core_catalog/bindings/image.lm2#L81621) — Get RGB values from a pixel in the specified format.
- [`image\GetRGBA`](../../docs/core_catalog/bindings/image.lm2#L81638) — Get RGBA values from a pixel in the specified format.
- [`image\GetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L82346) — Get the additional alpha value used in blit operations.
- [`image\MapRGB`](../../docs/core_catalog/bindings/image.lm2#L82080) — Map an RGB triple to an opaque pixel value for a given pixel format.
- [`image\MapRGBA`](../../docs/core_catalog/bindings/image.lm2#L82065) — Map an RGBA quadruple to a pixel value for a given pixel format.
- [`image\MapSurfaceRGB`](../../docs/core_catalog/bindings/image.lm2#L81911) — Map an RGB triple to an opaque pixel value for a surface.
- [`image\MapSurfaceRGBA`](../../docs/core_catalog/bindings/image.lm2#L81897) — Map an RGBA quadruple to a pixel value for a surface.
- [`image\PremultiplyAlpha`](../../docs/core_catalog/bindings/image.lm2#L81560) — Premultiply the alpha on a block of pixels.
- [`image\PremultiplySurfaceAlpha`](../../docs/core_catalog/bindings/image.lm2#L81682) — Premultiply the alpha in a surface.
- [`image\SetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L81823) — Set an additional alpha value used in blit operations.
- [`image\SharpYuvComputeConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L77118)
- [`image\SharpYuvConvert`](../../docs/core_catalog/bindings/image.lm2#L76309)
- [`image\SharpYuvConvertWithOptions`](../../docs/core_catalog/bindings/image.lm2#L76284)
- [`image\SharpYuvGetConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L76614)
- [`image\SharpYuvGetVersion`](../../docs/core_catalog/bindings/image.lm2#L77149)
- [`image\SharpYuvOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L77129)
- [`image\SharpYuvOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L76129)
- [`image\cp_premultiply`](../../docs/core_catalog/bindings/image.lm2#L2570)
- [`image\lodepng_can_have_alpha`](../../docs/core_catalog/bindings/image.lm2#L78910)
- [`image\lodepng_convert`](../../docs/core_catalog/bindings/image.lm2#L78532)
- [`image\lodepng_is_alpha_type`](../../docs/core_catalog/bindings/image.lm2#L78970)
- [`image\stbi_convert_iphone_png_to_rgb`](../../docs/core_catalog/bindings/image.lm2#L83633)
- [`image\stbi_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/image.lm2#L85043)
- [`image\stbi_hdr_to_ldr_gamma`](../../docs/core_catalog/bindings/image.lm2#L83602)
- [`image\stbi_ldr_to_hdr_gamma`](../../docs/core_catalog/bindings/image.lm2#L83607)
- [`image\stbvox_get_fragment_shader_alpha_only`](../../docs/core_catalog/bindings/image.lm2#L85138)
- [`image\tpng_get_rgba`](../../docs/core_catalog/bindings/image.lm2#L90506)
- [`image\stbi_convert_iphone_png_to_rgb_thread`](../../docs/core_catalog/bindings/image.lm2#L83638)

<a id="example-capi_fccffc9fb2add23b"></a>
#### Example: `image\tpng_get_rgba`

Reject an 8-byte zero signature and reset both output dimensions to zero.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\tpng\prepared\tpng_get_rgba(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `rawData` | Exactly eight readable bytes, all zero. |
| `rawSize` | `8` — Actual input byte length. |
| `w` | Writable uint32_t initialized to 99. |
| `h` | Writable uint32_t initialized to 99. |

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/graphics_tpng.help.lmx#L62) · [LMX test](../../docs/core_catalog/bindings/graphics_tpng.help.lmx#L93)

<a id="family-colors-surface-color"></a>
### Surface color keys and settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `surface` | Surface whose property is read or changed. |
| `r`, `g`, `b` | A color or its components. Separate channels and packed colors use the representation specified by the method signature. |
| `key`, `enabled` | Color key and its enable flag: pixels of that color are skipped during blitting. |
| `colorspace` | Surface color-space identifier. |

- [`image\GetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L82406) — Get the color key (transparent pixel) for a surface.
- [`image\GetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L82430) — Get the additional color value multiplied into blit operations.
- [`image\GetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L82295) — Get the colorspace used by a surface.
- [`image\SetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L81695) — Set the color key (transparent pixel) in a surface.
- [`image\SetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L81916) — Set an additional color value multiplied into blit operations.
- [`image\SetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L81845) — Set the colorspace used by a surface.
- [`image\SurfaceHasColorKey`](../../docs/core_catalog/bindings/image.lm2#L82325)

<a id="family-colors-statistics"></a>
### Color composition and image statistics

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `image`, `w`, `h` | Input pixels and image dimensions. |
| `info`, `mode_in` | Color-mode description used to read pixels or test a color type. |
| `stats` | Mutable color statistics accumulated while analyzing the image. |

- [`image\lodepng_color_stats_init`](../../docs/core_catalog/bindings/image.lm2#L79103)
- [`image\lodepng_compute_color_stats`](../../docs/core_catalog/bindings/image.lm2#L78704)
- [`image\njIsColor`](../../docs/core_catalog/bindings/image.lm2#L79959)
- [`image\lodepng_is_greyscale_type`](../../docs/core_catalog/bindings/image.lm2#L78975)

<a id="family-colors-blend"></a>
### Color blending

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `c1` | Address of the packed color to modify; blending writes its result here. |
| `c2` | Overlay color including its alpha. |

- [`image\olivec_blend_color`](../../docs/core_catalog/bindings/image.lm2#L80359)

[All operator groups](../operators.en.md) · [Images](image.en.md)
