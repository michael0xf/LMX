# Colors, palettes and pixel formats

Colors, palettes and pixel formats — the cute_png, libwebp, LodePNG, NanoJPEG, Olive.c, SDL 3, stb and tPNG libraries.

[All operator groups](../operators.en.md) · [Images](image.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| stb | [Help](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_stb.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L77065) | Image loading and processing, fonts, geometry and utility containers. |
| cute_png | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2337) | PNG processing and DEFLATE decompression. |
| LodePNG | [Help](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_lodepng.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L71783) | LodePNG handles PNG compression, decompression and explicit input/output color modes. |
| NanoJPEG | [Help](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L73183) | Decode baseline JPEG images into library-owned buffers; the retained decoder keeps one global image state. |
| Olive.c | [Help](../../docs/core_catalog/bindings/graphics_olive.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_olive.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L73281) | Draw into caller-owned pixel canvases with explicit width, height and row stride. |
| tPNG | [Help](../../docs/core_catalog/bindings/graphics_tpng.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_tpng.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L83291) | Decode a PNG byte buffer into allocated RGBA pixels with explicit width and height outputs. |
| libwebp | [Help](../../docs/core_catalog/bindings/media_libwebp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_libwebp.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L68633) | WebP encoding and decoding, color conversion and animation containers. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L74883) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\CreatePalette`](../../docs/core_catalog/bindings/image.lm2#L75145)

  Create a palette structure with the specified number of color entries.

  **Result:** a new SDL_Palette structure on success or NULL on failure (e.g. if
  there wasn't enough memory); call SDL_GetError() for more
  information.

  **Call shape [`SDL_CreatePalette`](../../docs/core_catalog/bindings/image.lm2#L75145):**

  ```lm2
  image\sdl\CreatePalette(input_ncolors)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The palette entries are initialized to white.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_DestroyPalette
  sa: SDL_SetPaletteColors
  sa: SDL_SetSurfacePalette

  </details>

  **C implementation:** [SDL_pixels.c:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=en#line-1160)

  Source: [SDL_pixels.h:1246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1246) · [SDL_pixels.h:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1264)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7dda4db35d658cee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreatePalette](https://wiki.libsdl.org/SDL3/SDL_CreatePalette) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\CreateSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L76422)

  Create a palette and associate it with a surface.

  **Result:** a new SDL_Palette structure on success or NULL on failure (e.g. if
  the surface didn't have an index format); call SDL_GetError() for
  more information.

  **Call shape [`SDL_CreateSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L76422):**

  ```lm2
  image\sdl\CreateSurfacePalette(input_surface)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function creates a palette compatible with the provided surface. The
  palette is then returned for you to modify, and the surface will
  automatically use the new palette in future operations. You do not need to
  destroy the returned palette, it will be freed when the reference count
  reaches 0, usually when the surface is destroyed.

  Bitmap surfaces (with format SDL_PIXELFORMAT_INDEX1LSB or
  SDL_PIXELFORMAT_INDEX1MSB) will have the palette initialized with 0 as
  white and 1 as black. Other surfaces will get a palette initialized with
  white in every entry.

  If this function is called for a surface that already has a palette, a new
  palette will be created to replace it.

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetPaletteColors

  </details>

  **C implementation:** [SDL_surface.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-384)

  Source: [SDL_surface.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L309) · [SDL_surface.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d04bb859fa5eb67b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateSurfacePalette](https://wiki.libsdl.org/SDL3/SDL_CreateSurfacePalette) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\DestroyPalette`](../../docs/core_catalog/bindings/image.lm2#L76331)

  Free a palette created with SDL_CreatePalette().

  **Call shape [`SDL_DestroyPalette`](../../docs/core_catalog/bindings/image.lm2#L76331):**

  ```lm2
  image\sdl\DestroyPalette(input_palette)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread, as long as
  the palette is not modified or destroyed in another thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreatePalette

  </details>

  **C implementation:** [SDL_pixels.c:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=en#line-1213)

  Source: [SDL_pixels.h:1283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1283) · [SDL_pixels.h:1295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1295)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4959884ef39a8f6f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroyPalette](https://wiki.libsdl.org/SDL3/SDL_DestroyPalette) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L76429)

  Get the palette used by a surface.

  **Result:** a pointer to the palette used by the surface, or NULL if there is
  no palette used.

  **Call shape [`SDL_GetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L76429):**

  ```lm2
  image\sdl\GetSurfacePalette(input_surface)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetSurfacePalette

  </details>

  **C implementation:** [SDL_surface.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-455)

  Source: [SDL_surface.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L363) · [SDL_surface.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b04dc56627df119).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSurfacePalette](https://wiki.libsdl.org/SDL3/SDL_GetSurfacePalette) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetPaletteColors`](../../docs/core_catalog/bindings/image.lm2#L75405)

  Set a range of colors in a palette.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetPaletteColors`](../../docs/core_catalog/bindings/image.lm2#L75405):**

  ```lm2
  image\sdl\SetPaletteColors(input_palette input_colors input_firstcolor input_ncolors)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread, as long as
  the palette is not modified or destroyed in another thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_pixels.c:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=en#line-1188)

  Source: [SDL_pixels.h:1266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1266) · [SDL_pixels.h:1281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1281)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc593b0ce3b0ddad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetPaletteColors](https://wiki.libsdl.org/SDL3/SDL_SetPaletteColors) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L75823)

  Set the palette used by a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetSurfacePalette`](../../docs/core_catalog/bindings/image.lm2#L75823):**

  ```lm2
  image\sdl\SetSurfacePalette(input_surface input_palette)
  ```

  <a id="worked-capi_eaf1c6c6cb2a0346"></a>
  **LMX example · `SDL_SetSurfacePalette`**

  Record the answer from `SetSurfacePalette` and count true results.

  ```lm2
  int: matches 0
  native_bool: flag image\sdl\SetSurfacePalette(surface palette)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  Setting the palette keeps an internal reference to the palette, which can
  be safely destroyed afterwards.

  A single palette can be shared with many surfaces.

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreatePalette
  sa: SDL_GetSurfacePalette

  </details>

  **C implementation:** [SDL_surface.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-424)

  Source: [SDL_surface.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L340) · [SDL_surface.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L361)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eaf1c6c6cb2a0346).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetSurfacePalette](https://wiki.libsdl.org/SDL3/SDL_SetSurfacePalette) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\cp_depallete_indexed_image`](../../docs/core_catalog/bindings/image.lm2#L2586)

  converts paletted image into a standard RGBA image call free on cp_image_t::pix when done

  **Call shape [`cp_depallete_indexed_image`](../../docs/core_catalog/bindings/image.lm2#L2586):**

  ```lm2
  image\cute_png\cp_depallete_indexed_image(input_img)
  ```

  **Implementation in header:** [cute_png.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1551)

  Source: [cute_png.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L185) · [cute_png.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_97f6352b0124b7f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\lodepng_has_palette_alpha`](../../docs/core_catalog/bindings/image.lm2#L72839)

  only returns true if there is a palette and there is a value in the palette with alpha < 255. Loops through the palette to check this.

  **Call shape [`lodepng_has_palette_alpha`](../../docs/core_catalog/bindings/image.lm2#L72839):**

  ```lm2
  image\lodepng\lodepng_has_palette_alpha(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3071)

  Source: [lodepng.h:450](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L450) · [lodepng.h:452](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_6e0d2b2b7b32df77).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_has_palette_alpha](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L452)

- [`image\lodepng_is_palette_type`](../../docs/core_catalog/bindings/image.lm2#L72857)

  has it got a palette? (only colortype 3)

  **Call shape [`lodepng_is_palette_type`](../../docs/core_catalog/bindings/image.lm2#L72857):**

  ```lm2
  image\lodepng\lodepng_is_palette_type(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3067)

  Source: [lodepng.h:448](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L448) · [lodepng.h:449](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L449)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_e83b982bac299758).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_is_palette_type](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L449)

- [`image\lodepng_palette_add`](../../docs/core_catalog/bindings/image.lm2#L72143)

  add 1 color to the palette

  **Call shape [`lodepng_palette_add`](../../docs/core_catalog/bindings/image.lm2#L72143):**

  ```lm2
  image\lodepng\lodepng_palette_add(input_info input_r input_g input_b input_a)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3033)

  Source: [lodepng.h:435](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L435) · [lodepng.h:436](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L436)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_88412c455afefd04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_palette_add](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L436)

- [`image\lodepng_palette_clear`](../../docs/core_catalog/bindings/image.lm2#L72704)

  **Call shape [`lodepng_palette_clear`](../../docs/core_catalog/bindings/image.lm2#L72704):**

  ```lm2
  image\lodepng\lodepng_palette_clear(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3027)

  Source: [lodepng.h:434](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L434) · [lodepng.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L434)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_ac0d0dc6a5142870).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_palette_clear](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L434)

<a id="family-colors-layout"></a>
### Channels and pixel formats

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `format`, `bitdepth`, `colortype` | Pixel representation: channel order, component type and bit depth. Match it to the supplied data. |
| `Rmask`, `Gmask`, `Bmask`, `Amask`, `bpp` | Channel bit masks and bits per pixel, describing component positions in a packed value. |
| `info`, `color`, `source`, `dest` | Color-mode description; source/dest select the source and destination descriptions when copying. |
| `w`, `h` | Width and height in pixels. A conversion specifies its input and output dimensions separately. |

- [`image\GetMasksForPixelFormat`](../../docs/core_catalog/bindings/image.lm2#L75167)

  Convert one of the enumerated pixel formats to a bpp value and RGBA masks.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetMasksForPixelFormat`](../../docs/core_catalog/bindings/image.lm2#L75167):**

  ```lm2
  image\sdl\GetMasksForPixelFormat(input_format input_bpp input_Rmask input_Gmask input_Bmask input_Amask)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetPixelFormatForMasks

  </details>

  **C implementation:** [SDL_pixels.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=en#line-227)

  Source: [SDL_pixels.h:1187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1187) · [SDL_pixels.h:1205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1205)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_26c17346633e4a81).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetMasksForPixelFormat](https://wiki.libsdl.org/SDL3/SDL_GetMasksForPixelFormat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetPixelFormatDetails`](../../docs/core_catalog/bindings/image.lm2#L74976)

  Create an SDL_PixelFormatDetails structure corresponding to a pixel format.

  **Result:** a pointer to a SDL_PixelFormatDetails structure or NULL on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetPixelFormatDetails`](../../docs/core_catalog/bindings/image.lm2#L74976):**

  ```lm2
  image\sdl\GetPixelFormatDetails(input_format)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returned structure may come from a shared global cache (i.e. not newly
  allocated), and hence should not be modified, especially the palette. Weird
  errors such as `Blit combination not supported` may occur.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_pixels.c:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=en#line-775)

  Source: [SDL_pixels.h:1229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1229) · [SDL_pixels.h:1244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1244)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e495d56dd825924f).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPixelFormatDetails](https://wiki.libsdl.org/SDL3/SDL_GetPixelFormatDetails) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetPixelFormatForMasks`](../../docs/core_catalog/bindings/image.lm2#L75230)

  Convert a bpp value and RGBA masks to an enumerated pixel format.

  **Result:** the SDL_PixelFormat value corresponding to the format masks, or
  SDL_PIXELFORMAT_UNKNOWN if there isn't a match.

  **Call shape [`SDL_GetPixelFormatForMasks`](../../docs/core_catalog/bindings/image.lm2#L75230):**

  ```lm2
  image\sdl\GetPixelFormatForMasks(input_bpp input_Rmask input_Gmask input_Bmask input_Amask)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will return `SDL_PIXELFORMAT_UNKNOWN` if the conversion wasn't
  possible.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetMasksForPixelFormat

  </details>

  **C implementation:** [SDL_pixels.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=en#line-467)

  Source: [SDL_pixels.h:1207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1207) · [SDL_pixels.h:1227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1227)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a43aebb44abde1e0).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPixelFormatForMasks](https://wiki.libsdl.org/SDL3/SDL_GetPixelFormatForMasks) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetPixelFormatName`](../../docs/core_catalog/bindings/image.lm2#L74964)

  Get the human readable name of a pixel format.

  **Result:** the human readable name of the specified pixel format or
  "SDL_PIXELFORMAT_UNKNOWN" if the format isn't recognized.

  **Call shape [`SDL_GetPixelFormatName`](../../docs/core_catalog/bindings/image.lm2#L74964):**

  ```lm2
  image\sdl\GetPixelFormatName(input_format)
  ```

  <a id="worked-capi_008137ac04619b58"></a>
  **LMX example · `SDL_GetPixelFormatName`**

  An image has three bytes per pixel in red, green, blue order. Look up the SDL format name by code.

  ```lm2
  PixelLabel:
      return: const_char_ptr
      run:
          image\sdl\SDL_PixelFormat: format 0x17101803
          return: image\sdl\GetPixelFormatName(format)
  ```

  The result is SDL_PIXELFORMAT_RGB24. This format has no alpha channel.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_pixels.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=en#line-152)

  Source: [SDL_pixels.h:1174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1174) · [SDL_pixels.h:1185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1185)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_008137ac04619b58).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPixelFormatName](https://wiki.libsdl.org/SDL3/SDL_GetPixelFormatName) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\lodepng_color_mode_cleanup`](../../docs/core_catalog/bindings/image.lm2#L72693)

  **Call shape [`lodepng_color_mode_cleanup`](../../docs/core_catalog/bindings/image.lm2#L72693):**

  ```lm2
  image\lodepng\lodepng_color_mode_cleanup(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2979)

  Source: [lodepng.h:428](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L428) · [lodepng.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L428)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_fc57ef08b0f98dba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_color_mode_cleanup](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L428)

- [`image\lodepng_color_mode_copy`](../../docs/core_catalog/bindings/image.lm2#L72124)

  return value is error code (0 means no error)

  **Call shape [`lodepng_color_mode_copy`](../../docs/core_catalog/bindings/image.lm2#L72124):**

  ```lm2
  image\lodepng\lodepng_color_mode_copy(input_dest input_source)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2983)

  Source: [lodepng.h:429](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L429) · [lodepng.h:430](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L430)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_18d4416629671d8e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_color_mode_copy](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L430)

- [`image\lodepng_color_mode_init`](../../docs/core_catalog/bindings/image.lm2#L72699)

  init, cleanup and copy functions to use with this struct

  **Call shape [`lodepng_color_mode_init`](../../docs/core_catalog/bindings/image.lm2#L72699):**

  ```lm2
  image\lodepng\lodepng_color_mode_init(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2952)

  Source: [lodepng.h:426](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L426) · [lodepng.h:427](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L427)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_55414170957336cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_color_mode_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L427)

- [`image\lodepng_color_mode_make`](../../docs/core_catalog/bindings/image.lm2#L71994)

  Makes a temporary LodePNGColorMode that does not need cleanup (no palette)

  **Call shape [`lodepng_color_mode_make`](../../docs/core_catalog/bindings/image.lm2#L71994):**

  ```lm2
  image\lodepng\lodepng_color_mode_make(input_colortype input_bitdepth)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:2994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2994)

  Source: [lodepng.h:431](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L431) · [lodepng.h:432](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L432)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_e327dbdff60bc235).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_color_mode_make](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L432)

- [`image\lodepng_get_bpp`](../../docs/core_catalog/bindings/image.lm2#L72825)

  get the total amount of bits per pixel, based on colortype and bitdepth in the struct

  **Call shape [`lodepng_get_bpp`](../../docs/core_catalog/bindings/image.lm2#L72825):**

  ```lm2
  image\lodepng\lodepng_get_bpp(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3051)

  Source: [lodepng.h:439](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L439) · [lodepng.h:440](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L440)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_40c443e47b01356f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_get_bpp](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L440)

- [`image\lodepng_get_channels`](../../docs/core_catalog/bindings/image.lm2#L72832)

  get the amount of color channels used, based on colortype in the struct. If a palette is used, it counts as 1 channel.

  **Call shape [`lodepng_get_channels`](../../docs/core_catalog/bindings/image.lm2#L72832):**

  ```lm2
  image\lodepng\lodepng_get_channels(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3055)

  Source: [lodepng.h:441](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L441) · [lodepng.h:443](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L443)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_37cb345e892fbf98).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_get_channels](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L443)

- [`image\lodepng_get_raw_size`](../../docs/core_catalog/bindings/image.lm2#L72684)

  Returns the byte size of a raw image buffer with given width, height and color mode

  **Call shape [`lodepng_get_raw_size`](../../docs/core_catalog/bindings/image.lm2#L72684):**

  ```lm2
  image\lodepng\lodepng_get_raw_size(input_w input_h input_color)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3091)

  Source: [lodepng.h:461](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L461) · [lodepng.h:462](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L462)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_0038fb10a1c85897).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_get_raw_size](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L462)

<a id="example-capi_40c443e47b01356f"></a>
#### LMX example · `lodepng_get_bpp`

Set up RGBA colour mode with 8 bits for each of the four colour and opacity channels.

```lm2
PixelBits:
    @image\lodepng\const_LodePNGColorMode: colorMode
    return: uint
    run:
        return: image\lodepng\lodepng_get_bpp(colorMode)
```

A pixel requires 32 bits, or four bytes before compression.

[`lodepng_get_bpp`](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_40c443e47b01356f) · [Reference inputs](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2#L47) · [Call check](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2#L60)

**Practical examples**

- [Decode a grayscale PNG as RGBA](../../docs/core_catalog/bindings/help/graphics_lodepng.md#scenario-png-gray-to-rgba)
- [Preserve color and transparency in PNG](../../docs/core_catalog/bindings/help/graphics_lodepng.md#scenario-png-rgba-roundtrip)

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

- [`image\ConvertPixels`](../../docs/core_catalog/bindings/image.lm2#L75307)

  Copy a block of pixels of one format to another format.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ConvertPixels`](../../docs/core_catalog/bindings/image.lm2#L75307):**

  ```lm2
  image\sdl\ConvertPixels(input_width input_height input_src_format input_src input_src_pitch input_dst_format input_dst input_dst_pitch)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: The same destination pixels should not be used from two
  threads at once. It is safe to use the same source pixels
  from multiple threads.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ConvertPixelsAndColorspace

  </details>

  **C implementation:** [SDL_surface.c:2455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-2455)

  Source: [SDL_surface.h:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1151) · [SDL_surface.h:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1173)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe149d9bb052e4a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ConvertPixels](https://wiki.libsdl.org/SDL3/SDL_ConvertPixels) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\ConvertPixelsAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L75281)

  Copy a block of pixels of one format and colorspace to another format and colorspace.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ConvertPixelsAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L75281):**

  ```lm2
  image\sdl\ConvertPixelsAndColorspace(input_width input_height input_src_format input_src_colorspace input_src_properties input_src input_src_pitch input_dst_format input_dst_colorspace input_dst_properties input_dst input_dst_pitch)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: The same destination pixels should not be used from two
  threads at once. It is safe to use the same source pixels
  from multiple threads.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ConvertPixels

  </details>

  **C implementation:** [SDL_surface.c:2368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-2368)

  Source: [SDL_surface.h:1175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1175) · [SDL_surface.h:1206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1206)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a81003e6ab2cf3c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ConvertPixelsAndColorspace](https://wiki.libsdl.org/SDL3/SDL_ConvertPixelsAndColorspace) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\ConvertSurface`](../../docs/core_catalog/bindings/image.lm2#L75462)

  Copy an existing surface to a new surface of the specified format.

  **Result:** the new SDL_Surface structure that is created or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_ConvertSurface`](../../docs/core_catalog/bindings/image.lm2#L75462):**

  ```lm2
  image\sdl\ConvertSurface(input_surface input_format)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is used to optimize images for faster *repeat* blitting. This
  is accomplished by converting the original and storing the result as a new
  surface. The new, optimized surface can then be used as the source for
  future blits, making them faster.

  If you are converting to an indexed surface and want to map colors to a
  palette, you can use SDL_ConvertSurfaceAndColorspace() instead.

  If the original surface has alternate images, the new surface will have a
  reference to them as well.

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ConvertSurfaceAndColorspace
  sa: SDL_DestroySurface

  </details>

  **C implementation:** [SDL_surface.c:2336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-2336)

  Source: [SDL_surface.h:1093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1093) · [SDL_surface.h:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1120)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ce4c5477724a807).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ConvertSurface](https://wiki.libsdl.org/SDL3/SDL_ConvertSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\ConvertSurfaceAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L75483)

  Copy an existing surface to a new surface of the specified format and colorspace.

  **Result:** the new SDL_Surface structure that is created or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_ConvertSurfaceAndColorspace`](../../docs/core_catalog/bindings/image.lm2#L75483):**

  ```lm2
  image\sdl\ConvertSurfaceAndColorspace(input_surface input_format input_palette input_colorspace input_props)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function converts an existing surface to a new format and colorspace
  and returns the new surface. This will perform any pixel format and
  colorspace conversion needed.

  If the original surface has alternate images, the new surface will have a
  reference to them as well.

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ConvertSurface
  sa: SDL_DestroySurface

  </details>

  **C implementation:** [SDL_surface.c:2176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-2176)

  Source: [SDL_surface.h:1122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1122) · [SDL_surface.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1149)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_283ca5c4b407141f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ConvertSurfaceAndColorspace](https://wiki.libsdl.org/SDL3/SDL_ConvertSurfaceAndColorspace) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetRGB`](../../docs/core_catalog/bindings/image.lm2#L75209)

  Get RGB values from a pixel in the specified format.

  **Call shape [`SDL_GetRGB`](../../docs/core_catalog/bindings/image.lm2#L75209):**

  ```lm2
  image\sdl\GetRGB(input_pixelvalue input_format input_palette input_r input_g input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function uses the entire 8-bit [0..255] range when converting color
  components from pixel formats with less than 8-bits per RGB component
  (e.g., a completely white pixel in 16-bit RGB565 format would return [0xff,
  0xff, 0xff] not [0xf8, 0xfc, 0xf8]).

  threadsafety: It is safe to call this function from any thread, as long as
  the palette is not modified.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetPixelFormatDetails
  sa: SDL_GetRGBA
  sa: SDL_MapRGB
  sa: SDL_MapRGBA

  </details>

  **C implementation:** [SDL_pixels.c:1406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=en#line-1406)

  Source: [SDL_pixels.h:1374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1374) · [SDL_pixels.h:1400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1400)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f68912f09d1ab75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRGB](https://wiki.libsdl.org/SDL3/SDL_GetRGB) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetRGBA`](../../docs/core_catalog/bindings/image.lm2#L75189)

  Get RGBA values from a pixel in the specified format.

  **Call shape [`SDL_GetRGBA`](../../docs/core_catalog/bindings/image.lm2#L75189):**

  ```lm2
  image\sdl\GetRGBA(input_pixelvalue input_format input_palette input_r input_g input_b input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function uses the entire 8-bit [0..255] range when converting color
  components from pixel formats with less than 8-bits per RGB component
  (e.g., a completely white pixel in 16-bit RGB565 format would return [0xff,
  0xff, 0xff] not [0xf8, 0xfc, 0xf8]).

  If the surface has no alpha component, the alpha will be returned as 0xff
  (100% opaque).

  threadsafety: It is safe to call this function from any thread, as long as
  the palette is not modified.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetPixelFormatDetails
  sa: SDL_GetRGB
  sa: SDL_MapRGB
  sa: SDL_MapRGBA

  </details>

  **C implementation:** [SDL_pixels.c:1455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=en#line-1455)

  Source: [SDL_pixels.h:1402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1402) · [SDL_pixels.h:1432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1432)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_826202c117b8e394).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRGBA](https://wiki.libsdl.org/SDL3/SDL_GetRGBA) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L75865)

  Get the additional alpha value used in blit operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L75865):**

  ```lm2
  image\sdl\GetSurfaceAlphaMod(input_surface input_alpha)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetSurfaceColorMod
  sa: SDL_SetSurfaceAlphaMod

  </details>

  **C implementation:** [SDL_surface.c:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-864)

  Source: [SDL_surface.h:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L906) · [SDL_surface.h:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L921)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0e652e8a40cc5f4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSurfaceAlphaMod](https://wiki.libsdl.org/SDL3/SDL_GetSurfaceAlphaMod) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\MapRGB`](../../docs/core_catalog/bindings/image.lm2#L76210)

  Map an RGB triple to an opaque pixel value for a given pixel format.

  **Result:** a pixel value.

  **Call shape [`SDL_MapRGB`](../../docs/core_catalog/bindings/image.lm2#L76210):**

  ```lm2
  image\sdl\MapRGB(input_format input_palette input_r input_g input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function maps the RGB color value to the specified pixel format and
  returns the pixel value best approximating the given RGB color value for
  the given pixel format.

  If the format has a palette (8-bit) the index of the closest matching color
  in the palette will be returned.

  If the specified pixel format has an alpha component it will be returned as
  all 1 bits (fully opaque).

  If the pixel format bpp (color depth) is less than 32-bpp then the unused
  upper bits of the return value can safely be ignored (e.g., with a 16-bpp
  format the return value can be assigned to a Uint16, and similarly a Uint8
  for an 8-bpp format).

  Find the opaque pixel value corresponding to an RGB triple

  threadsafety: It is safe to call this function from any thread, as long as
  the palette is not modified.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetPixelFormatDetails
  sa: SDL_GetRGB
  sa: SDL_MapRGBA
  sa: SDL_MapSurfaceRGB

  </details>

  **C implementation:** [SDL_pixels.c:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=en#line-1349)

  Source: [SDL_pixels.c:1348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_pixels.c#L1348) · [SDL_pixels.h:1297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1297)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b8f5135dfe28497).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_MapRGB](https://wiki.libsdl.org/SDL3/SDL_MapRGB) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\MapRGBA`](../../docs/core_catalog/bindings/image.lm2#L76232)

  Map an RGBA quadruple to a pixel value for a given pixel format.

  **Result:** a pixel value.

  **Call shape [`SDL_MapRGBA`](../../docs/core_catalog/bindings/image.lm2#L76232):**

  ```lm2
  image\sdl\MapRGBA(input_format input_palette input_r input_g input_b input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function maps the RGBA color value to the specified pixel format and
  returns the pixel value best approximating the given RGBA color value for
  the given pixel format.

  If the specified pixel format has no alpha component the alpha value will
  be ignored (as it will be in formats with a palette).

  If the format has a palette (8-bit) the index of the closest matching color
  in the palette will be returned.

  If the pixel format bpp (color depth) is less than 32-bpp then the unused
  upper bits of the return value can safely be ignored (e.g., with a 16-bpp
  format the return value can be assigned to a Uint16, and similarly a Uint8
  for an 8-bpp format).

  Find the pixel value corresponding to an RGBA quadruple

  threadsafety: It is safe to call this function from any thread, as long as
  the palette is not modified.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetPixelFormatDetails
  sa: SDL_GetRGBA
  sa: SDL_MapRGB
  sa: SDL_MapSurfaceRGBA

  </details>

  **C implementation:** [SDL_pixels.c:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_pixels.c&lang=en#line-1378)

  Source: [SDL_pixels.c:1377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_pixels.c#L1377) · [SDL_pixels.h:1335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_pixels.h#L1335)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d3f241d5ad0b7d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_MapRGBA](https://wiki.libsdl.org/SDL3/SDL_MapRGBA) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\MapSurfaceRGB`](../../docs/core_catalog/bindings/image.lm2#L75515)

  Map an RGB triple to an opaque pixel value for a surface.

  **Result:** a pixel value.

  **Call shape [`SDL_MapSurfaceRGB`](../../docs/core_catalog/bindings/image.lm2#L75515):**

  ```lm2
  image\sdl\MapSurfaceRGB(input_surface input_r input_g input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function maps the RGB color value to the specified pixel format and
  returns the pixel value best approximating the given RGB color value for
  the given pixel format.

  If the surface has a palette, the index of the closest matching color in
  the palette will be returned.

  If the surface pixel format has an alpha component it will be returned as
  all 1 bits (fully opaque).

  If the pixel format bpp (color depth) is less than 32-bpp then the unused
  upper bits of the return value can safely be ignored (e.g., with a 16-bpp
  format the return value can be assigned to a Uint16, and similarly a Uint8
  for an 8-bpp format).

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.2.0.

  sa: SDL_MapSurfaceRGBA

  </details>

  **C implementation:** [SDL_surface.c:2745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-2745)

  Source: [SDL_surface.h:1590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1590) · [SDL_surface.h:1621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1621)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e602f718773fd47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_MapSurfaceRGB](https://wiki.libsdl.org/SDL3/SDL_MapSurfaceRGB) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\MapSurfaceRGBA`](../../docs/core_catalog/bindings/image.lm2#L75552)

  Map an RGBA quadruple to a pixel value for a surface.

  **Result:** a pixel value.

  **Call shape [`SDL_MapSurfaceRGBA`](../../docs/core_catalog/bindings/image.lm2#L75552):**

  ```lm2
  image\sdl\MapSurfaceRGBA(input_surface input_r input_g input_b input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function maps the RGBA color value to the specified pixel format and
  returns the pixel value best approximating the given RGBA color value for
  the given pixel format.

  If the surface pixel format has no alpha component the alpha value will be
  ignored (as it will be in formats with a palette).

  If the surface has a palette, the index of the closest matching color in
  the palette will be returned.

  If the pixel format bpp (color depth) is less than 32-bpp then the unused
  upper bits of the return value can safely be ignored (e.g., with a 16-bpp
  format the return value can be assigned to a Uint16, and similarly a Uint8
  for an 8-bpp format).

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.2.0.

  sa: SDL_MapSurfaceRGB

  </details>

  **C implementation:** [SDL_surface.c:2750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-2750)

  Source: [SDL_surface.h:1623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1623) · [SDL_surface.h:1655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1655)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_79d8e5a08e1d55f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_MapSurfaceRGBA](https://wiki.libsdl.org/SDL3/SDL_MapSurfaceRGBA) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\PremultiplyAlpha`](../../docs/core_catalog/bindings/image.lm2#L75336)

  Premultiply the alpha on a block of pixels.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_PremultiplyAlpha`](../../docs/core_catalog/bindings/image.lm2#L75336):**

  ```lm2
  image\sdl\PremultiplyAlpha(input_width input_height input_src_format input_src input_src_pitch input_dst_format input_dst input_dst_pitch input_linear)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is safe to use with src == dst, but not for other overlapping areas.

  threadsafety: The same destination pixels should not be used from two
  threads at once. It is safe to use the same source pixels
  from multiple threads.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_surface.c:2664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-2664)

  Source: [SDL_surface.h:1208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1208) · [SDL_surface.h:1232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1232)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b87bf489a29ced97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_PremultiplyAlpha](https://wiki.libsdl.org/SDL3/SDL_PremultiplyAlpha) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\PremultiplySurfaceAlpha`](../../docs/core_catalog/bindings/image.lm2#L75754)

  Premultiply the alpha in a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_PremultiplySurfaceAlpha`](../../docs/core_catalog/bindings/image.lm2#L75754):**

  ```lm2
  image\sdl\PremultiplySurfaceAlpha(input_surface input_linear)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is safe to use with src == dst, but not for other overlapping areas.

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_surface.c:2674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-2674)

  Source: [SDL_surface.h:1234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1234) · [SDL_surface.h:1250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1250)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_04f73bf5d9c2c249).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_PremultiplySurfaceAlpha](https://wiki.libsdl.org/SDL3/SDL_PremultiplySurfaceAlpha) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L75497)

  Set an additional alpha value used in blit operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetSurfaceAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L75497):**

  ```lm2
  image\sdl\SetSurfaceAlphaMod(input_surface input_alpha)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When this surface is blitted, during the blit operation the source alpha
  value is modulated by this alpha value according to the following formula:

  `srcA = srcA * (alpha / 255)`

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetSurfaceAlphaMod
  sa: SDL_SetSurfaceColorMod

  </details>

  **C implementation:** [SDL_surface.c:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-842)

  Source: [SDL_surface.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L883) · [SDL_surface.h:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L904)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_61457c8ba6505295).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetSurfaceAlphaMod](https://wiki.libsdl.org/SDL3/SDL_SetSurfaceAlphaMod) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SharpYuvComputeConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L70466)

  Fills in 'matrix' for the given YUVColorSpace.

  **Call shape [`SharpYuvComputeConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L70466):**

  ```lm2
  image\libwebp\SharpYuvComputeConversionMatrix(input_yuv_color_space input_matrix)
  ```

  **C implementation:** [sharpyuv_csp.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.c&lang=en#line-22)

  Source: [sharpyuv_csp.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L37) · [sharpyuv_csp.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_17429466862cc877).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\SharpYuvConvert`](../../docs/core_catalog/bindings/image.lm2#L69821)

  Converts RGB to YUV420 using a downsampling algorithm that minimizes artefacts caused by chroma subsampling.

  **Call shape [`SharpYuvConvert`](../../docs/core_catalog/bindings/image.lm2#L69821):**

  ```lm2
  image\libwebp\SharpYuvConvert(input_r_ptr input_g_ptr input_b_ptr input_rgb_step input_rgb_stride input_rgb_bit_depth input_y_ptr input_y_stride input_u_ptr input_u_stride input_v_ptr input_v_stride input_yuv_bit_depth input_width input_height input_yuv_matrix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Converts RGB to YUV420 using a downsampling algorithm that minimizes artefacts caused by chroma subsampling. This is slower than standard downsampling (averaging of 4 UV values). Assumes that the image will be upsampled using a bilinear filter. If nearest neighbor is used instead, the upsampled image might look worse than with standard downsampling. r_ptr, g_ptr, b_ptr: pointers to the source r, g and b channels. Should point to uint8_t buffers if rgb_bit_depth is 8, or uint16_t buffers otherwise. r, g and b channels. If rgb_bit_depth is > 8, it should be a multiple of 2. r, g, and b channels. If rgb_bit_depth is > 8, it should be a multiple of 2.

  Note: 16 bit input is truncated to 14 bits before conversion to yuv. y_ptr, u_ptr, v_ptr: pointers to the destination y, u and v channels. Should point to uint8_t buffers if yuv_bit_depth is 8, or uint16_t buffers otherwise. y_stride, u_stride, v_stride: distance in bytes between two vertically adjacent pixels on the y, u and v channels. If yuv_bit_depth > 8, they should be multiples of 2. width, height: width and height of the image in pixels depend on the input's rgb_bit_depth. This function calls SharpYuvConvertWithOptions with a default transfer function of kSharpYuvTransferFunctionSrgb.

  </details>

  **C implementation:** [sharpyuv.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=en#line-482)

  Source: [sharpyuv.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L113) · [sharpyuv.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_aa936809a761bd06).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\SharpYuvConvertWithOptions`](../../docs/core_catalog/bindings/image.lm2#L69861)

  **Call shape [`SharpYuvConvertWithOptions`](../../docs/core_catalog/bindings/image.lm2#L69861):**

  ```lm2
  image\libwebp\SharpYuvConvertWithOptions(input_r_ptr input_g_ptr input_b_ptr input_rgb_step input_rgb_stride input_rgb_bit_depth input_y_ptr input_y_stride input_u_ptr input_u_stride input_v_ptr input_v_stride input_yuv_bit_depth input_width input_height input_options)
  ```

  **C implementation:** [sharpyuv.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=en#line-510)

  Source: [sharpyuv.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_a3f16b6895972261).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\SharpYuvGetConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L68662)

  Returns a pointer to a matrix for one of the predefined colorspaces.

  **Call shape [`SharpYuvGetConversionMatrix`](../../docs/core_catalog/bindings/image.lm2#L68662):**

  ```lm2
  image\libwebp\SharpYuvGetConversionMatrix(input_matrix_type)
  ```

  <a id="worked-capi_5306b2a0a522c21d"></a>
  **LMX example · `SharpYuvGetConversionMatrix`**

  Save the address returned by `SharpYuvGetConversionMatrix` and check it before accessing the data.

  ```lm2
  @image\libwebp\const_SharpYuvConversionMatrix: address image\libwebp\SharpYuvGetConversionMatrix(matrix_type)
  int: hasAddress address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [sharpyuv_csp.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv_csp.c&lang=en#line-99)

  Source: [sharpyuv_csp.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L57) · [sharpyuv_csp.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv_csp.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_5306b2a0a522c21d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\SharpYuvGetVersion`](../../docs/core_catalog/bindings/image.lm2#L71056)

  Returns the library's version number, packed in hexadecimal. See SHARPYUV_VERSION.

  **Call shape [`SharpYuvGetVersion`](../../docs/core_catalog/bindings/image.lm2#L71056):**

  ```lm2
  image\libwebp\SharpYuvGetVersion()
  ```

  **C implementation:** [sharpyuv.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=en#line-29)

  Source: [sharpyuv.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L64) · [sharpyuv.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_923c374bd2f7b612).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\SharpYuvOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L70480)

  Should always be called, to initialize a fresh SharpYuvOptions structure before modification. SharpYuvOptionsInit() must have succeeded before using the 'options' object.

  **Call shape [`SharpYuvOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L70480):**

  ```lm2
  image\libwebp\SharpYuvOptionsInit(input_yuv_matrix input_options)
  ```

  **Implementation in header:** [sharpyuv.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.h&lang=en#line-163)

  Source: [sharpyuv.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L160) · [sharpyuv.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_59aa25eea6cdbcaa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\SharpYuvOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L70495)

  Internal, version-checked, entry point

  **Call shape [`SharpYuvOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L70495):**

  ```lm2
  image\libwebp\SharpYuvOptionsInitInternal(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [sharpyuv.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsharpyuv%2Fsharpyuv.c&lang=en#line-495)

  Source: [sharpyuv.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L156) · [sharpyuv.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/sharpyuv/sharpyuv.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/media_libwebp.md#method-capi_ec3ae1364141ef06).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: WebP](https://en.wikipedia.org/wiki/WebP) · [Repository: libwebp](https://github.com/webmproject/libwebp)

- [`image\cp_premultiply`](../../docs/core_catalog/bindings/image.lm2#L2575)

  Pre-process the pixels to transform the image data to a premultiplied alpha format. Resource: http://www.essentialmath.com/GDC2015/VanVerth_Jim_DoingMathwRGB.pdf

  **Call shape [`cp_premultiply`](../../docs/core_catalog/bindings/image.lm2#L2575):**

  ```lm2
  image\cute_png\cp_premultiply(input_img)
  ```

  **Implementation in header:** [cute_png.h:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1654)

  Source: [cute_png.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L189) · [cute_png.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.md#method-capi_1a750512c208ee2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\lodepng_can_have_alpha`](../../docs/core_catalog/bindings/image.lm2#L72819)

  Check if the given color info indicates the possibility of having non-opaque pixels in the PNG image. Returns true if the image can have translucent or invisible pixels (it still be opaque if it doesn't use such pixels). Returns false if the image can only have opaque pixels. In detail, it returns true only if it's a color type with alpha, or has a palette with non-opaque values, or if "key_defined" is true.

  **Call shape [`lodepng_can_have_alpha`](../../docs/core_catalog/bindings/image.lm2#L72819):**

  ```lm2
  image\lodepng\lodepng_can_have_alpha(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3079)

  Source: [lodepng.h:453](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L453) · [lodepng.h:460](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L460)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_c16e3d5f567de123).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_can_have_alpha](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L460)

- [`image\lodepng_convert`](../../docs/core_catalog/bindings/image.lm2#L72616)

  Converts raw buffer from one color type to another color type, based on LodePNGColorMode structs to describe the input and output color type.

  **Call shape [`lodepng_convert`](../../docs/core_catalog/bindings/image.lm2#L72616):**

  ```lm2
  image\lodepng\lodepng_convert(input_out input_in input_mode_out input_mode_in input_w input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Converts raw buffer from one color type to another color type, based on LodePNGColorMode structs to describe the input and output color type. See the reference manual at the end of this header file to see which color conversions are supported. return value = LodePNG error code (0 if all went ok, an error if the conversion isn't supported) The out buffer must have size (w * h * bpp + 7) / 8, where bpp is the bits per pixel of the output color type (lodepng_get_bpp). For < 8 bpp images, there should not be padding bits at the end of scanlines. For 16-bit per channel colors, uses big endian format like PNG does. Return value is LodePNG error code

  </details>

  **C implementation in original .cpp:** [lodepng.cpp:3882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3882)

  Source: [lodepng.h:796](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L796) · [lodepng.h:807](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L807)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_332d60c1ae3fab47).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_convert](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L807)

- [`image\lodepng_is_alpha_type`](../../docs/core_catalog/bindings/image.lm2#L72845)

  has it got an alpha channel? (only colortype 2 or 6)

  **Call shape [`lodepng_is_alpha_type`](../../docs/core_catalog/bindings/image.lm2#L72845):**

  ```lm2
  image\lodepng\lodepng_is_alpha_type(input_info)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:3063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3063)

  Source: [lodepng.h:446](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L446) · [lodepng.h:447](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L447)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_30f6ba5737c95875).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_is_alpha_type](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L447)

- [`image\stbi_convert_iphone_png_to_rgb`](../../docs/core_catalog/bindings/image.lm2#L77244)

  indicate whether we should process iphone images back to canonical format, or just pass them through "as-is"

  **Call shape [`stbi_convert_iphone_png_to_rgb`](../../docs/core_catalog/bindings/image.lm2#L77244):**

  ```lm2
  image\stb\stbi_convert_iphone_png_to_rgb(input_flag_true_if_should_convert)
  ```

  **Implementation in header:** [stb_image.h:5082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-5082)

  Source: [stb_image.h:577](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L577) · [stb_image.h:579](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L579)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_0648a58f911d6bc7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_convert_iphone_png_to_rgb](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L579)

- [`image\stbi_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/image.lm2#L78273)

  **Call shape [`stbi_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/image.lm2#L78273):**

  ```lm2
  image\stb\stbi_convert_wchar_to_utf8(input_buffer input_bufferlen input_input)
  ```

  **Implementation in header:** [stb_image.h:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1389)

  Source: [stb_image.h:479](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L479) · [stb_image.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_da7cb34b0f3634d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_convert_wchar_to_utf8](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L479)

- [`image\stbi_hdr_to_ldr_gamma`](../../docs/core_catalog/bindings/image.lm2#L77216)

  **Call shape [`stbi_hdr_to_ldr_gamma`](../../docs/core_catalog/bindings/image.lm2#L77216):**

  ```lm2
  image\stb\stbi_hdr_to_ldr_gamma(input_gamma)
  ```

  **Implementation in header:** [stb_image.h:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1644)

  Source: [stb_image.h:510](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L510)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_b1abc6016d0def3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_hdr_to_ldr_gamma](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L510)

- [`image\stbi_ldr_to_hdr_gamma`](../../docs/core_catalog/bindings/image.lm2#L77221)

  **Call shape [`stbi_ldr_to_hdr_gamma`](../../docs/core_catalog/bindings/image.lm2#L77221):**

  ```lm2
  image\stb\stbi_ldr_to_hdr_gamma(input_gamma)
  ```

  **Implementation in header:** [stb_image.h:1638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-1638)

  Source: [stb_image.h:515](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L515)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_e788f47e5c5540ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_ldr_to_hdr_gamma](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L515)

- [`image\stbvox_get_fragment_shader_alpha_only`](../../docs/core_catalog/bindings/image.lm2#L79502)

  Returns the (currently GLSL-only) fragment shader. You can override the lighting and fogging calculations by appending data to the end of these; see the #define documentation for more information.

  **Call shape [`stbvox_get_fragment_shader_alpha_only`](../../docs/core_catalog/bindings/image.lm2#L79502):**

  ```lm2
  image\stb\stbvox_get_fragment_shader_alpha_only()
  ```

  **Implementation in header:** [stb_voxel_render.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=en#line-1981)

  Source: [stb_voxel_render.h:520](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L520) · [stb_voxel_render.h:525](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_voxel_render.h#L525)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_6e1739c7604a1c10).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb](https://github.com/nothings/stb)

- [`image\tpng_get_rgba`](../../docs/core_catalog/bindings/image.lm2#L83306)

  Returns a raw data buffer containing 32-bit RGBA data buffer. Must be freed.

  **Call shape [`tpng_get_rgba`](../../docs/core_catalog/bindings/image.lm2#L83306):**

  ```lm2
  image\tpng\tpng_get_rgba(input_rawData input_rawSize input_w input_h)
  ```

  **C implementation:** [tpng.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.c&lang=en#line-262)

  Source: [tpng.h:43](https://github.com/jcorks/tPNG/blob/6fed937e35b17fb888f9b14461a55641dac972be/tpng.h#L43) · [tpng.h:45](https://github.com/jcorks/tPNG/blob/6fed937e35b17fb888f9b14461a55641dac972be/tpng.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_tpng.md#method-capi_fccffc9fb2add23b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: tpng: tpng_get_rgba](https://github.com/jcorks/tPNG/blob/6fed937e35b17fb888f9b14461a55641dac972be/tpng.h#L45)

  <a id="scenario-more_systems_tpng_rgba"></a>
  **Read PNG opacity**

  Give tPNG a two-pixel PNG: opaque red and half-transparent green. The result contains RGBA pixels independently of the PNG storage layout.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "fixtures/more_systems_media.lm3"

  MoreSystemsTpngRgba:
      return: int
      run:
          uint: width 0
          uint: height 0
          []uchar: expected [255 0 0 255 0 255 0 128]
          @uchar: rgba image\tpng\tpng_get_rgba(@SystemsFixtures\png[0] length(SystemsFixtures\png) @width @height)
          Standard\assert(rgba != 0 && width = 2 && height = 1)
          Standard\assert(Standard\memcmp(rgba @expected[0] 8) = 0)
          Standard\free(rgba)
          Standard\puts("PNG: opaque red and translucent green")
          return: 0
  ```

  The dimensions are 2 × 1. The pixels are (255, 0, 0, 255) and (0, 255, 0, 128). The application frees the output buffer.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tpng_rgba.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tpng_rgba.lm3&lang=en&ref=main#line-1)

- [`image\stbi_convert_iphone_png_to_rgb_thread`](../../docs/core_catalog/bindings/image.lm2#L77249)

  **Call shape [`stbi_convert_iphone_png_to_rgb_thread`](../../docs/core_catalog/bindings/image.lm2#L77249):**

  ```lm2
  image\stb\stbi_convert_iphone_png_to_rgb_thread(input_flag_true_if_should_convert)
  ```

  **Implementation in header:** [stb_image.h:5100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=en#line-5100)

  Source: [stb_image.h:588](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L588) · [stb_image.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L588)

  [Full method reference](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_69a41aa08169ad1b).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Image file format](https://en.wikipedia.org/wiki/Image_file_format) · [Wikipedia: Header-only](https://en.wikipedia.org/wiki/Header-only) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Library (computing)](https://en.wikipedia.org/wiki/Library_%28computing%29) · [Repository: stb: stbi_convert_iphone_png_to_rgb_thread](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L588)

<a id="example-capi_fccffc9fb2add23b"></a>
#### LMX example · `tpng_get_rgba`

Supply eight zero bytes in place of a PNG signature. Initialize the width and height outputs to 99.

```lm2
TryPng:
    const_uint8_t_ptr: signature
    @uint32_t: width
    @uint32_t: height
    return: @uint8_t
    run:
        uint32_t: size 8
        return: image\tpng\tpng_get_rgba(signature size width height)
```

The decoder returns a null pointer and clears both dimensions. Sizes from an earlier image cannot leak into the result.

[`tpng_get_rgba`](../../docs/core_catalog/bindings/help/graphics_tpng.md#method-capi_fccffc9fb2add23b) · [Reference inputs](../../docs/core_catalog/bindings/graphics_tpng.help.lm2#L65) · [Call check](../../docs/core_catalog/bindings/graphics_tpng.help.lm2#L93)

**Practical examples**

- [Read PNG opacity](../../docs/core_catalog/bindings/help/graphics_tpng.md#scenario-more_systems_tpng_rgba)

<a id="family-colors-surface-color"></a>
### Surface color keys and settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `surface` | Surface whose property is read or changed. |
| `r`, `g`, `b` | A color or its components. Separate channels and packed colors use the representation specified by the method signature. |
| `key`, `enabled` | Color key and its enable flag: pixels of that color are skipped during blitting. |
| `colorspace` | Surface color-space identifier. |

- [`image\GetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L75851)

  Get the color key (transparent pixel) for a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L75851):**

  ```lm2
  image\sdl\GetSurfaceColorKey(input_surface input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The color key is a pixel of the format used by the surface, as generated by
  SDL_MapRGB().

  If the surface doesn't have color key enabled this function returns false.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetSurfaceColorKey
  sa: SDL_SurfaceHasColorKey

  </details>

  **C implementation:** [SDL_surface.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-680)

  Source: [SDL_surface.h:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L814) · [SDL_surface.h:834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L834)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5e96ff883299726).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSurfaceColorKey](https://wiki.libsdl.org/SDL3/SDL_GetSurfaceColorKey) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L75883)

  Get the additional color value multiplied into blit operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L75883):**

  ```lm2
  image\sdl\GetSurfaceColorMod(input_surface input_r input_g input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetSurfaceAlphaMod
  sa: SDL_SetSurfaceColorMod

  </details>

  **C implementation:** [SDL_surface.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-815)

  Source: [SDL_surface.h:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L863) · [SDL_surface.h:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L881)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6939738bc43bed99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSurfaceColorMod](https://wiki.libsdl.org/SDL3/SDL_GetSurfaceColorMod) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\GetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L76367)

  Get the colorspace used by a surface.

  **Result:** the colorspace used by the surface, or SDL_COLORSPACE_UNKNOWN if
  the surface is NULL.

  **Call shape [`SDL_GetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L76367):**

  ```lm2
  image\sdl\GetSurfaceColorspace(input_surface)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The colorspace defaults to SDL_COLORSPACE_SRGB_LINEAR for floating point
  formats, SDL_COLORSPACE_HDR10 for 10-bit formats, SDL_COLORSPACE_SRGB for
  other RGB surfaces and SDL_COLORSPACE_BT709_FULL for YUV textures.

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetSurfaceColorspace

  </details>

  **C implementation:** [SDL_surface.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-318)

  Source: [SDL_surface.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L289) · [SDL_surface.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c3ab4c95a4639b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSurfaceColorspace](https://wiki.libsdl.org/SDL3/SDL_GetSurfaceColorspace) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L75770)

  Set the color key (transparent pixel) in a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetSurfaceColorKey`](../../docs/core_catalog/bindings/image.lm2#L75770):**

  ```lm2
  image\sdl\SetSurfaceColorKey(input_surface input_enabled input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The color key defines a pixel value that will be treated as transparent in
  a blit. For example, one can use this to specify that cyan pixels should be
  considered transparent, and therefore not rendered.

  It is a pixel of the format used by the surface, as generated by
  SDL_MapRGB().

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetSurfaceColorKey
  sa: SDL_SetSurfaceRLE
  sa: SDL_SurfaceHasColorKey

  </details>

  **C implementation:** [SDL_surface.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-641)

  Source: [SDL_surface.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L770) · [SDL_surface.h:795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L795)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_083bae8c26e20b08).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetSurfaceColorKey](https://wiki.libsdl.org/SDL3/SDL_SetSurfaceColorKey) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L75532)

  Set an additional color value multiplied into blit operations.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetSurfaceColorMod`](../../docs/core_catalog/bindings/image.lm2#L75532):**

  ```lm2
  image\sdl\SetSurfaceColorMod(input_surface input_r input_g input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When this surface is blitted, during the blit operation each source color
  channel is modulated by the appropriate color value according to the
  following formula:

  `srcC = srcC * (color / 255)`

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetSurfaceColorMod
  sa: SDL_SetSurfaceAlphaMod

  </details>

  **C implementation:** [SDL_surface.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-791)

  Source: [SDL_surface.h:836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L836) · [SDL_surface.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L860)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e859034e21feb6a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetSurfaceColorMod](https://wiki.libsdl.org/SDL3/SDL_SetSurfaceColorMod) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L75433)

  Set the colorspace used by a surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetSurfaceColorspace`](../../docs/core_catalog/bindings/image.lm2#L75433):**

  ```lm2
  image\sdl\SetSurfaceColorspace(input_surface input_colorspace)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Setting the colorspace doesn't change the pixels, only how they are
  interpreted in color operations.

  threadsafety: This function can be called on different threads with
  different surfaces.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetSurfaceColorspace

  </details>

  **C implementation:** [SDL_surface.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-308)

  Source: [SDL_surface.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L268) · [SDL_surface.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aebb3ef3ec4d3d37).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetSurfaceColorspace](https://wiki.libsdl.org/SDL3/SDL_SetSurfaceColorspace) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SurfaceHasColorKey`](../../docs/core_catalog/bindings/image.lm2#L76403)

  Returns whether the surface has a color key.

  **Result:** true if the surface has a color key, false otherwise.

  **Call shape [`SDL_SurfaceHasColorKey`](../../docs/core_catalog/bindings/image.lm2#L76403):**

  ```lm2
  image\sdl\SurfaceHasColorKey(input_surface)
  ```

  <a id="worked-capi_3ca8508bb4e2012a"></a>
  **LMX example · `SDL_SurfaceHasColorKey`**

  Record the answer from `SurfaceHasColorKey` and count true results.

  ```lm2
  int: matches 0
  native_bool: flag image\sdl\SurfaceHasColorKey(surface)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  It is safe to pass a NULL `surface` here; it will return false.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetSurfaceColorKey
  sa: SDL_GetSurfaceColorKey

  </details>

  **C implementation:** [SDL_surface.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=en#line-667)

  Source: [SDL_surface.h:797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L797) · [SDL_surface.h:812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L812)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3ca8508bb4e2012a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SurfaceHasColorKey](https://wiki.libsdl.org/SDL3/SDL_SurfaceHasColorKey) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-colors-statistics"></a>
### Color composition and image statistics

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `image`, `w`, `h` | Input pixels and image dimensions. |
| `info`, `mode_in` | Color-mode description used to read pixels or test a color type. |
| `stats` | Mutable color statistics accumulated while analyzing the image. |

- [`image\lodepng_color_stats_init`](../../docs/core_catalog/bindings/image.lm2#L72713)

  **Call shape [`lodepng_color_stats_init`](../../docs/core_catalog/bindings/image.lm2#L72713):**

  ```lm2
  image\lodepng\lodepng_color_stats_init(input_stats)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:4015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-4015)

  Source: [lodepng.h:897](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L897) · [lodepng.h:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L897)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_9d4781193cb53721).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_color_stats_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L897)

- [`image\lodepng_compute_color_stats`](../../docs/core_catalog/bindings/image.lm2#L72163)

  Get a LodePNGColorStats of the image. The stats must already have been inited. Returns error code (e.g. alloc fail) or 0 if ok.

  **Call shape [`lodepng_compute_color_stats`](../../docs/core_catalog/bindings/image.lm2#L72163):**

  ```lm2
  image\lodepng\lodepng_compute_color_stats(input_stats input_image input_w input_h input_mode_in)
  ```

  **C implementation in original .cpp:** [lodepng.cpp:4050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-4050)

  Source: [lodepng.h:899](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L899) · [lodepng.h:901](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L901)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_e1ee1c6a5ff07ba3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_compute_color_stats](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L901)

- [`image\njIsColor`](../../docs/core_catalog/bindings/image.lm2#L73238)

  njIsColor: Return 1 if the most recently decoded image is a color image (RGB) or 0 if it is a grayscale image. If njDecode() failed, the result of njGetWidth() is undefined.

  **Call shape [`njIsColor`](../../docs/core_catalog/bindings/image.lm2#L73238):**

  ```lm2
  image\nanojpeg\njIsColor()
  ```

  **C implementation:** [nanojpeg.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=en#line-913)

  Source: [nanojpeg.c:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L148) · [nanojpeg.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nanojpeg.md#method-capi_782971db28315e2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Repository: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

- [`image\lodepng_is_greyscale_type`](../../docs/core_catalog/bindings/image.lm2#L72851)

  is it a grayscale type? (only colortype 0 or 4)

  **Call shape [`lodepng_is_greyscale_type`](../../docs/core_catalog/bindings/image.lm2#L72851):**

  ```lm2
  image\lodepng\lodepng_is_greyscale_type(input_info)
  ```

  <a id="worked-capi_d1be6f62220fd214"></a>
  **LMX example · `lodepng_is_greyscale_type`**

  Record the answer from `lodepng_is_greyscale_type` and count true results.

  ```lm2
  int: matches 0
  uint: flag image\lodepng\lodepng_is_greyscale_type(info)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation in original .cpp:** [lodepng.cpp:3059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3059)

  Source: [lodepng.h:444](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L444) · [lodepng.h:445](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L445)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_lodepng.md#method-capi_d1be6f62220fd214).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_is_greyscale_type](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L445)

<a id="family-colors-blend"></a>
### Color blending

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `c1` | Address of the packed color to modify; blending writes its result here. |
| `c2` | Overlay color including its alpha. |

- [`image\olivec_blend_color`](../../docs/core_catalog/bindings/image.lm2#L73748)

  TODO: custom pixel formats Maybe we can store pixel format info in Olivec_Canvas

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

  **Call shape [`olivec_blend_color`](../../docs/core_catalog/bindings/image.lm2#L73748):**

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

  **C implementation:** [olive.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=en#line-535)

  Source: [olive.c:527](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L527) · [olive.c:418](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L418)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_olive.md#method-capi_b8fc14b5872f4673).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Rasterisation](https://en.wikipedia.org/wiki/Rasterisation) · [Repository: olive: olivec_blend_color](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L418)

[All operator groups](../operators.en.md) · [Images](image.en.md)
